# 📘 NotebookLM Replica (Capstone Project)

## 📌 Project Overview

This project is a simplified version of NotebookLM built using Streamlit, LangChain, Ollama, and ChromaDB.

It allows users to upload PDF documents, ask questions, and receive answers based on the document content using Retrieval-Augmented Generation (RAG). Users can also save important responses as notes.

---

## 🚀 Features

* 📄 Upload PDF files
* ✂️ Automatic text chunking
* 🧠 Vector storage using ChromaDB
* 💬 Chat with documents (RAG)
* 💾 Save important answers as notes
* 📒 View saved notes
* ⬇ Download notes

---

## 🛠 Tech Stack

* Python
* Streamlit
* LangChain
* Ollama (llama3.2:3b)
* ChromaDB

---

## ⚙️ Setup Instructions

### 1. Install Ollama

Download from:
https://ollama.com

### 2. Pull required models

Run:
ollama pull llama3.2:3b
ollama pull nomic-embed-text

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run the application

streamlit run app.py

---

## 📂 Project Structure

notebook-lm/
│
├── app.py
├── core/
│   ├── document_processor.py
│   ├── vector_store.py
│
├── storage/
│
└── README.md

---

## 📸 Screenshots


<img width="1911" height="962" alt="image" src="https://github.com/user-attachments/assets/818ae453-b967-4919-ab73-c8d2768cce0f" />

<img width="1904" height="861" alt="image" src="https://github.com/user-attachments/assets/f27d08d9-0870-490f-a903-f8ac8b0d2324" />





---

## 📌 Future Improvements

* Web search integration (Tavily)
* Agent-based system
* LangGraph workflow

---

## 👨‍💻 Author

Yoga Sree
