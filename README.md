# GRC AI Agent: User & Technical Guide​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌

This guide provides a comprehensive overview of the **GRC AI Agent**, its architecture, setup instructions, and usage workflows.

---

## 🌟 1. Project Overview
The **AI-Driven Adaptive Compliance and Governance Assessment Framework Using Retrieval-Augmented Generation (RAG) and Semantic Embeddings** is an AI-Driven Adaptive Compliance and Governance Assessment Framework Using Retrieval-Augmented Generation (RAG). It evaluates internal organizational policies (PDF/DOCX) against industry-standard compliance frameworks like **ISO 27001** and **PCI DSS 4.0**.

### The Hybrid Advantage
The system utilizes a **Hybrid LLM Pipeline**:
- **Privacy Stage**: A local LLM (via Ollama) performs the initial scan of sensitive internal documents.
- **Expert Stage**: An online LLM (Gemini 2.0 Flash) refines the local findings, providing regulatory nuance and standardized scoring.

---

## 🔄 2. System Workflow
The project operates through a modular 4-stage pipeline orchestrated by `main.py`:

| Stage | Module | Description |
| :--- | :--- | :--- |
| **1. Ingestion** | `app/ingestion.py` | Extracts text and splits it into logical policy sections. |
| **2. Embedding** | `app/embedding.py` | Chunks text and stores it in **ChromaDB** using sentence-aware RAG logic. |
| **3. Gap Analysis** | `app/gap_analysis.py` | Runs the Local -> Online audit loop for each control. |
| **4. Export** | `app/export_to_dashboard.py` | Compiles results into `ui/data.js` for the dashboard. |

---

## 📋 3. Pre-requirements
- **Python 3.10+**
- **Ollama**: Required for local LLM execution. [Download here](https://ollama.com/).
- **Gemini API Key**: Required for the refinement stage.

---

## 🛠️ 4. Setup Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables
Set your Gemini API key:
- **Windows**: `$env:GOOGLE_API_KEY="your_api_key_here"`
- **Linux/Mac**: `export GOOGLE_API_KEY="your_api_key_here"`

### Step 3: Prepare Local Models
```bash
ollama pull phi3:mini
```

### Step 4: Add Your Policies
Place policy documents into `data/input/`. (Default: `sample policy.pdf`)

---

## 🚀 5. Usage Guide

### Production Audit
Run the main interactive script:
```bash
python main.py
```

### Presentation/Demo Mode
If you want to show the tool without running heavy LLMs, use the simulation:
```bash
python demo_simulation.py
```

### Viewing Results
Once the audit finishes, open **`ui/index.html`** in any web browser to explore the interactive dashboard.

---

## ⚙️ 6. Technical Configuration
All system paths, model names, and RAG parameters are centralized in:
👉 **`app/config.py`**

*Modify this file to change default LLM models, database locations, or chunk sizes.*

---

## 📁 7. Repository Structure
```text
grc-ai-agent/
├── app/                  # Core logic package
├── data/                 # Input, Output, and Frameworks
├── ui/                   # Frontend Dashboard
├── main.py               # Production Entry Point
├── demo_simulation.py    # Demo/Presentation Script
├── README.md             # Project Documentation
├── requirements.txt      # Python Dependencies
└── .gitignore            # Version control exclusions
```

---

## ⚠️ 8. Troubleshooting
- **Ollama Error**: Ensure Ollama is running in your system tray.
- **429 Rate Limit**: The system automatically retries Gemini calls with exponential backoff.
- **No Evidence Found**: Ensure your PDF is text-readable (not a scanned image) or use an OCR-preprocessed version.
