# Contract Q&A and FLUX Image Studio

A Flask app with two independent demos. Ask questions about a sample employment agreement using retrieval-augmented generation (RAG), or turn a text prompt into an image with FLUX.1-schnell.

## Try the contract assistant

Open **RAG Pipeline** and ask **“How much notice must either party give to end the agreement?”** Compare the answer with [section 5 of the agreement](data/sample_contract.txt). The standard notice period is 30 days in writing. The same clause also describes an exception for a confidentiality breach.

Try the question again with **Summarizer**. Does the shorter answer preserve the exception?

1. On the first question, LangChain splits the sample into passages of up to 300 characters with up to 50 characters of overlap.
2. MiniLM embeds the passages locally. FAISS stores the vectors in memory and finds the two closest passages for each question.
3. Flask sends the question and those passages to Llama 3 8B Instruct through Hugging Face. The selected prompt requests a direct answer, a legal-style response or a one-sentence summary.

The app reads one bundled text file. Verify answers against the original agreement, especially when a clause contains exceptions.

## Try image generation

Open **Image Generation** and try *“A quiet courtroom at dusk, watercolor on textured paper.”* Change only the lighting and compare the results. This tab sends a separate prompt to FLUX.1-schnell and does not use the contract.

## Run locally

Use Python 3.10 or newer and a Hugging Face token with inference access to the configured models.

```bash
git clone https://github.com/Abhiraj-H/contract-rag-and-flux.git
cd contract-rag-and-flux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell. Open [localhost:5000](http://127.0.0.1:5000) and enter your token in the local interface. The first question may take longer while MiniLM downloads.

**Data handling.** The browser sends the token to the local Flask server, which uses it for Hugging Face requests. Use sample data and keep credentials out of the repository. Both demos depend on hosted model availability and account permissions.

## Code

| Component | Purpose |
| --- | --- |
| [Flask backend](app.py) | Defines the retrieval pipeline and the `/api/rag` and `/api/image` routes |
| [Browser interface](static/index.html) | Presents the architecture, question form and image controls |
| [Request handlers](static/script.js) | Submit prompts and display responses or errors |

Built by Abhiraj Hiwale.
