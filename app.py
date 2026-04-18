import streamlit as st
import os

from core.document_processor import process_pdf
from core.vector_store import get_db
from langchain_community.llms import Ollama

# ---------------------------
# Page setup
# ---------------------------
st.set_page_config(layout="wide")

# ---------------------------
# Init LLM & DB
# ---------------------------
llm = Ollama(model="llama3.2:3b")
db = get_db()

# ---------------------------
# Folders
# ---------------------------
os.makedirs("storage/uploads", exist_ok=True)
os.makedirs("storage/notes", exist_ok=True)

# ---------------------------
# Sidebar (LEFT)
# ---------------------------
with st.sidebar:
    st.title("📄 Upload PDFs")

    uploaded_files = st.file_uploader(
        "Upload PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []

    web_search = st.checkbox("🌐 Enable Web Search")

# ---------------------------
# Process Uploads
# ---------------------------
if uploaded_files:
    for file in uploaded_files:
        save_path = os.path.join("storage/uploads", file.name)

        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

        chunks = process_pdf(save_path)
        db.add_documents(chunks)

        st.sidebar.success(f"{file.name} processed! Chunks: {len(chunks)}")

# ---------------------------
# Layout (CENTER + RIGHT)
# ---------------------------
col1, col2 = st.columns([2, 1])

# ===========================
# CENTER: CHAT
# ===========================
with col1:
    st.title("💬 Chat with Documents")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "last_response" not in st.session_state:
        st.session_state.last_response = ""

    if "last_question" not in st.session_state:
        st.session_state.last_question = ""

    # Show history
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    user_input = st.chat_input("Ask something...")

    if user_input:
        # Save user message
        st.session_state.messages.append({"role": "user", "content": user_input})
        st.chat_message("user").write(user_input)

        # Retrieve docs
        docs = db.similarity_search(user_input, k=4)
        context = "\n".join([d.page_content for d in docs]) if docs else "No relevant data found."

        prompt = f"""
        Answer ONLY using the context below:

        {context}

        Question: {user_input}
        """

        response = llm.invoke(prompt)

        # Save last response (IMPORTANT FIX)
        st.session_state.last_response = response
        st.session_state.last_question = user_input

        # Show response
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.chat_message("assistant").write(response)

    # 🔥 Save button OUTSIDE input block
    if st.session_state.last_response:
        if st.button("💾 Save this response"):
            note_text = f"### Question\n{st.session_state.last_question}\n\n### Answer\n{st.session_state.last_response}\n\n---\n\n"

            with open("storage/notes/notes.md", "a", encoding="utf-8") as f:
                f.write(note_text)

            st.success("Note saved!")

# ===========================
# RIGHT: NOTES PANEL
# ===========================
with col2:
    st.subheader("📒 Saved Notes")

    notes_path = "storage/notes/notes.md"

    if os.path.exists(notes_path):
        with open(notes_path, "r", encoding="utf-8") as f:
            content = f.read()

        notes = content.split("---")

        for i, note in enumerate(notes):
            note = note.strip()
            if note:
                with st.expander(f"Note {i+1}"):
                    st.write(note)

        st.download_button(
            "⬇ Download All Notes",
            content,
            file_name="notes.md"
        )
    else:
        st.info("No notes saved yet.")