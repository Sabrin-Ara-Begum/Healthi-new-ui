"""
Comprehensive Clinical Knowledge Base for Healthi AI RAG Pipeline.
This dataset compiles clinical guidelines across symptoms, common pathologies,
pharmacology, contraindications, home-care recommendations, and emergency triage.
"""

MEDICAL_GUIDELINES = """
# SECTION 1: CARDIOVASCULAR & HYPERTENSION GUIDELINES
Hypertension Stage 1 is defined as systolic 130-139 or diastolic 80-89 mm Hg.
Hypertension Stage 2 is systolic 140 or higher, or diastolic 90 or higher mm Hg.
Hypertensive Crisis is defined as systolic over 180 and/or diastolic over 120 mm Hg.
Emergency signs of hypertensive emergency include chest pain, shortness of breath, back pain, numbness, weakness, change in vision, or difficulty speaking.
Immediate medical intervention is required for blood pressure > 180/120 mm Hg with symptoms of target organ damage.
Non-pharmacological management includes sodium restriction (< 2,300 mg/day, ideally < 1,500 mg/day), regular aerobic exercise, moderation of alcohol, and DASH diet.
Common first-line antihypertensive drug classes include ACE inhibitors (e.g., lisinopril), ARBs (e.g., losartan), calcium channel blockers (e.g., amlodipine), and thiazide diuretics.
ACE inhibitors and ARBs are contraindicated in pregnancy due to fetotoxicity risks.
Beta-blockers (e.g., metoprolol, atenolol) are indicated for patients with ischemic heart disease or heart failure with reduced ejection fraction.
Avoid sudden cessation of beta-blockers due to risk of rebound severe hypertension, angina, or myocardial infarction.

# SECTION 2: RESPIRATORY CONDITIONS & INFECTIONS
Acute bronchitis is typically viral (>90% of cases); routine antibiotic treatment is not recommended for immunocompetent individuals.
Symptoms of acute bronchitis include cough lasting 1 to 3 weeks, mild sputum production, low-grade fever, and wheezing.
Supportive care for acute viral bronchitis includes hydration, honey for cough relief in patients over 1 year of age, and throat lozenges.
Pneumonia warning signs include high fever (> 38.5 C or 101.3 F), productive rust-colored or purulent sputum, pleuritic chest pain, tachypnea (> 24 breaths/min), and pulse oximetry < 94%.
Community-acquired pneumonia requires prompt diagnostic evaluation with chest X-ray and appropriate empiric antibiotic coverage (e.g., amoxicillin-clavulanate, azithromycin, or respiratory fluoroquinolones).
Asthma exacerbation red flags: inability to complete full sentences in one breath, accessory muscle use, silent chest on auscultation, cyanosis, and peak expiratory flow < 50% predicted.
Asthma rescue therapy consists of short-acting beta-agonists (SABA) such as albuterol inhalation 2 to 4 puffs every 20 minutes for up to 1 hour, or low-dose ICS-formoterol.
Chronic Obstructive Pulmonary Disease (COPD) flares present with increased dyspnea, increased sputum volume, and increased sputum purulence.
Avoid high-flow unmonitored oxygen in severe COPD with hypercapnic respiratory failure risk; aim for oxygen saturation targets of 88% to 92%.

# SECTION 3: GASTROINTESTINAL & METABOLIC DISORDERS
Gastroesophageal Reflux Disease (GERD) presents with heartburn (pyrosis), regurgitation, dysphagia, and chronic nocturnal cough.
Alarm features in GERD requiring urgent endoscopy: progressive dysphagia, odynophagia, unintentional weight loss, persistent vomiting, hematemesis, or melena.
First-line therapy for frequent GERD includes proton pump inhibitors (PPIs e.g., omeprazole, pantoprazole) taken 30 to 60 minutes before breakfast.
Lifestyle modifications for acid reflux: elevate the head of the bed by 6 inches, avoid lying down within 3 hours after eating, avoid caffeine, chocolate, citrus, and fatty foods.
Peptic Ulcer Disease is most commonly caused by Helicobacter pylori infection or prolonged nonsteroidal anti-inflammatory drug (NSAID) use.
NSAIDs such as ibuprofen, naproxen, and diclofenac inhibit COX-1-mediated mucosal gastric protective prostaglandins, increasing perforation and hemorrhage risks.
Patients with active peptic ulcer disease or gastrointestinal bleeding must avoid all NSAIDs and switch to acetaminophen (paracetamol) for analgesia.
Acute gastroenteritis management hinges on oral rehydration therapy (ORT) with balanced electrolyte solutions rather than plain water or hyperosmolar sugary drinks.
Type 2 Diabetes Mellitus glycemic targets generally aim for HbA1c < 7.0% for non-pregnant adults without significant hypoglycemia risk.
Metformin is the foundational oral agent; it decreases hepatic glucose production and enhances peripheral insulin sensitivity.
Metformin should be temporarily discontinued prior to iodinated radiocontrast procedures in patients with eGFR < 60 mL/min to prevent lactic acidosis.
Hypoglycemia is defined as blood glucose < 70 mg/dL (3.9 mmol/L). Symptoms include tremors, diaphoresis, tachycardia, anxiety, dizziness, and confusion.
The rule of 15 for hypoglycemia: consume 15 grams of fast-acting carbohydrates (e.g., 4 oz fruit juice, 3-4 glucose tablets), wait 15 minutes, and re-check blood glucose.

# SECTION 4: PHARMACOLOGY, DRUG-DRUG INTERACTIONS & ANALGESICS
Acetaminophen (Paracetamol) is an antipyretic and central analgesic. Maximum daily adult dose is 4,000 mg (3,000 mg in chronic liver disease or elderly patients).
Acetaminophen overdose induces toxic N-acetyl-p-benzoquinone imine (NAPQI) accumulation, leading to acute fulminant hepatic necrosis; the specific antidote is N-acetylcysteine (NAC).
NSAIDs (Ibuprofen, Naproxen, Ketorolac) should be avoided in chronic kidney disease (CKD stage 3b-5), severe heart failure, active GI ulcerations, and third trimester of pregnancy.
Co-administration of NSAIDs and ACE inhibitors or ARBs plus a diuretic significantly increases the risk of acute kidney injury (the 'triple whammy' interaction).
Aspirin (acetylsalicylic acid) causes irreversible platelet cyclooxygenase-1 inhibition. It is used in secondary cardiovascular prevention at 75-100 mg daily.
Aspirin should be avoided in children and adolescents recovering from viral illness due to the risk of Reye's syndrome (hepatic encephalopathy and microvesicular steatosis).
Warfarin interacts with numerous antibiotics, antifungals, and dietary vitamin K. Concomitant NSAID or aspirin use dramatically escalates major bleeding hazards.
Direct oral anticoagulants (DOACs like apixaban, rivaroxaban) have fewer dietary restrictions than warfarin but require dose adjustment in renal impairment.
Selective Serotonin Reuptake Inhibitors (SSRIs e.g., sertraline, escitalopram) combined with tramadol, triptans, or linezolid pose high risk for Serotonin Syndrome.
Symptoms of Serotonin Syndrome include hyperreflexia, clonus, tremor, autonomic instability, hyperthermia, and agitation. Immediate cessation of serotonergic agents is mandatory.

# SECTION 5: PEDIATRIC, FEVER & INFECTIOUS TRIAGE
Normal human core body temperature ranges from 36.5 C to 37.5 C (97.7 F to 99.5 F). Fever is clinically defined as core body temperature >= 38.0 C (100.4 F).
In infants younger than 3 months of age, any rectal temperature >= 38.0 C (100.4 F) is considered a medical emergency requiring urgent evaluation for neonatal sepsis.
In children aged 3 to 36 months, fever without a source requires assessment of immunization status, hydration level, alertness, and work of breathing.
Febrile seizures occur in 2-5% of children aged 6 months to 5 years during rapid temperature rise; simple febrile seizures are generalized and last < 15 minutes.
Acetaminophen pediatric dose is 10 to 15 mg/kg every 4 to 6 hours as needed (maximum 5 doses in 24 hours).
Ibuprofen pediatric dose is 5 to 10 mg/kg every 6 to 8 hours with food (indicated for infants > 6 months of age; maximum daily dose 40 mg/kg).
Never administer aspirin to children or teenagers due to fatal Reye syndrome risks.
Signs of pediatric respiratory distress include subcostal or intercostal retractions, nasal flaring, grunting, tracheal tug, and stridor at rest.
Dehydration signs in children: decreased wet diapers (< 3 in 24 hours), absent tears when crying, sunken anterior fontanelle, dry mucous membranes, and lethargy.

# SECTION 6: NEUROLOGY & HEADACHE RED FLAGS
Tension-type headache presents as bilateral, non-pulsatile band-like pressure of mild to moderate intensity without nausea or vomiting.
Migraine headache presents with unilateral, throbbing, moderate-to-severe pain, aggravated by physical activity, accompanied by photophobia, phonophobia, and nausea.
Migraine abortive therapy includes triptans (e.g., sumatriptan 50-100 mg orally at onset), NSAIDs, and antiemetics (e.g., metoclopramide).
Triptans are contraindicated in patients with coronary artery disease, history of stroke, peripheral vascular disease, or uncontrolled hypertension due to vasoconstriction.
Headache SNOOP red flags requiring emergent neuroimaging (CT/MRI):
- Systemic symptoms: fever, weight loss, malignancy, immunocompromise.
- Neurological symptoms: altered consciousness, focal neurological deficits, papilledema.
- Onset: sudden 'thunderclap' headache peaking within 60 seconds (indicative of subarachnoid hemorrhage).
- Older age: new onset headache in patients aged > 50 years (indicates giant cell arteritis or intracranial mass).
- Previous headache progression: progressive worsening in frequency or severity, or postural headache changing with position.
Temporal (Giant Cell) Arteritis presents in patients > 50 years with unilateral temporal headache, scalp tenderness, jaw claudication, and amaurosis fugax.
Immediate high-dose systemic corticosteroids must be initiated without delay in suspected Giant Cell Arteritis to prevent irreversible bilateral blindness.

# SECTION 7: DERMATOLOGY & ALLERGIC EMERGENCIES
Urticaria (hives) presents with pruritic, erythematous, edematous wheals that blanch with pressure and resolve individually within 24 hours without scarring.
First-line therapy for acute urticaria is second-generation non-sedating H1-antihistamines (e.g., cetirizine 10 mg, fexofenadine 180 mg, or loratadine 10 mg daily).
Anaphylaxis is a severe, life-threatening systemic hypersensitivity reaction affecting two or more organ systems (cutaneous, respiratory, cardiovascular, GI).
Symptoms of anaphylaxis: diffuse urticaria, angioedema of the tongue/lips, laryngeal stridor, bronchospasm with wheezing, hypotension (systolic BP < 90 mm Hg), or collapse.
Immediate treatment of anaphylaxis is Intramuscular Epinephrine (adrenaline) 1:1,000 (1 mg/mL) injected into the anterolateral mid-thigh.
Adult epinephrine dose is 0.3 to 0.5 mg IM; pediatric dose is 0.01 mg/kg IM (or 0.15 mg for 10-25 kg, 0.3 mg for > 25 kg). Repeat every 5 to 15 minutes if symptoms persist.
Antihistamines and systemic corticosteroids are adjunctive therapies and must NEVER delay or replace prompt intramuscular epinephrine administration.
Cellulitis presents with unilateral, poorly demarcated erythema, local warmth, edema, and tenderness, most commonly caused by Streptococcus pyogenes or Staphylococcus aureus.
Severe or spreading cellulitis with crepitus, rapid progression, bullae, or systemic toxicity requires urgent surgical consultation to rule out necrotizing fasciitis.

# SECTION 8: MUSCULOSKELETAL & JOINT EMERGENCIES
Acute low back pain without red flags is typically mechanical; routine X-rays or MRI in the first 6 weeks of uncomplicated pain do not improve clinical outcomes.
First-line management for acute mechanical low back pain: maintain light physical activity, avoid prolonged bed rest, apply heat wraps, and short-term NSAIDs/acetaminophen.
Cauda Equina Syndrome red flags: bilateral sciatica, progressive lower extremity weakness, saddle anesthesia, urinary retention or overflow incontinence, and fecal incontinence.
Cauda equina syndrome is an absolute neurosurgical emergency requiring urgent MRI and decompression within 24 to 48 hours to prevent permanent paraplegia.
Septic arthritis presents with acute onset of monoarticular joint pain, swelling, erythema, severe restriction of active and passive range of motion, and fever.
Knee is the most frequently affected joint in septic arthritis; urgent synovial fluid arthrocentesis with cell count, Gram stain, and culture is mandatory before antibiotics.
Acute gout flare presents with sudden, exquisitely tender monoarticular arthritis, most classically at the first metatarsophalangeal joint (podagra).
Acute gout abortive treatment includes colchicine (1.2 mg followed by 0.6 mg one hour later), high-dose NSAIDs (e.g., indomethacin, naproxen), or oral corticosteroids.
Allopurinol or febuxostat are used for long-term uric acid lowering; they should not be acutely initiated or stopped during an active flare unless already on steady therapy.

# SECTION 9: RENAL & GENITOURINARY INFECTIONS
Acute uncomplicated cystitis in non-pregnant women presents with dysuria, urinary frequency, urgency, and suprapubic pain without fever or costovertebral angle tenderness.
First-line empiric antibiotics for uncomplicated cystitis: Nitrofurantoin monohydrate 100 mg twice daily for 5 days, or Trimethoprim-sulfamethoxazole (TMP-SMX) 1 DS tablet twice daily for 3 days.
Nitrofurantoin is ineffective and contraindicated in patients with eGFR < 30 mL/min due to inadequate urinary drug concentration.
Acute pyelonephritis signs: fever (> 38 C), chills, flank pain, costovertebral angle tenderness, nausea, and vomiting with or without lower urinary symptoms.
Outpatient pyelonephritis can be treated with oral ciprofloxacin 500 mg twice daily for 7 days or levofloxacin 750 mg daily for 5 days (if local fluoroquinolone resistance < 10%).
Pyelonephritis in pregnant women requires mandatory hospital admission and parenteral antimicrobial therapy due to high risks of sepsis and preterm labor.
Gross hematuria in adults over 35 years of age without infection requires full urological evaluation with cystoscopy and CT urography to exclude urothelial malignancy.

# SECTION 10: ENDOCRINOLOGY, THYROID & ADRENAL DISORDERS
Hypothyroidism presents with fatigue, cold intolerance, weight gain, constipation, dry skin, bradycardia, delayed deep tendon reflex relaxation, and elevated TSH.
Levothyroxine (synthetic T4) is the drug of choice; it must be taken on an empty stomach with plain water at least 30 to 60 minutes before breakfast.
Calcium, iron supplements, and proton pump inhibitors impair levothyroxine absorption and must be separated by at least 4 hours.
Hyperthyroidism / Thyrotoxicosis presents with weight loss despite increased appetite, heat intolerance, diaphoresis, palpitation, tremor, and suppressed TSH.
Thyroid storm is a life-threatening crisis featuring hyperpyrexia, tachycardia (> 140 bpm), atrial fibrillation, delirium, and heart failure; treated with beta-blockers, thionamides, iodine, and steroids.
Adrenal crisis presents with severe hypotension refractory to fluids, abdominal pain, vomiting, hyponatremia, and hyperkalemia; immediate IV hydrocortisone 100 mg is lifesaving.
Diabetic Ketoacidosis (DKA) predominantly in Type 1 Diabetes: blood glucose > 250 mg/dL, arterial pH < 7.30, serum bicarbonate < 18 mEq/L, and elevated urine/serum ketones.
Hyperosmolar Hyperglycemic State (HHS) predominantly in Type 2 Diabetes: glucose > 600 mg/dL, serum osmolality > 320 mOsm/kg, profound dehydration without significant ketoacidosis.
"""
