# pipelines/offers/offers.py
from deepseek_client import call_deepseek
import json
from pipelines.guide.guide_code.retrieve_query import retrieve

SYSTEM_PROMPT = """
You are an expert in Company Guide. 
Analyze the input JSON and provide a structured summary of the requested guide.
"""

def run_guide_pipeline(input_json: dict):
    # 1. Convert the input dict to a string to pass to the LLM
    user_content_str = json.dumps(input_json, indent=2, ensure_ascii=False)
    query = "" # extract the query 
    
    context = retrieve(query=query, top_k=1)

    # 3. Call DeepSeek
    print("--- Pipeline: Running Offers ---")
    response_text = call_deepseek(SYSTEM_PROMPT, user_content_str)
    
    return response_text