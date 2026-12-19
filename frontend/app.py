
import streamlit as st
import requests
import uuid


API_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Smart Knowledge AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []


st.markdown("""
<style>
.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263247;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

.stButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 9px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #1D4ED8;
    color: white;
    border: none;
}

[data-testid="stChatMessage"] {
    background: #172033;
    border: 1px solid #263247;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    background: #172033;
}

[data-testid="stFileUploader"] {
    background: #172033;
    border: 1px dashed #3B82F6;
    border-radius: 12px;
    padding: 10px;
}

hr {
    border-color: #263247;
}

</style>
""", unsafe_allow_html=True)


# SIDEBAR

with st.sidebar:

    st.markdown("# 🤖 Smart Knowledge")

    st.caption("Your AI Document Assistant")

    st.divider()

    if st.button("＋ New Chat", use_container_width=True):

        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.markdown("### 📁 Knowledge Base")

    uploaded_file = st.file_uploader(
        "Upload your documents",
        type=["pdf", "txt"]
    )

    if uploaded_file is not None:

        if st.button("Upload Document", use_container_width=True):

            with st.spinner("Processing document..."):

                try:

                    response = requests.post(
                        f"{API_URL}/documents/upload",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                uploaded_file.type
                            )
                        },
                        timeout=300
                    )

                    response.raise_for_status()

                    result = response.json()

                    st.success("Document indexed successfully!")

                    st.write(f"**File:** {result['filename']}")

                    st.write(
                        f"**Chunks:** {result['chunks_indexed']}"
                    )

                    if result["filename"] not in st.session_state.uploaded_files:
                        st.session_state.uploaded_files.append(
                            result["filename"]
                        )

                except requests.RequestException as error:

                    st.error(f"Upload failed: {error}")

    st.divider()

    st.markdown("### 📚 Uploaded Documents")

    if st.session_state.uploaded_files:

        for filename in st.session_state.uploaded_files:
            st.markdown(f"📄 {filename}")

    else:

        st.caption("No documents uploaded in this session.")

    st.divider()

    st.markdown("### ⚙️ System")

    try:

        health = requests.get(
            f"{API_URL}/health",
            timeout=3
        )

        if health.status_code == 200:
            st.success("Backend Connected")
        else:
            st.error("Backend Unavailable")

    except requests.RequestException:

        st.error("Backend Disconnected")


# MAIN PAGE

st.markdown(
    "<h1 style='text-align:center;'>Smart Knowledge AI Agent</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#94A3B8;'>"
    "Ask questions and get intelligent answers from your documents."
    "</p>",
    unsafe_allow_html=True
)

st.divider()


if not st.session_state.messages:

    st.markdown(
        "<h3 style='text-align:center;margin-top:80px;'>"
        "👋 Welcome to Smart Knowledge AI"
        "</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#94A3B8;'>"
        "Upload a PDF or TXT document and start asking questions."
        "</p>",
        unsafe_allow_html=True
    )


# CHAT HISTORY

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message.get("sources"):

            st.caption(
                "📚 Sources: " + ", ".join(message["sources"])
            )


# CHAT INPUT

question = st.chat_input(
    "Ask anything about your documents..."
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("AI Agent is thinking..."):

            try:

                response = requests.post(
                    f"{API_URL}/chat/ask",
                    json={
                        "question": question,
                        "thread_id": st.session_state.thread_id
                    },
                    timeout=300
                )

                response.raise_for_status()

                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])

                st.write(answer)

                if sources:

                    st.caption(
                        "📚 Sources: " + ", ".join(sources)
                    )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.RequestException as error:

                error_message = f"Error: {error}"

                st.error(error_message)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message
                })
