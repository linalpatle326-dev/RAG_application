# RAG Application

A Retrieval-Augmented Generation (RAG) application that answers questions using your own documents. Instead of relying only on what a language model already knows, the app first finds the most relevant passages in your data and gives them to the model as context. The answers are grounded in your documents and more accurate.

## How it works

```
Documents ──▶ Split into chunks ──▶ Embeddings ──▶ Vector store
                                                       │
Question ──▶ Embed question ──▶ Retrieve top chunks ◀──┘
                                       │
                                       ▼
                          LLM (question + retrieved context) ──▶ Answer
```

1. **Load:** documents (PDF, text or other files) are read into the app.
2. **Chunk:** each document is split into small overlapping pieces so retrieval is precise.
3. **Embed:** each chunk is converted into a vector that captures its meaning.
4. **Store:** the vectors are saved in a vector database.
5. **Retrieve:** when you ask a question, it is embedded and the most similar chunks are found.
6. **Generate:** the question and the retrieved chunks are sent to the language model, which writes the answer.

## Features

- Ask questions about your own documents
- Answers grounded in the retrieved context
- Semantic search instead of keyword matching
- Simple interface for uploading documents and chatting

## Project structure

Update this to match your actual files.

```
.
├── README.md
├── app.py             # User interface
├── rag.py             # Loading, chunking, embedding, retrieval, generation
├── data/              # Source documents
├── requirements.txt   # Dependencies
├── .env.example       # Template for API keys
└── .gitignore
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/linalpatle326-dev/RAG_application.git
cd RAG_application
```

### 2. Install dependencies

With uv:

```bash
uv venv
uv pip install -r requirements.txt
```

Or with pip:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Add your API keys

Copy `.env.example` to `.env` and fill in the keys your project uses, for example:

```
GROQ_API_KEY=your_key_here
```

Never commit your `.env` file. It is listed in `.gitignore`.

## Usage

```bash
streamlit run app.py
```

Open http://localhost:8501, add your documents and ask a question. If your app runs from the terminal instead, use `python app.py`.

## Configuration

Fill in the values you used.

| Setting | Value |
|---------|-------|
| Language model | e.g. a Groq-hosted Llama model |
| Embedding model | e.g. sentence-transformers/all-MiniLM-L6-v2 |
| Vector store | e.g. FAISS or Chroma |
| Chunk size / overlap | e.g. 1000 / 200 |
| Retrieved chunks (k) | e.g. 4 |

## Tech stack

- Python
- LangChain
- A vector database such as FAISS or Chroma
- An embedding model
- A large language model
- Streamlit (if you use a web interface)

## Limitations and ideas for improvement

- Answer quality depends on how well the documents are chunked and how relevant the retrieved passages are.
- If the answer is not in the documents, the model may still guess, so a prompt that tells it to say "I don't know" helps.
- Possible upgrades: show source citations with each answer, add reranking, support more file types, keep chat history, and evaluate answer quality.

## License

Add a license of your choice, for example MIT.
