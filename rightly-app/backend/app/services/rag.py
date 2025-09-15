from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain.llms import OpenAI

def setup_rag():
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma(persist_directory="../vector_db", embedding_function=embeddings)
    llm = OpenAI(model="gpt-4o-mini")

    prompt_template = """
    You are a legal assistant for Indian laws. Explain simply in {language}.
    If unsure, say "Consult a professional lawyer."
    Context: {context}
    Question: {question}
    """
    PROMPT = PromptTemplate(template=prompt_template, input_variables=["context", "question", "language"])
    return RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        chain_type_kwargs={"prompt": PROMPT}
    )