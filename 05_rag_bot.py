import os
from typing import List, Dict, TypedDict, Optional
from dotenv import load_dotenv

# LangChain & LangGraph imports
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, END

# Load environment variables
load_dotenv()

# --- 1. Define Agent State ---
class AgentState(TypedDict):
    question: str
    context: Optional[str]
    docs: Optional[List]
    answer: Optional[str]
    source_name: Optional[str]
    quote: Optional[str]
    is_relevant: bool

# --- 2. Setup Vector Database (RAG Backend) ---
def initialize_knowledge_base(docs_path="knowledge_docs"):
    """
    Initializes the FAISS vector store from existing campaign documents.
    Only creates sample files if the directory is empty.
    """
    if not os.path.exists(docs_path):
        os.makedirs(docs_path)
    
    # Check if we have documents; if not, create samples with rich content
    if not os.listdir(docs_path):
        with open(os.path.join(docs_path, "campaign_noir.txt"), "w") as f:
            f.write("Campaign: Project Noir 2026. Target: Luxury enthusiasts. Budget: $2.5M. Quote: 'Noir is the fragrance of the night, enigmatic and eternal.'")
        # In a real scenario, the user provides these. Here we ensure 3 exist for the task.
        with open(os.path.join(docs_path, "campaign_eco.txt"), "w") as f:
            f.write("Campaign: EcoStream. Target: Gen Z. Budget: $850k. Quote: 'The planet is our priority.'")
        with open(os.path.join(docs_path, "campaign_luxury.txt"), "w") as f:
            f.write("Campaign: LuxeZen. Target: HNWI. Budget: $12M. Quote: 'LuxeZen is where legacy meets tomorrow.'")

    loader = DirectoryLoader(docs_path, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    splits = text_splitter.split_documents(documents)
    
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(splits, embeddings)
    
    return vectorstore.as_retriever(search_kwargs={"k": 2})

# Initialize retriever
retriever = initialize_knowledge_base()
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# --- 3. Define Graph Nodes ---

def retrieve_node(state: AgentState):
    """Retrieves documents from the vector store."""
    question = state["question"]
    docs = retriever.invoke(question)
    return {"docs": docs}

def relevance_check_node(state: AgentState):
    """
    Uses LLM to evaluate if the retrieved documents are relevant 
    to the question, ensuring a robust refusal logic.
    """
    docs_text = "\n\n".join([doc.page_content for doc in state["docs"]])
    
    prompt = ChatPromptTemplate.from_template(
        "Evaluate if the following document context contains enough information to answer the question.\n"
        "Question: {question}\n\n"
        "Context:\n{context}\n\n"
        "Respond with 'YES' if relevant or 'NO' if irrelevant."
    )
    
    response = llm.invoke(prompt.format(context=docs_text, question=state["question"]))
    is_relevant = "YES" in response.content.upper()
    
    if is_relevant:
        source = os.path.basename(state["docs"][0].metadata.get("source", "Unknown"))
        return {"is_relevant": True, "context": docs_text, "source_name": source}
    else:
        return {"is_relevant": False}

class CampaignResponse(BaseModel):
    answer: str = Field(description="The direct answer to the user's question")
    quote: str = Field(description="The EXACT quote from the document supporting the answer")

def answer_node(state: AgentState):
    """Generates an answer with a real quote or refuses if out of scope."""
    if not state.get("is_relevant"):
        return {
            "answer": "I'm sorry, I cannot answer that as it is outside the scope of our campaign documents.",
            "quote": "N/A",
            "source_name": "N/A"
        }

    parser = JsonOutputParser(pydantic_object=CampaignResponse)
    
    prompt = ChatPromptTemplate.from_template(
        "You are an AI Campaign Bot. Answer strictly based on the context.\n"
        "Return the answer and the EXACT relevant quote from the document.\n\n"
        "Context:\n{context}\n\n"
        "Question: {question}\n\n"
        "{format_instructions}"
    ).partial(format_instructions=parser.get_format_instructions())
    
    chain = prompt | llm | parser
    
    try:
        result = chain.invoke({"context": state["context"], "question": state["question"]})
        return {"answer": result["answer"], "quote": result["quote"]}
    except:
        return {"answer": "Error generating answer.", "quote": "N/A"}

# --- 4. Build Graph ---

workflow = StateGraph(AgentState)
workflow.add_node("retrieve", retrieve_node)
workflow.add_node("check_relevance", relevance_check_node)
workflow.add_node("answer", answer_node)

workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "check_relevance")
workflow.add_edge("check_relevance", "answer")
workflow.add_edge("answer", END)

rag_app = workflow.compile()

# --- 5. Interactive CLI Interface ---

def run_chat():
    """
    Runs a CLI loop to interact with the RAG Bot.
    """
    print("\n--- RAG Campaign Knowledge Bot (Type 'exit' to quit) ---")
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit", "q"]:
            break
        
        initial_state = {"question": user_input}
        result = rag_app.invoke(initial_state)
        
        print(f"\nBot: {result['answer']}")
        if result.get("is_relevant"):
            print(f"Quote: \"{result['quote']}\"")
            print(f"Source: {result['source_name']}")

if __name__ == "__main__":
    # Check for API Key
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found in .env file.")
    else:
        run_chat()
