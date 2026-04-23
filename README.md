# GenAI Lab — RAG & Stable Diffusion Explorer 🚀

A full-stack Generative AI application featuring a **Legal Document Assistant (RAG)** and **AI Image Generation (Stable Diffusion)**. Built with Flask, LangChain, and Hugging Face.

## ✨ Features

- **⚖️ Legal RAG Pipeline**: 
  - Semantic search over legal contracts using **FAISS** and **Sentence Transformers**.
  - Context-aware answers powered by **Llama-3-8B-Instruct**.
  - Support for multiple prompt engineering styles (Standard, Legal Persona, Summarizer).
- **🎨 AI Image Generation**: 
  - Text-to-image generation using the **FLUX.1-schnell** model via Hugging Face.
  - Full control over positive and negative prompts for precise visual outputs.
- **💎 Premium UI**: 
  - Modern, responsive dark-themed dashboard with glassmorphism effects.
  - Interactive architecture visualizations.

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **GenAI Orchestration**: LangChain (LCEL)
- **Vector Database**: FAISS
- **Models**:
  - LLM: Meta-Llama-3-8B-Instruct
  - Embeddings: all-MiniLM-L6-v2
  - Image Gen: FLUX.1-schnell
- **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (ES6+)

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- A Hugging Face Access Token (with Inference permissions)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Abhiraj-H/GENAI_mini.git
   cd GENAI_mini
   ```

2. **Set up Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   TOKENIZERS_PARALLELISM=false python app.py
   ```

5. **Access the App**:
   Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## 📄 Project Structure
```text
.
├── app.py                     # Flask server & RAG logic
├── requirements.txt           # Python dependencies
├── data/
│   └── sample_contract.txt    # Dataset for RAG
├── static/
│   ├── index.html             # Frontend structure
│   ├── style.css              # Premium styling
│   └── script.js              # Frontend logic
└── Final_Report_Abhiraj_Hiwale.md # Academic report
```

---
**Developed by Abhiraj Hiwale** (PRN: 123B1C001)
