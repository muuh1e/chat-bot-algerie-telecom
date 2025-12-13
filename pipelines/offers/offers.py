# pipelines/offers/offers.py
from deepseek_client import call_deepseek
from .offers_code.Retriever import Retriever
import json
import logging

# Configure logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Create console handler if not already present
if not logger.handlers:
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

SYSTEM_PROMPT = """
You are an expert in Company Offers. 
Analyze the input JSON and provide a structured summary of the requested offers.
"""

def run_offers_pipeline(input_json: dict):
    logger.info("=" * 80)
    logger.info("Starting Offers Pipeline")
    logger.info("=" * 80)
    
    # 1. Convert the input dict to a string to pass to the LLM
    user_content_str = json.dumps(input_json, indent=2, ensure_ascii=False)
    logger.info(f"Input JSON received: {user_content_str[:200]}...")
    
    query = "gamer offer " # should be extracted from the json
    logger.info(f"Query for retriever: '{query}'")
    logger.info(f"Requesting K=3 documents from retriever")
    
    # Call retriever
    context = Retriever(query=query, K=3)
    
    # Log retriever results
    logger.info(f"Retriever returned context (length: {len(context)} characters)")
    
    if context and context != "No relevant documents found.":
        logger.info("-" * 80)
        logger.info("RETRIEVED CONTEXT FOR LLM:")
        logger.info("-" * 80)
        # Log first 1000 characters of context as preview
        logger.info(f"\n{context[:1000]}...")
        logger.info(f"\n[Total context length: {len(context)} characters]")
        logger.info("-" * 80)
    else:
        logger.warning("⚠️  Retriever returned no documents!")
    
    # 3. Call DeepSeek
    logger.info("Calling DeepSeek LLM with retrieved context...")
    response_text = call_deepseek(SYSTEM_PROMPT, context)
    logger.info(f"DeepSeek response length: {len(response_text)} characters")
    logger.info(f"Response preview: {response_text[:200]}...")
    
    logger.info("=" * 80)
    logger.info("Offers Pipeline Completed")
    logger.info("=" * 80)
    
    return response_text