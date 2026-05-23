import streamlit as st
from sentence_transformers import SentenceTransformer
from PyPDF2 import PdfReader
import faiss, numpy as np, openai, os
import re

# Set your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

# 1. Read PDF
def load_pdf(file):
    reader = PdfReader(file)
    return " ".join(page.extract_text() or "" for page in reader.pages)

# # 2. Chunk text
# def chunk_text(text, size=800, overlap=200):
#     chunks = []
#     for i in range(0, len(text), size - overlap):
#         chunks.append(text[i:i+size].strip())
#     return [c for c in chunks if c]

def chunk_text(text, size=800, overlap=200):
    # Step 1: Split text into sentences using regular expressions
    sentences = re.split(r'(?<=[.!?]) +', text)
    
    chunks = []
    current_chunk = ""
    
    # Step 2: Combine sentences into chunks up to the size limit
    for sentence in sentences:
        # If adding the next sentence fits, add it
        if len(current_chunk) + len(sentence) <= size:
            current_chunk += " " + sentence
        else:
            # Add the chunk to the list
            chunks.append(current_chunk.strip())
            
            # Step 3: Keep overlap for continuity
            # Take last 'overlap' characters from the previous chunk
            current_chunk = current_chunk[-overlap:] + " " + sentence
    
    # Step 4: Add any remaining text
    if current_chunk.strip():
        chunks.append(current_chunk.strip())
    
    return chunks


# 3. Embed text
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
def embed_texts(texts):
    arr = embed_model.encode(texts, show_progress_bar=False)
    return np.array(arr, dtype='float32')

# 4. Build FAISS index
def build_index(vectors):
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms==0] = 1
    vecs = vectors / norms
    dim = vecs.shape[1]
    idx = faiss.IndexFlatIP(dim)
    idx.add(vecs)
    return idx, vecs

# 5. Answer question
def answer_question(question, chunks, index, top_k=3):
    qv = embed_texts([question])
    qv = qv / (np.linalg.norm(qv)+1e-9)   # tuning for numerical stability to comparte with FAISS indexed vectors
    D, I = index.search(qv, top_k)
    
    # Merge adjacent chunks for better context
    merged_contexts = []
    used_indices = []
    for i in I[0]:
        start = max(i - 1, 0)
        end = min(i + 2, len(chunks))  # includes i+1
        merged = "\n".join(chunks[j] for j in range(start, end))
        merged_contexts.append(merged)
        used_indices.append((start, end - 1))  # for display


    context = "\n---\n".join(chunks[i] for i in I[0])
    prompt = f"Use only the context to answer. If unknown, say 'I don't know.'\n\nCONTEXT:\n{context}\n\nQuestion: {question}\nAnswer:"
    resp = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role":"user","content":prompt}],
        temperature=0.0
    )
    return resp.choices[0].message.content, [{"chunk_idx":int(i), "score":float(s)} for s,i in zip(D[0], I[0])]

#  Streamlit UI
st.title("📚 Ask Your PDF Anything")

uploaded_file = st.file_uploader("Upload a PDF", type="pdf")
if uploaded_file:
    with st.spinner("Reading and indexing PDF..."):
        text = load_pdf(uploaded_file)
        chunks = chunk_text(text)
        vecs = embed_texts(chunks)
        index, vecs_norm = build_index(vecs)
    st.success("PDF loaded and indexed!")

    question = st.text_input("Ask a question based on the PDF")
    if question:
        with st.spinner("Searching and answering..."):
            answer, sources = answer_question(question, chunks, index)
        st.markdown("### ✅ Answer")
        st.write(answer)

        st.markdown("### 🔍 Source Chunks")
        for src in sources:
            st.markdown(f"**Chunk {src['chunk_idx']} (Score: {src['score']:.4f})**")
            st.write(chunks[src['chunk_idx']])
