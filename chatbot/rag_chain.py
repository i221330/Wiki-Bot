from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from etl.embedder import load_vectorstore
from config import CHAT_MODEL, TOP_K

load_dotenv()

PROMPT_TEMPLATE = """You are a helpful assistant. Use ONLY the context below to answer the question.
If the answer is not contained in the context, say "I don't have enough information to answer that."
Do not make up or infer information beyond what is provided.

Context:
{context}

Question: {question}

Answer:"""


def build_chain() -> RetrievalQA:
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=PROMPT_TEMPLATE,
    )

    llm = ChatOpenAI(model=CHAT_MODEL, temperature=0)

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": prompt},
    )
    return chain


def ask(chain: RetrievalQA, query: str) -> dict:
    result = chain.invoke({"query": query})
    return {
        "answer": result["result"],
        "sources": result["source_documents"],
    }
