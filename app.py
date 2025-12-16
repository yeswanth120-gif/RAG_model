from flask import Flask, render_template, request, jsonify
import os
import warnings
from dotenv import load_dotenv
from pinecone import Pinecone
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# Suppress warnings
warnings.filterwarnings("ignore")

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "rag-application"
EMBED_MODEL = "intfloat/multilingual-e5-large"

# OpenRouter LLM API setup
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
os.environ["OPENAI_API_KEY"] = OPENROUTER_API_KEY
os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"

# Validate API keys
if not PINECONE_API_KEY:
    print("❌ PINECONE_API_KEY not found in .env file")
    exit(1)

if not OPENROUTER_API_KEY:
    print("❌ OPENROUTER_API_KEY not found in .env file")
    print("Please add your OpenRouter API key to the .env file:")
    print("OPENROUTER_API_KEY=your_key_here")
    exit(1)

print("✅ API Keys loaded:")
print(f"   - Pinecone: {PINECONE_API_KEY[:10]}...")
print(f"   - OpenRouter: {OPENROUTER_API_KEY[:10]}...")

# Initialize RAG components
print("🚀 Initializing RAG SYSTEM and QUERY Retrieval...")

try:
    # Initialize embedding model
    embedding = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    print("✅ Embedding model loaded")

    # Initialize Pinecone
    pc = Pinecone(api_key=PINECONE_API_KEY)
    vectorstore = PineconeVectorStore.from_existing_index(
        index_name=INDEX_NAME,
        embedding=embedding
    )
    print("✅ Pinecone vectorstore connected")

    # Enhanced retriever
    retriever = vectorstore.as_retriever(
        search_type="similarity", 
        search_kwargs={
            "k": 6,
            "fetch_k": 20
        }
    )

    # Custom prompt for concise answers
    custom_prompt = PromptTemplate(
        template="""You are an expert insurance policy assistant. Use the following context to answer the question accurately and concisely.

INSTRUCTIONS:
1. Provide specific details including exact numbers, percentages, time periods, and conditions
2. Quote directly from the policy document when possible
3. Be precise and factual - avoid generalizations
4. If information is not in the context, state "Information not available in policy document"
5. Keep answers concise but complete

Context from Policy Document:
{context}

Question: {question}

Answer (be specific and concise):""",
        input_variables=["context", "question"]
    )

    # Initialize LLM with enhanced configuration
    llm = ChatOpenAI(
        model_name="openai/gpt-4o-mini",
        temperature=0,
        max_tokens=300,
        request_timeout=30,
        max_retries=2,
        openai_api_key=OPENROUTER_API_KEY,
        openai_api_base="https://openrouter.ai/api/v1"
    )
    print("✅ LLM initialized")

    # Build RAG Chain
    rag_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={
            "prompt": custom_prompt,
            "verbose": False
        },
        return_source_documents=True
    )
    
    print("✅ RAG system initialized successfully!")
    
except Exception as e:
    print(f"❌ Error initializing RAG system: {str(e)}")
    rag_chain = None

@app.route('/')
def index():
    """Serve the main interface"""
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask_question():
    """Handle question requests"""
    if not rag_chain:
        return jsonify({
            'success': False,
            'error': 'RAG system not initialized properly'
        }), 500
    
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({
                'success': False,
                'error': 'Question cannot be empty'
            }), 400
        
        # Get answer from RAG system
        result = rag_chain({"query": question})
        answer = result['result'].strip()
        
        # Clean up the answer
        clean_answer = answer.strip('"').strip("'").strip()
        
        # Log the question and answer (optional)
        print(f"Q: {question}")
        print(f"A: {clean_answer}")
        
        return jsonify({
            'success': True,
            'answer': clean_answer,
            'question': question
        })
        
    except Exception as e:
        print(f"Error processing question: {str(e)}")
        return jsonify({
            'success': False,
            'error': f'Error processing your question: {str(e)}'
        }), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'rag_system': 'initialized' if rag_chain else 'error'
    })

if __name__ == '__main__':
    print("🌐 Starting RAG Web Interface...")
    print("📝 Make sure you have:")
    print("   - Set OPENROUTER_API_KEY in .env")
    print("   - Set PINECONE_API_KEY in .env")
    print("   - Run rag_setup.py to create embeddings")
    print("\n🚀 Server starting...")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
