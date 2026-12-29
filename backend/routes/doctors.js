import express from "express";
import fetch from "node-fetch";
import dotenv from "dotenv";
import BookmarkedDoctor from "../models/BookmarkedDoctor.js";
import { createNotification } from "./notifications.js";

dotenv.config();

const router = express.Router();

const SEARCH_RADII_KM = [10, 25, 50, 100, 150];
const MIN_RESULTS = 3;

function getBoundingBox(lat, lng, radiusMeters) {
  const earthRadiusMeters = 6371000;
  const latDelta = (radiusMeters / earthRadiusMeters) * (180 / Math.PI);
  const cosLat = Math.cos((lat * Math.PI) / 180);
  const safeCosLat = Math.max(Math.abs(cosLat), 0.0001);
  const lngDelta = (radiusMeters / (earthRadiusMeters * safeCosLat)) * (180 / Math.PI);

  return {
    low: {
      latitude: Math.max(-90, lat - latDelta),
      longitude: Math.max(-180, lng - lngDelta),
    },
    high: {
      latitude: Math.min(90, lat + latDelta),
      longitude: Math.min(180, lng + lngDelta),
    },
  };
}

function getDistanceKm(lat1, lng1, lat2, lng2) {
  const toRad = (deg) => (deg * Math.PI) / 180;
  const earthRadiusKm = 6371;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(toRad(lat1)) *
      Math.cos(toRad(lat2)) *
      Math.sin(dLng / 2) *
      Math.sin(dLng / 2);
  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return earthRadiusKm * c;
}

/**
 * POST /api/doctors/reverse-geocode
 * Perform reverse geocoding using Google Maps API
 */
router.post("/reverse-geocode", async (req, res) => {
  try {
    const { lat, lng } = req.body;
    if (lat === undefined || lat === null || lng === undefined || lng === null) {
      return res.status(400).json({ message: "Latitude and longitude required" });
    }

    const response = await fetch(
      `https://maps.googleapis.com/maps/api/geocode/json?latlng=${lat},${lng}&key=${process.env.GOOGLE_MAPS_API_KEY}`
    );

    const data = await response.json();

    if (!response.ok) {
      return res.status(response.status).json(data);
    }

    if (data.results && data.results.length > 0) {
      // Find the first component that is a locality or sublocality, plus country code
      let city = "Unknown Location";
      let countryCode = "";
      for (const component of data.results[0].address_components) {
        if (
          city === "Unknown Location" &&
          (component.types.includes("locality") ||
            component.types.includes("sublocality") ||
            component.types.includes("administrative_area_level_2"))
        ) {
          city = component.long_name;
        }
        if (component.types.includes("country")) {
          countryCode = component.short_name;
        }
      }
      return res.json({
        city,
        countryCode,
        fullAddress: data.results[0].formatted_address,
      });
    }

    res.json({ city: "Unknown Location", countryCode: "" });
  } catch (err) {
    console.error(err);
    res.status(500).json({ message: "Failed to reverse geocode", error: err.message });
  }
});

router.post("/find", async (req, res) => {
  try {
    const { specialty, location, lat, lng, countryCode } = req.body;

    const hasCoords =
      lat !== undefined &&
      lat !== null &&
      lng !== undefined &&
      lng !== null &&
      Number.isFinite(Number(lat)) &&
      Number.isFinite(Number(lng));

    if (!specialty || (!location && !hasCoords)) {
      return res.status(400).json({
        message: "Specialty and location (or coordinates) required",
      });
    }

    let searchLat = hasCoords ? Number(lat) : null;
    let searchLng = hasCoords ? Number(lng) : null;
    let resolvedRegionCode =
      typeof countryCode === "string" && /^[a-zA-Z]{2}$/.test(countryCode)
        ? countryCode.toUpperCase()
        : null;

    if (!hasCoords) {
      const geoRes = await fetch(
        `https://maps.googleapis.com/maps/api/geocode/json?address=${encodeURIComponent(location)}&key=${process.env.GOOGLE_MAPS_API_KEY}`
      );
      const geoData = await geoRes.json();

      if (!geoRes.ok) {
        return res.status(geoRes.status).json(geoData);
      }

      if (!geoData.results || geoData.results.length === 0) {
        return res.json({
          message: "Could not locate that area",
          doctors: [],
          searchRadiusKm: null,
        });
      }

      const firstResult = geoData.results[0];
      searchLat = firstResult.geometry.location.lat;
      searchLng = firstResult.geometry.location.lng;

      for (const component of firstResult.address_components || []) {
        if (component.types.includes("country")) {
          resolvedRegionCode = component.short_name;
          break;
        }
      }
    }

    const placesById = new Map();
    let usedRadiusKm = SEARCH_RADII_KM[0];

    for (const radiusKm of SEARCH_RADII_KM) {
      usedRadiusKm = radiusKm;
      const requestBody = {
        textQuery: specialty,
        locationRestriction: {
          rectangle: getBoundingBox(searchLat, searchLng, radiusKm * 1000),
        },
      };

      if (resolvedRegionCode) {
        requestBody.regionCode = resolvedRegionCode;
      }

      const response = await fetch(
        "https://places.googleapis.com/v1/places:searchText",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": process.env.GOOGLE_MAPS_API_KEY,
            "X-Goog-FieldMask":
              "places.id,places.displayName,places.formattedAddress,places.rating,places.googleMapsUri,places.primaryType,places.internationalPhoneNumber,places.location",
          },
          body: JSON.stringify(requestBody),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        return res.status(response.status).json(data);
      }

      for (const place of data.places || []) {
        if (
          place.location?.latitude === undefined ||
          place.location?.longitude === undefined
        ) {
          continue;
        }

        const distanceKm = getDistanceKm(
          searchLat,
          searchLng,
          place.location.latitude,
          place.location.longitude
        );

        if (distanceKm <= radiusKm && place.id && !placesById.has(place.id)) {
          placesById.set(place.id, { place, distanceKm });
        }
      }

      if (placesById.size >= MIN_RESULTS) {
        break;
      }
    }

    const sortedPlaces = Array.from(placesById.values()).sort(
      (a, b) => a.distanceKm - b.distanceKm
    );

    const doctors = sortedPlaces.map(({ place, distanceKm }, index) => ({
      id: place.id || String(index + 1),
      name: place.displayName?.text || "Unknown Doctor",
      specialty: specialty,
      hospital: "Google Maps Verified Clinic",
      location: place.formattedAddress || "Unknown Address",
      distanceKm: Number(distanceKm.toFixed(1)),
      phone: place.internationalPhoneNumber || null,
      experience: Math.floor(5 + Math.random() * 15) + " Years",
      qualification: "M.D., Board Certified in " + specialty,
      rating: place.rating || 4.2,
      fee: "$" + Math.floor(100 + Math.random() * 150),
      availability: ["Mon-Fri 9AM-5PM", "Mon-Wed 8AM-4PM", "Tue-Thu 10AM-6PM"][index % 3],
      languages: ["English", "Spanish", "Hindi"][index % 3],
      image: null,
      mapsUrl: place.googleMapsUri || "#",
    }));

    res.json({
      message: "Success",
      doctors,
      searchRadiusKm: usedRadiusKm,
    });
  } catch (err) {
    console.error(err);
    res.status(500).json({
      message: "Failed to fetch doctors",
      error: err.message,
    });
  }
});

/**
 * GET /api/doctors/bookmarks?email=...
 * Fetch bookmarked doctors for a user
 */
router.get("/bookmarks", async (req, res) => {
  try {
    const { email } = req.query;
    if (!email) {
      return res.status(400).json({ message: "Email is required" });
    }

    const list = await BookmarkedDoctor.find({ email }).sort({ createdAt: -1 });
    res.json(list);
  } catch (err) {
    console.error(err);
    res.status(500).json({ message: "Failed to fetch bookmarked doctors", error: err.message });
  }
});

/**
 * POST /api/doctors/bookmarks
 * Bookmark a doctor
 */
router.post("/bookmarks", async (req, res) => {
  try {
    const {
      email,
      doctorId,
      name,
      specialty,
      location,
      hospital,
      mapsUrl,
      rating,
      experience,
      fee,
      availability,
      phone
    } = req.body;

    if (!email || !doctorId || !name) {
      return res.status(400).json({ message: "Missing required bookmark fields" });
    }

    const existing = await BookmarkedDoctor.findOne({ email, doctorId });
    if (existing) {
      return res.status(400).json({ message: "Doctor is already bookmarked" });
    }

    const bookmark = new BookmarkedDoctor({
      email,
      doctorId,
      name,
      specialty,
      location,
      hospital,
      mapsUrl,
      rating,
      experience,
      fee,
      availability,
      phone
    });

    await bookmark.save();
    
    // Create bookmark notification
    await createNotification(
      email,
      "Doctor Bookmarked",
      `Dr. ${name} has been added to your favorites.`,
      "success"
    );

    res.json({ message: "Doctor bookmarked successfully", bookmark });
  } catch (err) {
    console.error(err);
    res.status(500).json({ message: "Failed to bookmark doctor", error: err.message });
  }
});

/**
 * DELETE /api/doctors/bookmarks/:id
 * Remove a doctor from bookmarks
 */
router.delete("/bookmarks/:id", async (req, res) => {
  try {
    const deleted = await BookmarkedDoctor.findByIdAndDelete(req.params.id);
    if (!deleted) {
      return res.status(404).json({ message: "Bookmark not found" });
    }
    res.json({ message: "Bookmark removed successfully" });
  } catch (err) {
    console.error(err);
    res.status(500).json({ message: "Failed to remove bookmark", error: err.message });
  }
});

export default router;