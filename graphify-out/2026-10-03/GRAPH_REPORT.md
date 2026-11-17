# Graph Report - AgriNex  (2026-08-26)

## Corpus Check
- 20 files · ~35,966 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 117 nodes · 114 edges · 19 communities (16 shown, 3 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 1 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d7483382`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- AgriNex - Smart Agricultural Intelligence System 🌾
- App.js
- %PUBLIC_URL%/manifest.json
- Quick Setup with Virtual Environment
- Datasets
- 🛠️ Tech Stack
- webapp.py
- 💻 Usage Examples
- 📊 Model Details
- 🐛 Troubleshooting
- initChatbot
- rules/graphify.md
- workflows/graphify.md
- main.py
- load_or_train_model
- AgriSens-web-app/manifest.json
- AgriNex AI Architecture & Model Deployment Guide

## God Nodes (most connected - your core abstractions)
1. `AgriNex - Smart Agricultural Intelligence System 🌾` - 21 edges
2. `Quick Setup with Virtual Environment` - 7 edges
3. `🛠️ Tech Stack` - 6 edges
4. `initChatbot()` - 4 edges
5. `load_disease_model()` - 4 edges
6. `predict_disease()` - 4 edges
7. `Datasets` - 4 edges
8. `🚀 Getting Started` - 4 edges
9. `📊 Model Details` - 4 edges
10. `💻 Usage Examples` - 4 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (19 total, 3 thin omitted)

### Community 0 - "AgriNex - Smart Agricultural Intelligence System 🌾"
Cohesion: 0.11
Nodes (18): AgriNex - Smart Agricultural Intelligence System 🌾, 🔧 Configuration, 🤝 Contributing, Crop Prediction, 📈 Dataset Information, 📦 Dependencies, 🚀 Deployed Live Streamlit Applications, ✨ Features & Capabilities (+10 more)

### Community 1 - "App.js"
Cohesion: 0.27
Nodes (5): App(), ColorButton, ImageUpload(), useStyles, reportWebVitals()

### Community 2 - "%PUBLIC_URL%/manifest.json"
Cohesion: 0.25
Nodes (7): background_color, display, icons, name, short_name, start_url, theme_color

### Community 3 - "Quick Setup with Virtual Environment"
Cohesion: 0.20
Nodes (10): 1. Clone the Repository, 2. Environment Setup (Recommended), 3. Setup & Run Crop Recommendation Microservice, 4. Setup & Run Plant Disease Detection Microservice, 5. Setup & Run Fertilizer Advisor Microservice, 6. Launch AgriSens Integrated Web Portal, 🐳 Containerized Deployment (Docker), 🚀 Getting Started (+2 more)

### Community 4 - "Datasets"
Cohesion: 0.29
Nodes (6): 1. **Crop Recommendation Dataset**, 2. **Plant Disease Identification Dataset**, 3. **Fertilizer Recommendation Dataset**, Datasets, How to Use the Datasets, Smart Farming Assistant

### Community 5 - "🛠️ Tech Stack"
Cohesion: 0.33
Nodes (6): Backend & ML Services, Data Processing & Visualization, Datasets, Frontend, Machine Learning & AI, 🛠️ Tech Stack

### Community 7 - "💻 Usage Examples"
Cohesion: 0.50
Nodes (4): Crop Recommendation, Disease Detection, Fertilizer Recommendation, 💻 Usage Examples

### Community 8 - "📊 Model Details"
Cohesion: 0.40
Nodes (5): Crop Recommendation Model, Fertilizer Prediction Model, 🧪 Input Parameter Specifications Table, 📊 Model Details, Plant Disease Detection Model

### Community 9 - "🐛 Troubleshooting"
Cohesion: 0.50
Nodes (4): Missing Dependencies, Model Loading Issues, Streamlit Port Already in Use, 🐛 Troubleshooting

### Community 10 - "initChatbot"
Cohesion: 0.43
Nodes (4): initChatbot(), appendMessage(), handleSend(), processQuery()

### Community 13 - "main.py"
Cohesion: 0.32
Nodes (7): load_disease_model(), predict_disease(), cache_resource, Load the trained Keras model once and cache it for the session., Run inference on raw image bytes using the saved trained model. The bytes are…, # NOTE: Do NOT divide by 255. The model was trained via…, render_prediction_ui()

### Community 14 - "load_or_train_model"
Cohesion: 0.50
Nodes (3): load_or_train_model(), cache_resource, Load pre-trained model if available and compatible, otherwise train fresh from…

### Community 17 - "AgriSens-web-app/manifest.json"
Cohesion: 0.20
Nodes (9): background_color, description, display, icons, name, short_name, shortcuts, start_url (+1 more)

### Community 18 - "AgriNex AI Architecture & Model Deployment Guide"
Cohesion: 0.50
Nodes (3): AgriNex AI Architecture & Model Deployment Guide, 🛰️ Live Streamlit Applications, 🤖 Universal AI Kisan Chatbot

## Knowledge Gaps
- **63 isolated node(s):** `name`, `short_name`, `description`, `start_url`, `display` (+58 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AgriNex - Smart Agricultural Intelligence System 🌾` connect `AgriNex - Smart Agricultural Intelligence System 🌾` to `Quick Setup with Virtual Environment`, `🛠️ Tech Stack`, `💻 Usage Examples`, `📊 Model Details`, `🐛 Troubleshooting`?**
  _High betweenness centrality (0.149) - this node is a cross-community bridge._
- **Why does `🚀 Getting Started` connect `Quick Setup with Virtual Environment` to `AgriNex - Smart Agricultural Intelligence System 🌾`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **What connects `name`, `short_name`, `description` to the rest of the system?**
  _63 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AgriNex - Smart Agricultural Intelligence System 🌾` be split into smaller, more focused modules?**
  _Cohesion score 0.10526315789473684 - nodes in this community are weakly interconnected._