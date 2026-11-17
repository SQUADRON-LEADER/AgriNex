# Changelog

All notable changes to **AgriNex** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Planned
- REST API layer (FastAPI) for model serving
- Mobile-first PWA improvements
- Multi-language support (Hindi, Marathi, Telugu, Tamil)
- Weather API integration for real-time climate data

---

## [2.1.0] - 2026-10-04

### Added
- `TECHNICAL_DEPTH_INTERVIEW_QA.md` — comprehensive Q&A document covering ML architecture, model training decisions, and system design
- `graphify-out/` — knowledge graph snapshots for codebase navigation and architecture review
- `AGRINEX_ARCHITECTURE.md` — system architecture document inside the web app module

### Changed
- README expanded with detailed input parameter specification matrix
- README installation guide extended with virtualenv setup and Docker workflow steps
- Footer formatting and roadmap section improved for readability

---

## [2.0.0] - 2026-08-26

### Added
- Complete AgriSens web application (`AgriSens-web-app/`)
  - `index.html` — main landing page with embedded Streamlit iframes and AI Kisan chatbot
  - `dashboard.html` — farm telemetry dashboard with weather, mandi prices, and yield estimator
  - `crop-prediction.html` — crop recommendation UI page
  - `disease-detection.html` — plant disease detection UI page
  - `fertilizer.html` — fertilizer advisor UI page
  - `mandi-schemes.html` — APMC mandi prices and government schemes page
  - `farmer-hub.html` — KVK contacts and community resources
  - `manifest.json` — PWA manifest for installable web app
- `script.js` — unified JavaScript for chatbot, ticker, weather widget, and interactive controls
- `styles.css` — premium dark-themed CSS design system

### Changed
- Upgraded plant disease model to handle 38-class PlantVillage dataset with 99%+ accuracy
- Crop recommendation model retrained with improved Random Forest hyperparameters

---

## [1.2.0] - 2026-08-18

### Added
- Fertilizer prediction module (`fertilizer_prediction/`)
  - XGBoost-based fertilizer recommendation model
  - Training notebook `p1.ipynb` with EDA and feature engineering
- `Datasets/` directory with curated agricultural CSV datasets

### Fixed
- Plant disease model: removed erroneous `/255` normalization that caused wrong predictions
- Crop recommendation: resolved `use_column_width` deprecation warning in Streamlit

---

## [1.1.0] - 2026-08-14

### Added
- Plant disease identification module (`PLANT-DISEASE-IDENTIFICATION/`)
  - TensorFlow CNN model trained on PlantVillage dataset (38 classes, 14 plant species)
  - `main.py` Streamlit application with camera and file upload support
  - Training notebook `Train_plant_disease.ipynb`
  - Inference notebook `Test_plant_disease.ipynb`
  - `training_hist.json` — epoch-by-epoch accuracy and loss metrics

### Changed
- Crop recommendation app now shows Top-3 crop suggestions with confidence percentages

---

## [1.0.0] - 2026-07-15

### Added
- Initial release of AgriNex
- Crop recommendation engine (`CROP-RECOMMENDATION/`)
  - Random Forest classifier trained on NPK + climate features
  - Streamlit webapp (`webapp.py`)
  - Pre-trained model pickles: `RF.pkl`, `RandomForest.pkl`, `DecisionTree.pkl`, `NBClassifier.pkl`, `KNeighborsClassifier.pkl`, `XGBoost.pkl`
- `CROP PREDICT/` — React frontend proof-of-concept with saved DNN models
- `README.md` — project overview and documentation

---

[Unreleased]: https://github.com/SQUADRON-LEADER/AgriNex/compare/v2.1.0...HEAD
[2.1.0]: https://github.com/SQUADRON-LEADER/AgriNex/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/SQUADRON-LEADER/AgriNex/compare/v1.2.0...v2.0.0
[1.2.0]: https://github.com/SQUADRON-LEADER/AgriNex/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/SQUADRON-LEADER/AgriNex/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/SQUADRON-LEADER/AgriNex/releases/tag/v1.0.0
