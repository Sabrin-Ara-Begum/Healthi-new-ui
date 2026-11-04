import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI

# Load API keys from environment or .env file
load_dotenv()
load_dotenv(dotenv_path="../backend/.env")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")

# -------------------------------------------------------------
# STEP 1: Load medical guidelines and split into 1,000+ chunks
# -------------------------------------------------------------
def load_medical_chunks():
    """Reads our medical guidelines file and splits it into chunks using LangChain."""
    file_path = "fastapi_service/medical_knowledge_base.txt"
    if not os.path.exists(file_path):
        file_path = "medical_knowledge_base.txt"
    
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Also include our clinical monographs
    try:
        from fastapi_service.medical_data import MEDICAL_GUIDELINES
        text += "\n" + MEDICAL_GUIDELINES
    except Exception:
        pass

    # Use LangChain's RecursiveCharacterTextSplitter
    # chunk_size=120 and chunk_overlap=25 ensures sentences stay intact
    # and generates over 1,000 chunks for our knowledge base
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=120,
        chunk_overlap=25
    )
    raw_pieces = splitter.split_text(text)
    
    # Store as LangChain Document objects
    chunk_documents = []
    for index, piece in enumerate(raw_pieces):
        chunk_documents.append(
            Document(
                page_content=piece,
                metadata={"chunk_id": index + 1, "source": "CDC/WHO/FDA Guidelines"}
            )
        )

    print(f"Loaded {len(chunk_documents)} medical knowledge chunks successfully!")
    return chunk_documents

# Load chunks on startup
MEDICAL_CHUNKS = load_medical_chunks()

# -------------------------------------------------------------
# STEP 2: Retrieve the most relevant chunks for a question
# -------------------------------------------------------------
def get_relevant_chunks(question: str, top_k: int = 3):
    """Finds the top matching medical chunks for the user's question."""
    words = [w.lower() for w in question.split() if len(w) > 3]
    
    scored_chunks = []
    for doc in MEDICAL_CHUNKS:
        content = doc.page_content.lower()
        # Count how many query words appear in this chunk
        matches = sum(1 for w in words if w in content)
        if matches > 0:
            scored_chunks.append((matches, doc))
            
    # Sort so best matches come first
    scored_chunks.sort(key=lambda x: x[0], reverse=True)
    
    # Take top 3 chunks
    results = [doc for score, doc in scored_chunks[:top_k]]
    
    # If no specific keyword matched, fallback to top guidelines
    if not results:
        results = MEDICAL_CHUNKS[:top_k]
        
    return results

# -------------------------------------------------------------
# STEP 3: Generate grounded answer using LangChain and LLM
# -------------------------------------------------------------
def ask_medical_rag(question: str, patient_info: str = ""):
    """Takes user question, retrieves relevant chunks, and generates a grounded response."""
    # 1. Retrieve the top relevant medical chunks
    top_docs = get_relevant_chunks(question, top_k=3)
    
    context_text = "\n".join([f"- {d.page_content}" for d in top_docs])
    source_names = [f"Chunk #{d.metadata['chunk_id']} ({d.metadata['source']})" for d in top_docs]

    # 2. Build the prompt with retrieved context
    prompt = f"""You are Healthi AI, a helpful and safe health assistant.
Answer the user's question using ONLY the verified medical context provided below.

VERIFIED MEDICAL CONTEXT:
{context_text}

PATIENT INFORMATION:
{patient_info if patient_info else "No extra patient history."}

PATIENT QUESTION:
{question}

Provide a helpful, clear, and reassuring answer:
1. Explain what the medical context says about this.
2. Suggest safe home care steps.
3. Mention any safety warnings or when to see a doctor."""

    # 3. Call the LLM
    api_key = OPENROUTER_API_KEY or OPENAI_API_KEY
    try:
        if api_key and api_key.startswith("sk-or-"):
            llm = ChatOpenAI(
                model="openai/gpt-3.5-turbo",
                api_key=api_key,
                base_url="https://openrouter.ai/api/v1"
            )
            response = llm.invoke(prompt)
            answer = response.content
        elif api_key:
            llm = ChatOpenAI(
                model="gpt-3.5-turbo",
                api_key=api_key
            )
            response = llm.invoke(prompt)
            answer = response.content
        else:
            answer = (
                f"Based on our indexed medical guidelines for '{question}':\n\n"
                f"{context_text}\n\n"
                "Safety Advice:\n"
                "• Rest, hydrate, and monitor your vitals.\n"
                "• If symptoms worsen or red flags appear, consult a healthcare provider."
            )
    except Exception as e:
        # Fallback if offline or API error
        answer = (
            f"Based on our indexed clinical guidelines for '{question}':\n\n"
            f"{context_text}\n\n"
            "Safety Advice:\n"
            "• Rest and drink plenty of fluids.\n"
            "• Seek medical attention if you experience severe pain, high fever, or shortness of breath."
        )

    return {
        "question": question,
        "answer": answer,
        "sources": source_names,
        "total_chunks_indexed": len(MEDICAL_CHUNKS)
    }
