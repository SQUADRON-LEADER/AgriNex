"""
utils.py — Shared utility functions for the AgriNex Crop Recommendation module.

Provides input validation, formatting helpers, and crop metadata lookups
used by webapp.py to keep the Streamlit application code clean and testable.
"""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------------
# Crop metadata — short agronomic notes for each recommended crop
# ---------------------------------------------------------------------------

CROP_INFO: dict[str, dict] = {
    "rice": {
        "season": "Kharif",
        "water_need": "High",
        "soil_type": "Clayey / Loamy",
        "tip": "Needs standing water during early growth. Avoid sandy soils.",
    },
    "maize": {
        "season": "Kharif / Rabi",
        "water_need": "Moderate",
        "soil_type": "Well-drained loam",
        "tip": "Sensitive to waterlogging. Space plants 25 cm apart.",
    },
    "chickpea": {
        "season": "Rabi",
        "water_need": "Low",
        "soil_type": "Sandy loam",
        "tip": "Drought-tolerant. Fixes atmospheric nitrogen — great rotational crop.",
    },
    "kidneybeans": {
        "season": "Kharif",
        "water_need": "Moderate",
        "soil_type": "Loamy",
        "tip": "Avoid alkaline soils. Requires well-drained beds.",
    },
    "pigeonpeas": {
        "season": "Kharif",
        "water_need": "Low–Moderate",
        "soil_type": "Sandy loam / Loam",
        "tip": "Excellent companion crop. Fixes nitrogen.",
    },
    "mothbeans": {
        "season": "Kharif",
        "water_need": "Very Low",
        "soil_type": "Sandy",
        "tip": "Extremely drought-resistant. Ideal for arid zones.",
    },
    "mungbean": {
        "season": "Kharif / Zaid",
        "water_need": "Low",
        "soil_type": "Loamy",
        "tip": "Short duration crop. Good green manure option.",
    },
    "blackgram": {
        "season": "Kharif",
        "water_need": "Low",
        "soil_type": "Well-drained loam",
        "tip": "High protein pulse. Sensitive to excessive moisture.",
    },
    "lentil": {
        "season": "Rabi",
        "water_need": "Low",
        "soil_type": "Loamy",
        "tip": "Cool-season crop. Tolerates light frost.",
    },
    "pomegranate": {
        "season": "Perennial",
        "water_need": "Low",
        "soil_type": "Well-drained sandy loam",
        "tip": "Highly drought-tolerant. Prune regularly for higher yield.",
    },
    "banana": {
        "season": "Perennial",
        "water_need": "High",
        "soil_type": "Rich loam",
        "tip": "Needs consistent moisture. Avoid waterlogging.",
    },
    "mango": {
        "season": "Perennial",
        "water_need": "Low–Moderate",
        "soil_type": "Deep loam",
        "tip": "Drought-tolerant once established. Needs dry spell for flowering.",
    },
    "grapes": {
        "season": "Perennial",
        "water_need": "Moderate",
        "soil_type": "Sandy loam / Clay loam",
        "tip": "Prune annually. Train on trellis for better air circulation.",
    },
    "watermelon": {
        "season": "Zaid / Kharif",
        "water_need": "Moderate",
        "soil_type": "Sandy loam",
        "tip": "Needs warm soil. Avoid cool night temperatures.",
    },
    "muskmelon": {
        "season": "Zaid",
        "water_need": "Moderate",
        "soil_type": "Sandy loam",
        "tip": "Excellent summer crop. Reduce watering as fruit matures.",
    },
    "apple": {
        "season": "Perennial",
        "water_need": "Moderate",
        "soil_type": "Well-drained loam",
        "tip": "Requires chilling hours. Best in temperate hills.",
    },
    "orange": {
        "season": "Perennial",
        "water_need": "Moderate",
        "soil_type": "Sandy loam",
        "tip": "Sensitive to frost. Requires humid subtropical climate.",
    },
    "papaya": {
        "season": "Perennial",
        "water_need": "Moderate",
        "soil_type": "Well-drained loam",
        "tip": "Fast-growing. Avoid heavy clay soils.",
    },
    "coconut": {
        "season": "Perennial",
        "water_need": "High",
        "soil_type": "Sandy loam / Laterite",
        "tip": "Coastal crop. Requires high humidity and sunlight.",
    },
    "cotton": {
        "season": "Kharif",
        "water_need": "Moderate",
        "soil_type": "Black cotton soil / Deep loam",
        "tip": "Needs warm weather throughout growth. Monitor for bollworm.",
    },
    "jute": {
        "season": "Kharif",
        "water_need": "High",
        "soil_type": "Alluvial loam",
        "tip": "Requires tropical humid climate. Retting needs clean water.",
    },
    "coffee": {
        "season": "Perennial",
        "water_need": "High",
        "soil_type": "Well-drained loam (laterite)",
        "tip": "Shade-grown gives better quality. Requires 1500–2500 mm rainfall.",
    },
}


# ---------------------------------------------------------------------------
# Input Validation
# ---------------------------------------------------------------------------

PARAM_BOUNDS: dict[str, tuple[float, float]] = {
    "nitrogen":    (0.0, 140.0),
    "phosphorus":  (0.0, 145.0),
    "potassium":   (0.0, 205.0),
    "temperature": (0.0, 51.0),
    "humidity":    (0.0, 100.0),
    "ph":          (0.0, 14.0),
    "rainfall":    (0.0, 500.0),
}


def validate_inputs(
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    temperature: float,
    humidity: float,
    ph: float,
    rainfall: float,
) -> list[str]:
    """
    Validate all seven input parameters against the known dataset bounds.

    Returns a list of warning strings (empty if all inputs are valid).
    """
    params = {
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "temperature": temperature,
        "humidity": humidity,
        "ph": ph,
        "rainfall": rainfall,
    }
    warnings: list[str] = []
    for name, value in params.items():
        lo, hi = PARAM_BOUNDS[name]
        if not (lo <= value <= hi):
            warnings.append(
                f"⚠️ {name.capitalize()} value **{value}** is outside the expected "
                f"range [{lo} – {hi}]. Prediction accuracy may be reduced."
            )

    # Domain-specific agronomic warnings
    if ph < 3.5 or ph > 10.0:
        warnings.append(
            f"⚠️ Soil pH **{ph}** is outside the typical agricultural range (3.5–10.0)."
        )
    if temperature > 45.0:
        warnings.append(f"⚠️ Temperature **{temperature}°C** is extremely high — please verify.")
    if rainfall > 450.0:
        warnings.append(f"⚠️ Rainfall **{rainfall} mm** seems unusually high — please verify.")

    return warnings


# ---------------------------------------------------------------------------
# Crop Info Lookup
# ---------------------------------------------------------------------------

def get_crop_info(crop_name: str) -> dict | None:
    """
    Return agronomic metadata for a crop by name.

    Normalises the crop name to lowercase for lookup.
    Returns None if the crop is not in the knowledge base.
    """
    return CROP_INFO.get(crop_name.strip().lower())


def format_crop_info_markdown(crop_name: str) -> str:
    """
    Return a Markdown-formatted string with agronomic tips for a crop.
    """
    info = get_crop_info(crop_name)
    if info is None:
        return f"No additional agronomic information available for **{crop_name}**."

    return (
        f"**Season:** {info['season']}  \n"
        f"**Water Requirement:** {info['water_need']}  \n"
        f"**Ideal Soil Type:** {info['soil_type']}  \n"
        f"**Agronomic Tip:** {info['tip']}"
    )


# ---------------------------------------------------------------------------
# Feature Engineering
# ---------------------------------------------------------------------------

def build_feature_array(
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    temperature: float,
    humidity: float,
    ph: float,
    rainfall: float,
) -> np.ndarray:
    """
    Construct the (1, 7) numpy array in the exact feature order expected by the model:
    [N, P, K, temperature, humidity, ph, rainfall]
    """
    return np.array(
        [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]],
        dtype=np.float64,
    )
