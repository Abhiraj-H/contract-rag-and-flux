# Generative AI FA2 Project Report

**Name:** Abhiraj Hiwale  
**PRN:** 123B1C001  
**Subject:** Generative AI FA2  
**Topic:** Legal Document Intelligence & Generative Art System  

---

## 1. Problem Definition & Architecture Design (Criteria 1)

### Use Case: Legal Document Assistant
In the legal industry, professionals are often overwhelmed by the volume of contracts and case files. Traditional search methods (keyword-based) fail to capture the semantic nuance of legal clauses. 
**Objective:** To build an intelligent RAG (Retrieval-Augmented Generation) system that allows users to query legal documents in natural language and receive grounded, accurate answers.

### RAG Architecture Design
The system follows a classic RAG pattern to ensure data privacy and accuracy:
- **Retriever:** Uses `FAISS` for dense vector retrieval.
- **Generator:** `Llama-3-8B-Instruct` hosted on Hugging Face Inference Router.
- **Embeddings:** `all-MiniLM-L6-v2` for semantic representation.

### Stable Diffusion Design
The system implements a text-to-image pipeline using `FLUX.1-schnell` (a state-of-the-art latent diffusion model) to generate conceptual legal imagery (e.g., "A futuristic courtroom"), demonstrating the power of conditional generation.

---

## 2. RAG Implementation (Criteria 2)

### Tools & Frameworks
- **LangChain (LCEL):** Used to orchestrate the pipeline using the modern "Chain" syntax.
- **Flask:** Used to build a robust, high-performance web interface.
- **FAISS:** Used as the high-speed in-memory vector database.
- **Hugging Face Hub:** Used for serverless inference of both the LLM and the Diffusion model.

### Implementation Workflow
1. **Document Loading:** Ingesting `sample_contract.txt`.
2. **Chunking:** Using `RecursiveCharacterTextSplitter` with 300-character chunks and 50-character overlap to preserve context.
3. **Indexing:** Generating embeddings and storing them in a FAISS index.
4. **Retrieval:** Fetching the top-K relevant chunks based on user query.
5. **Augmentation:** Feeding chunks into the Llama-3 prompt.

---

## 3. Prompt Engineering in RAG (Criteria 3)

The project demonstrates three distinct prompt engineering techniques to control output quality:

1. **Standard QA (Zero-Shot):** Direct factual retrieval focused on precision.
2. **Legal Persona (Role-Based):** Instructing the LLM to act as a "Senior Corporate Lawyer," resulting in professional, advisory-style responses.
3. **Summarizer (Few-Shot/Constrained):** Forcing the model to output a single-sentence summary of the retrieved context.

**Result:** By adjusting the system prompt, we successfully controlled the model's tone, verbosity, and reasoning style without retraining the model.

---

## 4. Stable Diffusion Understanding (Criteria 4)

### Core Components
- **VAE (Variational Autoencoder):** Compresses high-resolution images into a low-dimensional latent space for efficient processing.
- **U-Net:** The primary engine that predicts and removes noise from the latent representation iteratively.
- **Text Encoder (CLIP):** Transforms human prompts into mathematical vectors that steer the U-Net via cross-attention.
- **Scheduler:** Manages the mathematical steps of the diffusion process (e.g., DDIM).

### Setup
We utilized the **Hugging Face Inference Router** to call the **FLUX.1-schnell** model. This setup allows for rapid inference (4-step distillation) without requiring a high-end local GPU.

---

## 5. Inference & Prompting (Criteria 5)

### Image Generation Logic
The system allows for dual-prompting:
- **Positive Prompt:** Defines the primary subject, style, and lighting.
- **Negative Prompt:** Explicitly instructs the model to avoid "blurry", "low quality", or "distorted" artifacts.

### Variation Analysis
By modifying prompt descriptors (e.g., "cyberpunk style" vs. "oil painting"), we demonstrated how the CLIP encoder influences the U-Net's denoising path. We also utilized **Classifier-Free Guidance (CFG)** via negative prompts to significantly reduce visual noise and improve anatomical consistency in generated outputs.

---

## Conclusion
This project successfully integrates **Retrieval-Augmented Generation** for factual accuracy and **Latent Diffusion** for creative generation, providing a comprehensive demonstration of modern Generative AI capabilities in a single, user-friendly Flask application.
