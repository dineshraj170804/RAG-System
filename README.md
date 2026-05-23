# 📚 Ask Your PDF Anything

An AI-powered PDF Question Answering application built using **Streamlit, Sentence Transformers, FAISS, and OpenAI**.

This project allows users to upload PDF documents and ask questions directly from the document content using **semantic search** and **Retrieval-Augmented Generation (RAG)**.

---

## 🚀 Features

✅ Upload PDF documents  
✅ Extract text from PDFs automatically  
✅ Smart text chunking with overlap  
✅ Semantic embeddings using Sentence Transformers  
✅ Fast vector similarity search using FAISS  
✅ AI-generated answers using OpenAI GPT  
✅ Displays source chunks for transparency  
✅ Simple and interactive Streamlit UI  

---

## 🖼️ Application Workflow

```text
Upload PDF
    ↓
Extract Text (PyPDF2)
    ↓
Split into Chunks
    ↓
Generate Embeddings
    ↓
Store in FAISS Vector Index
    ↓
Ask Questions
    ↓
Retrieve Relevant Chunks
    ↓
Generate Answer using GPT
    ↓
Display Answer + Source Chunks
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core Programming |
| Streamlit | Web Interface |
| PyPDF2 | PDF Text Extraction |
| Sentence Transformers | Text Embeddings |
| FAISS | Vector Similarity Search |
| OpenAI API | Answer Generation |
| NumPy | Numerical Operations |

---

## 📂 Project Structure

```text
project/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
```

---

### 2. Create Virtual Environment (Optional)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Add OpenAI API Key

Create a **.env** file:

```env
OPENAI_API_KEY=your_api_key_here
```

Or set environment variable directly.

---

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 🔍 How It Works

### 1. PDF Reading
The uploaded PDF is read using **PyPDF2**, and text is extracted from all pages.

### 2. Text Chunking
The extracted text is split into overlapping chunks to preserve context and improve answer quality.

### 3. Embedding Generation
Each chunk is converted into vector embeddings using:

```python
all-MiniLM-L6-v2
```

These embeddings capture semantic meaning rather than simple keyword matching.

### 4. FAISS Indexing
The embeddings are stored in a **FAISS vector database** for fast similarity search.

### 5. Question Answering
When a user asks a question:

- Question embedding is generated
- FAISS finds the most relevant chunks
- Relevant context is sent to GPT
- AI generates an answer using only the document content

---

## 📸 Sample UI

### Before Uploading PDF
- Upload option available
- Waiting for PDF

### After Uploading PDF
- PDF indexed successfully
- Ask questions
- Get answers with source chunks

---

## 🎯 Learning Outcomes

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Databases
- NLP Applications
- AI-powered Document Analysis
- Streamlit Deployment

---

## 🔐 Security Note

Do **NOT** upload your real API key to GitHub.

Add `.env` inside `.gitignore`.

---

## 🤝 Contributing

Contributions and improvements are welcome.

Fork the repository and create a pull request.

---

## ⭐ Support

If you found this project useful, consider giving it a **star ⭐** on GitHub.

---

## 📧 Contact

Feel free to connect and share feedback.

Built with ❤️ using Python and AI.
