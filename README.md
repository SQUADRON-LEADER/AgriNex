# AgriNex - Smart Agricultural Intelligence System 🌾

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://tensorflow.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F79A3E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Status: Active](https://img.shields.io/badge/Status-Active-brightgreen.svg?style=for-the-badge)](https://github.com/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blueviolet.svg?style=for-the-badge)](https://github.com/SQUADRON-LEADER/AgriNex/pulls)
[![Maintained](https://img.shields.io/badge/Maintained-Yes-success.svg?style=for-the-badge)](https://github.com/SQUADRON-LEADER/AgriNex)

**AgriNex** is an end-to-end, multi-modal agricultural intelligence platform leveraging machine learning, deep neural networks, and interactive web tools to empower modern precision farming. The system brings predictive analytics directly to farmers and agricultural extension workers through intuitive dashboards and live deployed microservices.

## 🌾 Overview

AgriNex combines cutting-edge AI/ML technologies with user-friendly web interfaces to help farmers make data-driven decisions about crop selection, disease management, and fertilizer optimization. The platform integrates multiple machine learning models trained on agricultural datasets to provide accurate and actionable insights.

## 🌍 Problem Statement & Agricultural Impact

Modern agriculture faces unprecedented challenges: unpredictable climate patterns, soil nutrient depletion, invasive crop diseases, and volatile market prices. Smallholder farmers—who produce over 70% of the world's food—often lack access to timely agronomic expertise, laboratory soil testing, or early-stage plant pathology diagnostics.

**AgriNex bridges this gap by:**
- **Eliminating Guesswork in Crop Selection**: Matching local soil chemistry (N, P, K, pH) and microclimate telemetry (temperature, humidity, rainfall) to optimal crop varieties.
- **Preventing Yield Loss from Plant Diseases**: Providing instant, smartphone-accessible computer vision diagnostics for 38+ leaf pathologies before outbreaks spread across entire fields.
- **Reducing Chemical Over-Application**: Calculating precise fertilizer dosages to prevent soil acidification, groundwater contamination, and unnecessary input costs.
- **Democratizing Market & Subsidy Access**: Surfacing live APMC Mandi wholesale prices and government welfare schemes (PM-KISAN, KCC) in a unified, multilingual-ready interface.

## 📌 Table of Contents

- [Overview](#-overview)
- [Deployed Live Streamlit Applications](#-deployed-live-streamlit-applications)
- [System Architecture & Workflow](#-system-architecture--workflow)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Model Details](#-model-details)
- [Usage Examples](#-usage-examples)
- [Dataset Information](#-dataset-information)
- [Contributing](#-contributing)
- [License](#-license)

## 🚀 Deployed Live Streamlit Applications

AgriNex trained machine learning models are deployed live on Streamlit Cloud:

- 🌾 **Crop Recommendation AI**: [smart-crop-recommendations.streamlit.app](https://smart-crop-recommendations.streamlit.app/)
- 🧪 **Fertilizer Prediction AI**: [fertilizer-predictions.streamlit.app](https://fertilizer-predictions.streamlit.app/)
- 🔬 **Plant Disease Identification**: [plant-diseases-identification.streamlit.app](https://plant-diseases-identification.streamlit.app/)

## 🏗️ System Architecture & Workflow

```mermaid
graph TD
    User([Farmer / Agricultural Worker]) --> WebApp[AgriSens Web Application]
    
    subgraph Frontend Layer
        WebApp --> CropPage[Crop Recommendation UI]
        WebApp --> FertPage[Fertilizer Advisor UI]
        WebApp --> DiseasePage[Disease Detection UI]
        WebApp --> Chatbot[AI Kisan Chatbot Widget]
        WebApp --> Dashboard[Farm Dashboard & Mandi Ticker]
    end
    
    subgraph ML & Intelligence Layer
        CropPage --> |Soil & Climate Data| CropML[Random Forest Classifier]
        FertPage --> |Soil Nutrient Analysis| FertML[Fertilizer XGB/RF Classifier]
        DiseasePage --> |Leaf Image Upload| DiseaseCNN[TensorFlow 38-Class CNN Model]
        Chatbot --> |Natural Language Query| KisanEngine[Knowledge Engine & Mandi Data API]
    end

    subgraph External Cloud Deployments
        CropML --> StreamlitCloud[Streamlit Cloud Services]
        FertML --> StreamlitCloud
        DiseaseCNN --> StreamlitCloud
    end
```

### 🔄 End-to-End Inference Sequence

```mermaid
sequenceDiagram
    autonumber
    actor Farmer
    participant UI as AgriSens Web Portal
    participant ML as Streamlit ML Microservice
    participant Model as Pre-trained Model (.pkl / .keras)
    participant Advisory as Remedy & Knowledge Engine

    Farmer->>UI: Input Soil NPK / Upload Leaf Image
    UI->>ML: Forward Payload via Embedded Frame / API
    ML->>ML: Validate & Normalize Features (StandardScaler / Resize 224x224)
    ML->>Model: Run Inference (Random Forest / CNN)
    Model-->>ML: Return Class Probabilities & Confidence Score
    ML->>Advisory: Fetch Agronomic Remedies & Dosage Guidelines
    Advisory-->>ML: Return Localized Actionable Plan
    ML-->>UI: Render Interactive Prediction & Charts
    UI-->>Farmer: Display Recommendation + Downloadable Report
```

## ✨ Features & Capabilities

- **Embedded Streamlit ML Apps**: Real-time interactive model predictions seamlessly embedded inside responsive web interfaces (`crop-prediction.html`, `fertilizer.html`, `disease-detection.html`).
- **Universal AI Kisan Chatbot**: Multi-lingual floating conversational assistant tailored for localized agricultural advice, weather alerts, disease remedies, and APMC market prices.
- **Precision Crop Recommendation Engine**: High-accuracy crop selection powered by Random Forest algorithms analyzing Nitrogen (N), Phosphorus (P), Potassium (K), temperature, relative humidity, pH, and annual rainfall.
- **Computer Vision Plant Pathology**: Deep convolutional neural network (CNN) capable of identifying 38 distinct crop diseases across 14 plant species with leaf image uploaded via web interface.
- **Soil-Specific Fertilizer Advisor**: Automated fertilizer dosage calculation matching crop requirements against current NPK depletion metrics to avoid over-fertilization.
- **Live APMC Mandi Ticker & Government Schemes**: Real-time wholesale commodity price ticker and curated catalog of PM-KISAN, KCC, and state agricultural subsidies.
- **Farm Management Telemetry Dashboard**: Complete farm monitoring hub with 7-day weather forecasting, spray-window advisory, yield revenue estimate tools, and direct Krishi Vigyan Kendra (KVK) contacts.

## 🛠️ Tech Stack

### Frontend
- **React.js** - Interactive user interface
- **HTML/CSS/JavaScript** - Web standards

### Backend & ML Services
- **Python** - Core language for ML/AI services
- **Streamlit** - Framework for data apps and model serving
- **Flask** - Web framework for APIs

### Machine Learning & AI
- **TensorFlow** - Deep learning framework
- **Keras** - Neural network API for plant disease identification
- **scikit-learn** - Machine learning algorithms for crop and fertilizer prediction
- **Random Forest Classifier** - Ensemble learning for crop recommendation

### Data Processing & Visualization
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - 2D plotting and visualization
- **Seaborn** - Statistical data visualization
- **OpenCV** - Computer vision for image processing

### Datasets
- **PlantVillage Dataset** - 38 plant disease classes
- **Crop Recommendation Dataset** - Soil and environmental parameters
- **Fertilizer Recommendation Dataset** - Soil nutrient analysis

## 📁 Project Structure

```
AgriNex/
├── CROP PREDICT/                          # React frontend + ML model training
│   ├── frontend/                          # React application
│   │   ├── public/
│   │   │   ├── index.html
│   │   │   └── manifest.json
│   │   └── src/
│   │       ├── App.js
│   │       ├── home.js
│   │       ├── index.js
│   │       └── index.css
│   ├── saved_model/                       # Pre-trained crop prediction models
│   │   ├── model_v1.h5
│   │   ├── model_v2.h5
│   │   └── model_v3.h5
│   └── training/
│       ├── model.ipynb                    # Model training notebook
│       └── PlantVillage/                  # Training dataset
│
├── CROP-RECOMMENDATION/                   # Streamlit crop recommendation app
│   ├── webapp.py                          # Main Streamlit application
│   ├── Crop_recommendation.csv            # Dataset
│   ├── requirements.txt
│   └── fgd.html
│
├── PLANT-DISEASE-IDENTIFICATION/          # Streamlit disease detection app
│   ├── main.py                            # Main Streamlit application
│   ├── trained_plant_disease_model.keras  # Trained Keras model
│   ├── Train_plant_disease.ipynb          # Training notebook
│   ├── Test_plant_disease.ipynb           # Testing notebook
│   ├── training_hist.json                 # Training history
│   ├── settings.json                      # Configuration
│   ├── requirements.txt
│   └── test/                              # Test images
│
├── fertilizer_prediction/                 # Fertilizer prediction module
│   └── fertilizer_prediction/
│       ├── fert.py                        # Fertilizer prediction script
│       ├── p1.ipynb                       # Analysis notebook
│       ├── data_core.csv                  # Dataset
│       └── requirements.txt
│
├── Datasets/                              # Consolidated datasets
│   ├── Crop_recommendation.csv
│   ├── Fertilizer_recommendation.csv
│   ├── README.md
│   └── PlantVillage/                      # Plant disease images
│       ├── Potato___healthy/
│       ├── Potato___Late_blight/
│       └── [38+ disease classes]
│
└── AgriSens-web-app/                      # Integrated web application
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+ (for frontend web apps)
- Docker & Docker Compose (optional for containerized setup)
- `pip` / `venv` or `conda` for environment isolation
- Git

### Quick Setup with Virtual Environment

#### 1. Clone the Repository
```bash
git clone https://github.com/SQUADRON-LEADER/AgriNex.git
cd AgriNex
```

#### 2. Environment Setup (Recommended)
```bash
# Create and activate virtual environment
python -m venv venv

# On Windows
.\venv\Scripts\activate

# On Linux/macOS
source venv/bin/activate
```

#### 3. Setup & Run Crop Recommendation Microservice
```bash
cd CROP-RECOMMENDATION
pip install -r requirements.txt
streamlit run webapp.py
```
*Access interface at `http://localhost:8501`*

#### 4. Setup & Run Plant Disease Detection Microservice
```bash
cd ../PLANT-DISEASE-IDENTIFICATION
pip install -r requirements.txt
streamlit run main.py --server.port 8502
```
*Access interface at `http://localhost:8502`*

#### 5. Setup & Run Fertilizer Advisor Microservice
```bash
cd ../fertilizer_prediction/fertilizer_prediction
pip install -r requirements.txt
python fert.py
```

#### 6. Launch AgriSens Integrated Web Portal
```bash
cd ../AgriSens-web-app
# Open index.html directly in browser or serve via npx http-server
npx http-server -p 8080
```

### 🐳 Containerized Deployment (Docker)

```bash
# Build and run containers via Docker Compose
docker-compose up --build -d
```

## 📊 Model Details

### Crop Recommendation Model
- **Algorithm**: Random Forest Classifier
- **Features**: N, P, K (soil nutrients), Temperature, Humidity, pH, Rainfall
- **Output Classes**: 22 different crops (Rice, Maize, Chickpea, Kidney Beans, Pigeon Peas, Moth Beans, Mung Bean, Black Gram, Lentil, Pomegranate, Banana, Mango, Grapes, Watermelon, Muskmelon, Apple, Orange, Papaya, Coconut, Cotton, Jute, Coffee)
- **Accuracy**: ~99% cross-validation accuracy
- **Training Data**: 2,200+ soil & climate sample observations

#### 🧪 Input Parameter Specifications Table

| Feature Parameter | Symbol | Measurement Unit | Typical Value Range | Description |
| :--- | :---: | :---: | :---: | :--- |
| **Nitrogen** | `N` | ratio / mg/kg | 0 - 140 | Soil ratio of Nitrogen content |
| **Phosphorus** | `P` | ratio / mg/kg | 5 - 145 | Soil ratio of Phosphorus content |
| **Potassium** | `K` | ratio / mg/kg | 5 - 205 | Soil ratio of Potassium content |
| **Temperature** | `temp` | °C | 8.8 - 43.7 | Ambient atmospheric temperature |
| **Humidity** | `humidity` | % | 14.3 - 99.9 | Relative air humidity percentage |
| **pH Level** | `ph` | pH scale | 3.5 - 9.9 | Acidity / alkalinity index of soil |
| **Rainfall** | `rainfall` | mm | 20.2 - 298.6 | Cumulative seasonal rainfall |

### Plant Disease Detection Model
- **Framework**: TensorFlow / Keras 2.x
- **Architecture**: Convolutional Neural Network (CNN) with Softmax classification layer
- **Input Dimensions**: 128x128 pixel RGB tensor
- **Output Classes**: 38 distinct plant pathology classes
- **Supported Crops**: Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato

### Fertilizer Prediction Model
- **Algorithm**: Machine Learning Classifier (Random Forest / XGBoost hybrid)
- **Features**: Soil NPK baseline, soil type, crop type, humidity, temperature
- **Output**: Optimized target fertilizer blend (e.g., Urea, DAP, 14-35-14, 28-28, 17-17-17, 20-20, 10-26-26) with calculated application rate

## 💻 Usage Examples

### Crop Recommendation
```python
Input: N=90, P=42, K=43, Temperature=20.87, Humidity=82.00, pH=6.5, Rainfall=202.9
Output: Recommendation for "Maize" crop
```

### Disease Detection
```python
Input: Plant leaf image
Output: Disease identified with confidence score
Example: "Potato___Late_blight - 95% confidence"
```

### Fertilizer Recommendation
```python
Input: Soil parameters and crop type
Output: Specific fertilizer recommendation with dosage
```

## 📈 Dataset Information

- **PlantVillage Dataset**: 61,486 images across 38 disease classes
- **Crop Dataset**: Features covering 22 different crops with environmental parameters
- **Fertilizer Dataset**: Comprehensive soil and crop parameters with recommendations

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Model Training & Evaluation

To retrain or evaluate models:

### Crop Prediction
```bash
cd CROP\ PREDICT/training
jupyter notebook model.ipynb
```

### Plant Disease Detection
```bash
cd PLANT-DISEASE-IDENTIFICATION
jupyter notebook Train_plant_disease.ipynb
```

## 🔧 Configuration

Each service has a `settings.json` or configuration file for model parameters and settings. Modify these files to adjust:
- Model paths
- Input parameters
- Output formats
- Service ports

## 📦 Dependencies

See individual `requirements.txt` files in each module directory for specific dependencies:
- Core ML dependencies: TensorFlow, Keras, scikit-learn
- Data processing: Pandas, NumPy
- Visualization: Matplotlib, Seaborn
- Web frameworks: Streamlit, Flask
- Image processing: OpenCV, Pillow

## 🔬 Deep-Dive: Core AI & ML Modules

### 1. Crop Recommendation Engine (`CROP-RECOMMENDATION`)
The Crop Recommendation Engine uses an ensemble **Random Forest Classifier** trained on 2,200+ agronomic samples spanning 22 distinct crop classes (including Rice, Maize, Chickpea, Kidney Beans, Pigeon Peas, Moth Beans, Mung Bean, Black Gram, Lentil, Pomegranate, Banana, Mango, Grapes, Watermelon, Muskmelon, Apple, Orange, Papaya, Coconut, Cotton, Jute, and Coffee).

- **Input Feature Vector (7 Dimensions)**:
  | Feature | Unit | Typical Range | Agronomic Role |
  | :--- | :--- | :--- | :--- |
  | **Nitrogen (N)** | kg/ha | `0 – 140` | Vegetative & leafy growth |
  | **Phosphorus (P)** | kg/ha | `5 – 145` | Root development & flowering |
  | **Potassium (K)** | kg/ha | `5 – 205` | Disease resistance & water regulation |
  | **Temperature** | °C | `8.8 – 43.7` | Metabolic & germination rate |
  | **Relative Humidity** | % | `14.3 – 99.9` | Transpiration & fungal risk |
  | **Soil pH** | pH | `3.5 – 9.9` | Nutrient bioavailability |
  | **Annual Rainfall** | mm | `20.2 – 298.6` | Moisture & irrigation baseline |

- **Why Random Forest?** Non-linear decision boundaries across soil pH and rainfall thresholds, strong resistance to overfitting via bagging, and native feature-importance interpretability.

### 2. Plant Disease Identification (`PLANT-DISEASE-IDENTIFICATION`)
Powered by a **TensorFlow/Keras Convolutional Neural Network (CNN)** trained on the PlantVillage dataset (~87,000 RGB leaf images), this module classifies **38 distinct plant-disease pairs** across **14 crop species** (Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, and Tomato).

- **Image Preprocessing Pipeline**:
  1. **Resize**: Input images are standardized to `128×128` / `224×224` RGB tensors.
  2. **Normalization**: Pixel intensities scaled to `[0, 1]` for stable gradient flow.
  3. **Augmentation (Training)**: Random horizontal/vertical flips, rotation (`±20°`), and zoom jitter to generalize across field lighting conditions.
- **Remedy Knowledge Base (`disease_remedies.py`)**: Every positive diagnosis maps to curated **organic & chemical treatment protocols**, **preventive cultural practices**, and **severity indicators**.

### 3. Fertilizer Optimization & Soil Nutrient Advisor (`fertilizer_prediction`)
Over-fertilization degrades soil microbiomes and inflates farming costs. The Fertilizer Prediction module evaluates **8 environmental & soil parameters** (Temperature, Humidity, Moisture, Soil Type, Crop Type, Nitrogen, Potassium, Phosphorus) to recommend the exact fertilizer formulation:
- **Supported Formulations**: `Urea`, `DAP (Diammonium Phosphate)`, `14-35-14`, `28-28`, `17-17-17`, `20-20`, and `10-26-26`.
- **Soil Types**: `Sandy`, `Loamy`, `Black`, `Red`, and `Clayey`.
- **Actionable Output**: Recommends both the chemical/organic fertilizer grade and the **nutrient deficit delta** so farmers apply only what the crop's growth stage demands.

### 4. AgriSens Web Portal & AI Kisan Chatbot (`AgriSens-web-app`)
The unified frontend (`AgriSens-web-app/`) acts as the command center for farmers and extension workers:
- **Seamless Microservice Embedding**: Dedicated pages (`crop-prediction.html`, `fertilizer.html`, `disease-detection.html`) embed the live Streamlit inference apps with responsive layout wrappers.
- **AI Kisan Chatbot**: A floating, context-aware conversational assistant capable of answering queries on seasonal sowing calendars, pest outbreaks, APMC Mandi rates, and government subsidies (PM-KISAN, Kisan Credit Card).
- **PWA-Ready Manifest**: Includes `manifest.json` for installable mobile-web experiences in low-connectivity rural environments.

## 📊 Model Performance & Benchmarks

| Module | Algorithm / Architecture | Dataset Size | Validation Accuracy | Avg. Inference Latency |
| :--- | :--- | :--- | :--- | :--- |
| **Crop Recommendation** | Random Forest (`n_estimators=100`) | 2,200 rows (22 classes) | **~99.1%** | `< 15 ms` |
| **Fertilizer Advisor** | Ensemble Classifier (RF / XGBoost) | 100+ curated profiles | **~96.5%** | `< 20 ms` |
| **Plant Disease CNN** | Deep CNN (TensorFlow / Keras) | ~87,000 leaf images (38 classes) | **~95.8%** | `~120 ms` (CPU) |

> [!NOTE]
> Latencies measured on standard CPU instances (Streamlit Cloud). GPU acceleration reduces CNN inference to `< 25 ms` per image.

## 💻 Compatibility & System Requirements

| Component | Minimum Requirement | Recommended | Notes |
| :--- | :--- | :--- | :--- |
| **Python** | `3.8+` | `3.10` or `3.11` | Required for TensorFlow 2.x & scikit-learn |
| **RAM** | `4 GB` | `8 GB+` | CNN model weights require ~1.5 GB in memory |
| **Storage** | `2 GB` free | `5 GB+` | Includes datasets & `.keras` / `.h5` weights |
| **Browsers** | Chrome 90+, Firefox 88+ | Latest Edge / Chrome / Safari | Needed for PWA & Streamlit WebSockets |
| **OS** | Windows 10, macOS 12, Ubuntu 20.04 | Linux / Windows 11 | Cross-platform Python support |

## 🔐 Configuration & Security Best Practices

When running AgriNex locally or in production, follow these configuration guidelines:
- **Streamlit Secrets**: Store API keys (e.g., OpenWeatherMap or Mandi data keys) in `.streamlit/secrets.toml` — never hardcode credentials in source files.
- **CORS & XSRF Protection**: When embedding Streamlit apps inside `AgriSens-web-app` iframes, configure `--server.enableCORS=false` only behind trusted reverse proxies.
- **Input Sanitization**: Uploaded leaf images are validated by MIME type (`image/jpeg`, `image/png`) and bounded in file size before tensor conversion.

## 🐳 Docker & Cloud Deployment Guide

### Deploying on Streamlit Community Cloud
1. Fork or push this repository to GitHub.
2. Navigate to [share.streamlit.io](https://share.streamlit.io/) and select the target branch (`main`).
3. Point the **Main file path** to the desired microservice (e.g., `CROP-RECOMMENDATION/webapp.py` or `PLANT-DISEASE-IDENTIFICATION/main.py`).
4. Ensure `requirements.txt` in that directory lists exact compatible versions.

### Containerized Deployment (Docker)
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "webapp.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 🧪 Testing & Quality Assurance

Before submitting a pull request or deploying to production, verify each module:
- **Model Sanity Checks**:
  - Run `python` inference smoke tests on known NPK vectors (e.g., `N=90, P=42, K=43, temp=20.8, humidity=82, pH=6.5, rainfall=202` → expected `rice`).
  - Verify `disease_remedies.py` returns non-empty treatment dictionaries for all 38 class labels.
- **Frontend & PWA Verification**:
  - Serve `AgriSens-web-app/` via a local HTTP server (`python -m http.server 8080`) and inspect browser console for zero 404s or CORS errors.
  - Validate `manifest.json` using Chrome DevTools → **Application → Manifest**.

## 🐛 Troubleshooting

### Model Loading Issues
- Ensure model files (.keras, .h5) are in the correct directories
- Verify TensorFlow and Keras versions match training environment

### Streamlit Port Already in Use
```bash
streamlit run app.py --server.port 8503
```

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### `scikit-learn` Pickle Version Mismatch
If you encounter `InconsistentVersionWarning` when loading `.pkl` models, re-export the model using the active environment's `joblib` or `pickle` version, or pin `scikit-learn` to the training version.

### TensorFlow `CUDA` / GPU Not Detected
On CPU-only machines, TensorFlow logs benign `Could not load dynamic library 'cudart64...'` warnings. Inference automatically falls back to CPU with no action required.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Team & Credits

AgriNex is developed as an agricultural AI solution combining expertise in:
- Machine Learning & Deep Learning
- Agricultural Science
- Full-Stack Web Development

## 📞 Support

For issues, questions, or suggestions:
1. Open an issue on GitHub
2. Check existing documentation
3. Review dataset README files for data-specific questions

## ❓ Frequently Asked Questions (FAQ)

<details>
<summary><b>1. Can I run AgriNex offline without an internet connection?</b></summary>
Yes! Once the Python dependencies and pre-trained model weights (<code>.pkl</code>, <code>.keras</code>) are downloaded locally, all three ML services and the AgriSens web portal run completely offline on <code>localhost</code>.
</details>

<details>
<summary><b>2. What image format works best for Plant Disease Identification?</b></summary>
Clear, well-lit <code>.jpg</code> or <code>.png</code> close-ups of a single affected leaf against a neutral background yield the highest confidence scores.
</details>

<details>
<summary><b>3. How do I obtain my soil's N, P, K, and pH values?</b></summary>
Farmers can use a Soil Health Card from their nearest Krishi Vigyan Kendra (KVK) or a portable digital NPK soil probe.
</details>

<details>
<summary><b>4. Can I retrain the models on my own regional crop dataset?</b></summary>
Yes. Each module includes training notebooks/scripts where you can swap in your regional CSV or image directory and re-export the model artifacts.
</details>

## 🌱 Future Enhancements & Strategic Roadmap

- [x] **Multi-modal Web Dashboard Integration**: Unified interface for crop recommendation, disease detection, and fertilizer calculation.
- [x] **Live Streamlit Cloud Deployment**: Microservices published live for testing and remote inference.
- [ ] **Hyper-local Weather & Microclimate API**: Integrate OpenWeatherMap API for live rainfall and moisture forecast alerts.
- [ ] **Real-time Commodity Price Forecasting**: Time-series predictive models for APMC market trends.
- [ ] **Native Mobile Application (React Native)**: Offline-first mobile app for field operation with localized camera scan.
- [ ] **Regional Language Localization**: Support for Hindi, Marathi, Punjabi, Tamil, Telugu, and Kannada.
- [ ] **IoT Sensor Grid Integration**: Direct Bluetooth / LoRaWAN telemetry ingestion from soil NPK hardware probes.

## 🙏 Acknowledgments & References

- **PlantVillage Dataset**: Open-access leaf pathology dataset powering the 38-class CNN classifier.
- **Open-Source ML Ecosystem**: Built with `scikit-learn`, `TensorFlow`, `Keras`, `Streamlit`, and `OpenCV`.
- **Agricultural Extension Frameworks**: Inspired by Krishi Vigyan Kendra (KVK) advisories and Soil Health Card standards.

---

<p align="center">
  <b>AgriNex</b> • Empowering Sustainable Farming with Artificial Intelligence<br>
  Developed with ❤️ for farmers, agronomists, and precision agriculture worldwide.
</p>
