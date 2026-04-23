import os
import requests
import base64
from flask import Flask, request, jsonify, send_from_directory
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

app = Flask(__name__, static_folder="static")

_vectorstore = None

def get_vectorstore():
    global _vectorstore
    if _vectorstore is None:
        docs_path = os.path.join(os.path.dirname(__file__), "data", "sample_contract.txt")
        loader = TextLoader(docs_path)
        documents = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
        texts = text_splitter.split_documents(documents)
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        _vectorstore = FAISS.from_documents(texts, embeddings)
    return _vectorstore

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/rag", methods=["POST"])
def rag_query():
    data = request.json
    hf_token = data.get("token", "")
    query = data.get("query", "")
    style = data.get("style", "Standard QA")

    if not hf_token or not query:
        return jsonify({"error": "Missing token or query"}), 400

    try:
        vs = get_vectorstore()
        retriever = vs.as_retriever(search_kwargs={"k": 2})

        llm = ChatOpenAI(
            model="meta-llama/Meta-Llama-3-8B-Instruct",
            api_key=hf_token,
            base_url="https://router.huggingface.co/v1",
            max_tokens=256,
            temperature=0.1,
        )

        if style == "Legal Persona (Role-based)":
            template = """You are a highly experienced Corporate Lawyer. Review the provided contract excerpts and answer the client's question strictly based on the text. Be professional and precise.
Contract Excerpt: {context}
Client Question: {question}
Lawyer's Advice:"""
        elif style == "Summarizer (Few-Shot)":
            template = """Summarize the core point of the context related to the given query in exactly one short sentence.
Context: {context}
Query: {question}
One-Sentence Summary:"""
        else:
            template = """Use the following context to answer the question. If you don't know the answer, say so.
Context: {context}
Question: {question}
Answer:"""

        prompt = PromptTemplate(template=template, input_variables=["context", "question"])

        def format_docs(docs):
            return "\n\n".join(d.page_content for d in docs)

        chain = (
            {"context": retriever | format_docs, "question": RunnablePassthrough()}
            | prompt
            | llm
            | StrOutputParser()
        )

        answer = chain.invoke(query)
        return jsonify({"answer": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/image", methods=["POST"])
def generate_image():
    data = request.json
    hf_token = data.get("token", "")
    prompt = data.get("prompt", "")
    negative_prompt = data.get("negative_prompt", "")

    if not hf_token or not prompt:
        return jsonify({"error": "Missing token or prompt"}), 400

    try:
        # Use HF Router with the new inference provider format
        API_URL = "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell"
        headers = {
            "Authorization": f"Bearer {hf_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "inputs": prompt,
            "parameters": {
                "negative_prompt": negative_prompt,
                "num_inference_steps": 4
            }
        }
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        if response.status_code == 200:
            img_b64 = base64.b64encode(response.content).decode("utf-8")
            return jsonify({"image": img_b64})
        else:
            return jsonify({"error": f"HF API Error {response.status_code}: {response.text}"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    print("\n✅  Server running at http://127.0.0.1:5000\n")
    app.run(debug=False, port=5000)
