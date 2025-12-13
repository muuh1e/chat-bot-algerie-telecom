# pipelines/offers/offers.py
from deepseek_client import call_deepseek
import json
from pipelines.guide.guide_code.retrieve_query import retrieve

SYSTEM_PROMPT = """
You are an expert in Company Guide. 
Analyze the input JSON and provide a structured summary of the requested guide.
"""

def run_guide_pipeline(query):
    # 1. Convert the input dict to a string to pass to the LLM
    
    context = retrieve(query=query, top_k=1)
    
    # 3. Call DeepSeek
    print("--- Pipeline: Running  ---")
    response_text = call_deepseek(SYSTEM_PROMPT, context)
    
    return response_text# pipelines/offers/offers.py
from deepseek_client import call_deepseek
import json
from pipelines.guide.guide_code.retrieve_query import retrieve

SYSTEM_PROMPT = """
You are an expert in Company Guide. 
Analyze the input JSON and provide a structured summary of the requested guide.
"""

def run_guide_pipeline(query):
    # 1. Retrieve documents
    context = retrieve(query=query, top_k=1)
    
    # 2. Extract and format the retrieved document
    retrieved_docs = context.get("retrieved_documents", [])
    if not retrieved_docs:
        return "No relevant guide found for your question."
    
    document = retrieved_docs[0]
    
    # 3. Convert document to JSON string for LLM
    document_str = json.dumps(document, ensure_ascii=False, indent=2)
    
    # 4. Create context with retrieval info
    retrieval_info = context.get("retrieval_info", {})
    context_str = f"""Query: {query}


Retrieved Document:
{document_str}"""
    
    # 5. Call DeepSeek
    print("--- Pipeline: Running Guide ---")
    print(f"Context length: {len(context_str)} characters")
    response_text = call_deepseek(SYSTEM_PROMPT, context_str)
    
    return response_text