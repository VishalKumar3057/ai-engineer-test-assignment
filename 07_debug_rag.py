# Task Q2: Debug a broken LangChain RAG pipeline
# Identifying and fixing 3 hidden bugs in a typical RAG setup.

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def run_debugged_rag(documents):
    """
    RAG Implementation with identified bugs fixed and modern LCEL structure.
    LCEL (LangChain Expression Language) is the production-standard way to build chains.
    """
    
    # --- BUG 1: Naive Splitting without Overlap ---
    # FIX: Use RecursiveCharacterTextSplitter with overlap (e.g., 100) to maintain context.
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
    splits = text_splitter.split_documents(documents)

    # --- BUG 2: Incorrect Model Temperature for RAG ---
    # FIX: Set temperature=0 for factual RAG tasks to minimize hallucinations.
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(splits, embeddings)
    
    # --- BUG 3: Deprecated RetrievalQA & Missing Retriever Conversion ---
    # FIX: Use LCEL (RunnablePassthrough) instead of deprecated RetrievalQA.
    # FIX: Ensure .as_retriever() is called on the vectorstore.
    retriever = vectorstore.as_retriever()
    
    prompt = ChatPromptTemplate.from_template("""
    Answer the question based only on the following context:
    {context}

    Question: {question}
    """)
    
    # Building the LCEL chain:
    # 1. Prepare context and question
    # 2. Pass to prompt
    # 3. Pass to LLM
    # 4. Parse output to string
    rag_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain

if __name__ == "__main__":
    print("Debug completed: 3 Bugs identified and fixed in the code logic.")
    print("1. Splitter: Switched to Recursive with overlap.")
    print("2. LLM: Lowered temperature to 0 for factual accuracy.")
    print("3. Chain: Migrated to LCEL (Modern LangChain Expression Language) for robustness.")
