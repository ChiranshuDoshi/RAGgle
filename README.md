# 🧩 RAGgle – Local PDF Q\&A Assistant

**RAGgle** is a local Retrieval-Augmented Generation (RAG) application that lets you upload PDFs and ask questions about their content. Powered by a local LLM and Chroma vector database, RAGgle gives you answers instantly—without sending your documents to the cloud.

---

## 🚀 Features

* **Local RAG**: Fully offline PDF processing.
* **PDF Uploads**: Easily add multiple PDFs to your knowledge base.
* **Intelligent Q\&A**: Ask questions in natural language and get detailed answers.
* **Context Awareness**: Only relevant chunks are retrieved for answering.
* **Frontend Interface**: Streamlit web app for seamless interactions.
* **Persistent Database**: Chroma database stores embeddings to avoid reprocessing.

---

## 🛠️ Installation

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/RAGgle.git
cd RAGgle
```

2. **Set up a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

> Make sure `chromadb`, `langchain`, `streamlit`, and `PyPDF2` are installed.

---

## 📂 Usage

1. **Run the Streamlit app**

```bash
streamlit run test.py
```

2. **Upload PDFs** – Drag and drop PDFs into the interface.

3. **Ask questions** – Type your query and get detailed answers.

---

## 🧩 How RAGgle Works

1. **PDF Processing**

   * Splits PDFs into chunks using `RecursiveCharacterTextSplitter`.
   * Generates embeddings for each chunk via `OllamaEmbeddings`.

2. **Database Storage**

   * Stores embeddings in a local Chroma database (`chroma_db`).

3. **Question Answering**

   * Retrieves the most relevant chunks.
   * Uses a local LLM to generate coherent answers.

---

## ⚡ Example

```text
Upload: Mahabharata.pdf
Question: Who is Krishna in the Mahabharata?
Answer: Krishna is the divine charioteer, philosopher, and guide to Arjuna. He plays a central role in the epic…
```

---

## 🛡️ Privacy & Security

* All processing is local.
* Documents never leave your machine.
* Database is stored locally (`chroma_db`).

---

## 📝 Future Enhancements

* Support for additional document types (Word, TXT).
* Show which PDFs are in the current knowledge base.
* Enhanced summarization and long-answer generation.
* Multi-user web interface.

---

## 📣 License

MIT License – see [LICENSE](LICENSE).

---

## 💡 Credits

Built with [LangChain](https://www.langchain.com/), [Chroma](https://www.trychroma.com/), [Streamlit](https://streamlit.io/), and local LLM powered by [Ollama](https://ollama.com/).
