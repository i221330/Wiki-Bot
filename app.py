import streamlit as st
from chatbot.rag_chain import build_chain, ask

st.set_page_config(page_title="Wikipedia RAG Chatbot", page_icon="🔍")
st.title("Wikipedia RAG Chatbot")
st.caption("Ask anything about the Wikipedia articles loaded into the knowledge base.")

@st.cache_resource(show_spinner="Loading knowledge base...")
def get_chain():
    return build_chain()

chain = get_chain()

if "history" not in st.session_state:
    st.session_state.history = []

query = st.chat_input("Ask a question...")

if query:
    with st.spinner("Thinking..."):
        response = ask(chain, query)

    st.session_state.history.append({"question": query, "answer": response["answer"], "sources": response["sources"]})

for entry in reversed(st.session_state.history[-5:]):
    with st.chat_message("user"):
        st.write(entry["question"])
    with st.chat_message("assistant"):
        st.write(entry["answer"])
        if entry["sources"]:
            with st.expander("Sources"):
                seen = set()
                for doc in entry["sources"]:
                    src = doc.metadata.get("source", "unknown")
                    title = doc.metadata.get("title", src)
                    if src not in seen:
                        st.markdown(f"**[{title}]({src})**")
                        seen.add(src)
                    st.caption(doc.page_content[:300] + ("..." if len(doc.page_content) > 300 else ""))
                    st.divider()
