"""Chat UI. Run with: streamlit run src/ragapp/ui.py (the API must be running)."""

import os

import httpx
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")
MODES = {"RAG": "rag", "RAG + query rewriting": "rag_rewrite", "Agent": "agent"}


def send_feedback(conversation_id: str, key: str) -> None:
    value = st.session_state[key]
    if value is not None:
        body = {"conversation_id": conversation_id, "score": 1 if value == 1 else -1}
        try:
            httpx.post(f"{API_URL}/feedback", json=body, timeout=10).raise_for_status()
        except httpx.HTTPError as error:
            st.toast(f"Feedback was not saved: {error}")


st.title("LLM Zoomcamp assistant")
mode = MODES[st.sidebar.radio("Mode", list(MODES))]
history = st.session_state.setdefault("history", [])

if question := st.chat_input("Ask a question"):
    with st.spinner("Thinking..."):
        try:
            reply = httpx.post(
                f"{API_URL}/ask", json={"question": question, "mode": mode}, timeout=120
            )
            reply.raise_for_status()
            history.append({"question": question, **reply.json()})
        except httpx.HTTPStatusError as error:
            st.error(error.response.text)
        except httpx.HTTPError as error:
            st.error(f"Could not reach the API at {API_URL}: {error}")

for turn in history:
    st.chat_message("user").write(turn["question"])
    with st.chat_message("assistant"):
        st.write(turn["answer"])
        with st.expander("Sources"):
            for source in turn["sources"]:
                st.write(f"**{source['section']}**: {source['question']}")
        key = f"feedback-{turn['conversation_id']}"
        st.feedback("thumbs", key=key, on_change=send_feedback, args=(turn["conversation_id"], key))
