"""
disease_remedies.py — Agronomic treatment and remedy database for AgriNex Plant Disease module.

Maps each of the 38 PlantVillage disease classes to structured remedy information
including organic treatments, chemical controls, and preventive practices.
Used by main.py to display actionable advice after a CNN diagnosis.
"""

from __future__ import annotations

# ---------------------------------------------------------------------------
# Remedy database
# ---------------------------------------------------------------------------
# Keys must exactly match CLASS_NAMES entries (post-normalisation to lowercase).

DISEASE_REMEDIES: dict[str, dict] = {
    # ── Apple ──────────────────────────────────────────────────────────────
    "apple___apple_scab": {
        "cause": "Fungus *Venturia inaequalis*",
        "symptoms": "Olive-green to black velvety lesions on leaves and fruit.",
        "organic": "Apply neem oil spray (5 ml/L). Remove fallen leaves to break the disease cycle.",
        "chemical": "Captan 50 WP or Mancozeb 75 WP at petal fall stage.",
        "prevention": "Plant resistant varieties. Prune to improve air circulation.",
    },
    "apple___black_rot": {
        "cause": "Fungus *Botryosphaeria obtusa*",
        "symptoms": "Purple spots enlarging to brown lesions; rotting fruit with concentric rings.",
        "organic": "Remove mummified fruit. Copper-based fungicide spray.",
        "chemical": "Thiophanate-methyl or Captan during the growing season.",
        "prevention": "Remove dead wood. Avoid wounding the bark during pruning.",
    },
    "apple___cedar_apple_rust": {
        "cause": "Fungus *Gymnosporangium juniperi-virginianae*",
        "symptoms": "Bright orange-yellow spots on upper leaf surface; tube-like structures below.",
        "organic": "Sulfur-based spray at green-tip stage.",
        "chemical": "Myclobutanil or Triadimefon fungicide sprays.",
        "prevention": "Remove nearby juniper or cedar trees (alternate host).",
    },
    "apple___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Maintain regular fertilisation and irrigation.",
        "chemical": "No treatment required.",
        "prevention": "Continue monitoring for pests and diseases monthly.",
    },

    # ── Blueberry ──────────────────────────────────────────────────────────
    "blueberry___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Apply acidic mulch (pine bark) to maintain soil pH 4.5–5.5.",
        "chemical": "No treatment required.",
        "prevention": "Monitor irrigation — blueberries are sensitive to both drought and waterlogging.",
    },

    # ── Cherry ─────────────────────────────────────────────────────────────
    "cherry_(including_sour)___powdery_mildew": {
        "cause": "Fungus *Podosphaera clandestina*",
        "symptoms": "White powdery coating on young leaves; leaves curl and distort.",
        "organic": "Spray potassium bicarbonate or diluted neem oil.",
        "chemical": "Sulfur-based fungicide or Myclobutanil.",
        "prevention": "Avoid overhead irrigation. Plant in full sunlight.",
    },
    "cherry_(including_sour)___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Ensure adequate spacing for air circulation.",
        "chemical": "No treatment required.",
        "prevention": "Prune annually to remove dead or crossing branches.",
    },

    # ── Corn (Maize) ────────────────────────────────────────────────────────
    "corn_(maize)___cercospora_leaf_spot gray_leaf_spot": {
        "cause": "Fungus *Cercospora zeae-maydis*",
        "symptoms": "Rectangular grey to tan lesions parallel to leaf veins.",
        "organic": "Crop rotation with non-host crops. Residue management.",
        "chemical": "Azoxystrobin, Propiconazole, or Pyraclostrobin fungicide.",
        "prevention": "Plant resistant hybrids. Avoid continuous corn planting.",
    },
    "corn_(maize)___common_rust_": {
        "cause": "Fungus *Puccinia sorghi*",
        "symptoms": "Small, oval, brick-red pustules on both leaf surfaces.",
        "organic": "Apply neem oil. Plant early-maturing resistant varieties.",
        "chemical": "Mancozeb or Zineb spray at first sign of disease.",
        "prevention": "Plant certified rust-resistant seed.",
    },
    "corn_(maize)___northern_leaf_blight": {
        "cause": "Fungus *Exserohilum turcicum*",
        "symptoms": "Large, cigar-shaped tan lesions with dark borders.",
        "organic": "Residue burial. Crop rotation.",
        "chemical": "Propiconazole or Tebuconazole fungicide.",
        "prevention": "Use resistant hybrids. Avoid dense planting.",
    },
    "corn_(maize)___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Balanced NPK fertilisation for healthy growth.",
        "chemical": "No treatment required.",
        "prevention": "Monitor for fall armyworm and aphids regularly.",
    },

    # ── Grape ──────────────────────────────────────────────────────────────
    "grape___black_rot": {
        "cause": "Fungus *Guignardia bidwellii*",
        "symptoms": "Reddish-brown circular lesions on leaves; shrivelled black fruit.",
        "organic": "Remove infected berries and leaves. Copper oxychloride spray.",
        "chemical": "Mancozeb or Captan at bud break through veraison.",
        "prevention": "Ensure good air circulation by proper canopy management.",
    },
    "grape___esca_(black_measles)": {
        "cause": "Fungal complex (*Phaeoacremonium* spp., *Phaeomoniella chlamydospora*)",
        "symptoms": "Tiger-stripe leaf pattern; internal wood discolouration; sudden vine collapse.",
        "organic": "Wound sealant on pruning cuts. Trunk renewal for severely affected vines.",
        "chemical": "No fully effective chemical cure. Sodium arsenite (restricted in many countries).",
        "prevention": "Prune during dry weather. Avoid large pruning wounds.",
    },
    "grape___leaf_blight_(isariopsis_leaf_spot)": {
        "cause": "Fungus *Isariopsis clavispora* (*Pseudocercospora vitis*)",
        "symptoms": "Angular brown spots on older leaves; premature defoliation.",
        "organic": "Neem oil or copper-based spray.",
        "chemical": "Mancozeb or Carbendazim fungicide.",
        "prevention": "Maintain balanced nutrition. Avoid excessive nitrogen.",
    },
    "grape___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Maintain proper canopy management and irrigation.",
        "chemical": "No treatment required.",
        "prevention": "Scout regularly for downy mildew and powdery mildew signs.",
    },

    # ── Orange ─────────────────────────────────────────────────────────────
    "orange___haunglongbing_(citrus_greening)": {
        "cause": "Bacterium *Candidatus Liberibacter asiaticus* (spread by Asian citrus psyllid)",
        "symptoms": "Yellow mottling ('blotchy mottle'); small, lopsided, bitter fruit; dieback.",
        "organic": "No cure. Remove and destroy infected trees. Control psyllid with neem oil.",
        "chemical": "Insecticides (Imidacloprid) to control psyllid vector. No bactericide cures HLB.",
        "prevention": "Use certified disease-free nursery stock. Install psyllid barriers.",
    },

    # ── Peach ──────────────────────────────────────────────────────────────
    "peach___bacterial_spot": {
        "cause": "Bacterium *Xanthomonas arboricola* pv. *pruni*",
        "symptoms": "Small, water-soaked angular spots on leaves; fruit develops sunken lesions.",
        "organic": "Copper-based bactericide spray at green tip.",
        "chemical": "Oxytetracycline or copper hydroxide.",
        "prevention": "Plant resistant cultivars. Avoid overhead irrigation.",
    },
    "peach___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Thin fruit to improve size and reduce disease pressure.",
        "chemical": "No treatment required.",
        "prevention": "Apply dormant copper spray annually to prevent bacterial spot.",
    },

    # ── Pepper ─────────────────────────────────────────────────────────────
    "pepper,_bell___bacterial_spot": {
        "cause": "Bacterium *Xanthomonas euvesicatoria*",
        "symptoms": "Small, water-soaked spots turning brown with yellow halos on leaves.",
        "organic": "Copper hydroxide spray. Remove severely infected plants.",
        "chemical": "Copper-based bactericide + Mancozeb tank mix.",
        "prevention": "Use disease-free seed. Avoid working in fields when foliage is wet.",
    },
    "pepper,_bell___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Apply compost mulch around base.",
        "chemical": "No treatment required.",
        "prevention": "Rotate peppers with non-Solanaceous crops every 2–3 years.",
    },

    # ── Potato ─────────────────────────────────────────────────────────────
    "potato___early_blight": {
        "cause": "Fungus *Alternaria solani*",
        "symptoms": "Concentric ring 'target' lesions on older leaves; yellowing around lesions.",
        "organic": "Neem cake soil application. Remove infected lower leaves.",
        "chemical": "Mancozeb 75 WP or Chlorothalonil spray every 7–10 days.",
        "prevention": "Plant disease-free certified seed. Maintain adequate potassium levels.",
    },
    "potato___late_blight": {
        "cause": "Oomycete *Phytophthora infestans* (caused the Irish Famine of 1845)",
        "symptoms": "Water-soaked dark lesions on leaves; white sporulation below; tuber rot.",
        "organic": "Copper oxychloride spray at first sign. Remove volunteer potato plants.",
        "chemical": "Metalaxyl-M + Mancozeb or Cymoxanil-based fungicide.",
        "prevention": "Plant resistant varieties. Hilling to protect tubers. Proper drainage.",
    },
    "potato___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Maintain soil moisture with mulching.",
        "chemical": "No treatment required.",
        "prevention": "Monitor for Colorado potato beetle. Use certified seed potatoes.",
    },

    # ── Raspberry ──────────────────────────────────────────────────────────
    "raspberry___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Prune out old canes after harvest.",
        "chemical": "No treatment required.",
        "prevention": "Plant in well-drained soil. Avoid planting near wild Rubus plants.",
    },

    # ── Soybean ────────────────────────────────────────────────────────────
    "soybean___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Inoculate seed with *Bradyrhizobium japonicum* for nitrogen fixation.",
        "chemical": "No treatment required.",
        "prevention": "Rotate with non-legume crops. Scout for soybean rust in humid regions.",
    },

    # ── Squash ─────────────────────────────────────────────────────────────
    "squash___powdery_mildew": {
        "cause": "Fungus *Podosphaera xanthii* or *Erysiphe cichoracearum*",
        "symptoms": "White powdery patches on upper leaf surface; leaves yellow and wither.",
        "organic": "Spray potassium bicarbonate or baking soda solution (1 tsp/L) + neem oil.",
        "chemical": "Myclobutanil or Azoxystrobin fungicide.",
        "prevention": "Plant resistant varieties. Ensure good air circulation.",
    },

    # ── Strawberry ─────────────────────────────────────────────────────────
    "strawberry___leaf_scorch": {
        "cause": "Fungus *Diplocarpon earliana*",
        "symptoms": "Small, purple-red spots on leaves; spots enlarge and centres become grey.",
        "organic": "Remove infected leaves. Apply neem oil spray.",
        "chemical": "Captan or Thiram fungicide.",
        "prevention": "Avoid overhead irrigation. Plant certified disease-free runners.",
    },
    "strawberry___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Apply straw mulch to reduce soil-splash infection.",
        "chemical": "No treatment required.",
        "prevention": "Renew beds every 3–4 years. Use certified virus-free runners.",
    },

    # ── Tomato ─────────────────────────────────────────────────────────────
    "tomato___bacterial_spot": {
        "cause": "Bacterium *Xanthomonas* spp.",
        "symptoms": "Small, water-soaked, scab-like lesions on leaves, stems, and fruit.",
        "organic": "Copper-based bactericide spray. Remove infected plant debris.",
        "chemical": "Copper hydroxide + Mancozeb tank mix.",
        "prevention": "Use disease-free seed. Avoid overhead irrigation.",
    },
    "tomato___early_blight": {
        "cause": "Fungus *Alternaria solani*",
        "symptoms": "Dark brown concentric ring spots on older leaves; fruit stem-end rot.",
        "organic": "Neem oil spray. Maintain adequate potassium and calcium.",
        "chemical": "Mancozeb 75 WP or Chlorothalonil every 7–10 days.",
        "prevention": "Stake plants for good air flow. Mulch to reduce soil splash.",
    },
    "tomato___late_blight": {
        "cause": "Oomycete *Phytophthora infestans*",
        "symptoms": "Grey-green water-soaked lesions; white sporulation on underside; rapid collapse.",
        "organic": "Remove infected plants immediately. Copper oxychloride spray.",
        "chemical": "Metalaxyl-M + Mancozeb or Cymoxanil fungicide.",
        "prevention": "Plant resistant varieties. Avoid cool, wet conditions. Proper spacing.",
    },
    "tomato___leaf_mold": {
        "cause": "Fungus *Passalora fulva* (*Cladosporium fulvum*)",
        "symptoms": "Pale green-yellow spots above; olive-green to brown velvety mould below.",
        "organic": "Improve ventilation. Reduce humidity in greenhouses.",
        "chemical": "Mancozeb or Chlorothalonil spray.",
        "prevention": "Use resistant cultivars. Avoid high humidity and dense planting.",
    },
    "tomato___septoria_leaf_spot": {
        "cause": "Fungus *Septoria lycopersici*",
        "symptoms": "Small circular spots with dark border and light centre; tiny black dots inside.",
        "organic": "Remove lower infected leaves. Neem oil spray.",
        "chemical": "Mancozeb, Chlorothalonil, or Copper fungicide.",
        "prevention": "Avoid working with wet plants. Mulch soil to prevent splash.",
    },
    "tomato___spider_mites two-spotted_spider_mite": {
        "cause": "Mite *Tetranychus urticae*",
        "symptoms": "Fine stippling/bronzing on leaves; fine webbing on undersides; leaf drop.",
        "organic": "Spray neem oil or insecticidal soap. Introduce predatory mites (*Phytoseiulus persimilis*).",
        "chemical": "Abamectin or Bifenazate miticide. Rotate miticide classes.",
        "prevention": "Maintain adequate irrigation (mites thrive in drought). Remove weeds.",
    },
    "tomato___target_spot": {
        "cause": "Fungus *Corynespora cassiicola*",
        "symptoms": "Brown concentric ring lesions on leaves; defoliation under severe infection.",
        "organic": "Remove infected leaves. Neem oil spray.",
        "chemical": "Azoxystrobin or Tebuconazole fungicide.",
        "prevention": "Plant with adequate spacing. Stake and tie plants for airflow.",
    },
    "tomato___tomato_yellow_leaf_curl_virus": {
        "cause": "Virus (TYLCV) spread by whitefly *Bemisia tabaci*",
        "symptoms": "Upward curling and yellowing of leaves; stunted growth; flower abortion.",
        "organic": "Remove and destroy infected plants. Use sticky yellow traps for whitefly.",
        "chemical": "Imidacloprid or Thiamethoxam insecticide to control whitefly vector.",
        "prevention": "Use resistant varieties. Install insect-proof netting in nurseries.",
    },
    "tomato___tomato_mosaic_virus": {
        "cause": "Tomato Mosaic Virus (ToMV) — mechanically transmitted",
        "symptoms": "Mosaic pattern of light and dark green; mottled, distorted, and stunted leaves.",
        "organic": "Destroy infected plants. Wash hands and tools with soap before handling.",
        "chemical": "No effective chemical cure. Focus on prevention.",
        "prevention": "Use virus-free certified seed. Avoid tobacco products near plants (ToMV source).",
    },
    "tomato___healthy": {
        "cause": "—",
        "symptoms": "No disease detected.",
        "organic": "Apply balanced organic fertiliser and compost mulch.",
        "chemical": "No treatment required.",
        "prevention": "Monitor weekly for early signs of blight and mosaic virus.",
    },
}


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def get_remedy(class_name: str) -> dict | None:
    """
    Look up remedy information for a disease class name.

    Parameters
    ----------
    class_name : str
        Raw CLASS_NAMES entry, e.g. ``'Tomato___Early_blight'``.

    Returns
    -------
    dict or None
        Remedy dict with keys: cause, symptoms, organic, chemical, prevention.
        Returns None if no entry exists.
    """
    key = class_name.strip().lower()
    return DISEASE_REMEDIES.get(key)


def format_remedy_markdown(class_name: str) -> str:
    """
    Return a Markdown-formatted remedy card for display in the Streamlit app.
    """
    remedy = get_remedy(class_name)
    if remedy is None:
        return f"No specific remedy information available for **{class_name}**."

    return (
        f"**Cause:** {remedy['cause']}  \n"
        f"**Symptoms:** {remedy['symptoms']}  \n\n"
        f"🌿 **Organic Treatment:** {remedy['organic']}  \n"
        f"🧪 **Chemical Control:** {remedy['chemical']}  \n"
        f"🛡️ **Prevention:** {remedy['prevention']}"
    )
