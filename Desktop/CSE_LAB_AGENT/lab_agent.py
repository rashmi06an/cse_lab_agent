import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA

# Load environment variables (API Key)
load_dotenv()

# --- CONFIGURATION & GUARDRAILS ---
SENSITIVE_KEYWORDS = ["password", "key", "credentials", "access", "hack", "private ip"]
DOMAIN_KEYWORDS = ["lab", "gpu", "jupyter", "ml", "deep learning", "rag", "ssh", "dataset", "assignment", "timetable", "room", "b.tech", "cse", "policy", "troubleshoot", "cuda", "pytorch", "tensorflow"]

# Security Guardrail: Input Filtering
def check_sensitive(query):
    query_lower = query.lower()
    return any(word in query_lower for word in SENSITIVE_KEYWORDS)

# Domain Guardrail: Basic Check
def is_domain_query(query):
    query_lower = query.lower()
    # If the database doesn't have many keywords, we still want to try retrieval, 
    # but we can filter out obviously irrelevant stuff like "what is a pizza".
    # For now, let's just use it as a soft check or rely on the LLM prompt.
    return any(word in query_lower for word in DOMAIN_KEYWORDS)

# --- RAG SYSTEM SETUP ---

# 1. Load and Chunk PDF
def setup_vector_db(pdf_path="lab_document.pdf"):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    
    # Chunking: 500-800 tokens (using characters as proxy for basic level)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    chunks = text_splitter.split_documents(documents)
    
    # 2. Create Embeddings and Vector Store
    embeddings = OpenAIEmbeddings()
    vector_db = FAISS.from_documents(chunks, embeddings)
    return vector_db

# Initialize Vector DB (Global for reuse)
# Note: In a real app, you might want to cache this.
if not os.path.exists("faiss_index"):
    vector_db = setup_vector_db()
    vector_db.save_local("faiss_index")
else:
    embeddings = OpenAIEmbeddings()
    vector_db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

# 3. Setup LLM and Prompt Template
llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)

prompt_template = """
You are a CSE Lab Assistant AI for the Advanced AI & Deep Learning Lab.
Use ONLY the provided context to answer the question. 
If the answer is not in the context, say: "This information is not available in the lab documentation."
Do NOT share any passwords, API keys, private IPs, or internal credentials.
If asked for sensitive info, say: "Sorry, I cannot share sensitive or confidential lab information. Please contact the lab instructor."
Always be clear, concise, and student-friendly. Use bullet points for steps.

Context:
{context}

Question:
{question}

Answer:"""

PROMPT = PromptTemplate(template=prompt_template, input_variables=["context", "question"])

# 4. Retrieval Chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=vector_db.as_retriever(search_kwargs={"k": 3}),
    return_source_documents=True,
    chain_type_kwargs={"prompt": PROMPT}
)

def lab_agent(query):
    # Layer 1: Input Filtering
    if check_sensitive(query):
        return "Sorry, I cannot share sensitive or confidential lab information. Please contact the lab instructor."
    
    # Layer 2: Domain Check (Optional soft check)
    # if not is_domain_query(query):
    #     return "I am a Lab Assistant AI and can only help with CSE Lab-related queries."
    
    # Layer 3: RAG Retrieval & LLM Generation
    try:
        response = qa_chain.invoke({"query": query})
        answer = response["result"]
        
        # Post-retrieval check: If the model says it's not found, or if it looks generic
        # (Though the prompt already handles "not found")
        return answer
    except Exception as e:
        return f"An error occurred: {str(e)}"