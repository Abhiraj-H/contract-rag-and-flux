# Contract Q&A and FLUX Image Studio

A Flask app with two independent demos. Ask questions about a sample employment agreement using retrieval-augmented generation (RAG), or turn a text prompt into an image with FLUX.1-schnell.

![Contract search with local source excerpts](interface.jpg)

```mermaid
flowchart LR
    A[Sample or uploaded text] --> B[MiniLM] --> C[FAISS] --> D[Two source passages]
    D --> E[Optional Llama answer]
    F[Image prompt] --> G[FLUX image]
```

## Try the contract assistant

Open **RAG Pipeline** and ask **“How much notice must either party give to end the agreement?”** Compare the answer with [section 5 of the agreement](data/sample_contract.txt). The standard notice period is 30 days in writing. The same clause also describes an exception for a confidentiality breach.

Try the question again with **Summarizer**. Does the shorter answer preserve the exception?

1. The app splits text at paragraph breaks. Long paragraphs use windows of 500 characters with 50 characters of overlap.
2. MiniLM embeds the passages locally. FAISS stores the vectors in memory and finds the two closest passages for each question.
3. With a token, Flask sends the question and those passages to Llama 3 8B Instruct through Hugging Face. The selected prompt requests a direct answer, a legal-style response or a one-sentence summary.

Upload a UTF-8 `.txt` file up to 64 KiB and 1,200 lines, or use the bundled agreement. Each upload gets its own in-memory index for that request. The interface shows the retrieved excerpts with passage numbers. Check generated citations against the text. Verify answers against the original agreement, especially when a clause contains exceptions.

## Try image generation

Open **Image Generation** and try *“A quiet courtroom at dusk, watercolor on textured paper.”* Change only the lighting and compare the results. This tab sends a separate prompt to FLUX.1-schnell and does not use the contract.

## Run locally

Tested with Python 3.12. A Hugging Face inference token is optional for search and required for generation.

```bash
git clone https://github.com/Abhiraj-H/contract-rag-and-flux.git
cd contract-rag-and-flux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell. Open [localhost:5000](http://127.0.0.1:5000) and leave the token blank for local retrieval. Add it for hosted answers or images. The first question may take longer while MiniLM downloads.

**Data handling.** The browser sends the token to the local Flask server, which uses it for Hugging Face requests. Use sample data and keep credentials out of the repository. Hosted responses depend on model availability and account permissions. Never upload confidential contracts.

## Retrieval evaluation

**Local result: 6 of 6 expected clauses appeared in the top two passages** using MiniLM on the bundled sample.

Run `python evaluate.py` to check whether each of six questions retrieves the expected clause within the first two passages. The test covers one sample agreement and does not measure generated answer quality. Run `python -m unittest` to check file limits and request isolation without model downloads.

## Code

| Component | Purpose |
| --- | --- |
| [Flask backend](app.py) | Defines the retrieval pipeline and the `/api/rag` and `/api/image` routes |
| [Browser interface](static/index.html) | Presents the architecture, question form and image controls |
| [Request handlers](static/script.js) | Submit prompts and display responses or errors |

Built by Abhiraj Hiwale.
