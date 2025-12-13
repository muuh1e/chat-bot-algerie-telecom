# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# NOTE: Removed Dict, Any since we are using a simple BaseModel
from enums import CategoryEnum, CATEGORY_MAP
from fastapi.middleware.cors import CORSMiddleware

# Import your pipelines
from pipelines.guide.guide import run_guide_pipeline
from pipelines.offers.offers import run_offers_pipeline
from pipelines.conventions.conventions import run_conventions_pipeline
from pipelines.depot.depot import run_depot_pipeline 

import sys
import os
# ... (GLOBAL PATH FIX START and boilerplate code remains the same)

print("starting app...")
app = FastAPI()

# Allow frontend access (CORS)
# ... (CORS remains the same)

# --- NEW, SIMPLIFIED PYDANTIC MODEL (The input structure you want) ---
class InputData(BaseModel):
    category: str 
    question: str 

@app.get("/")
def health_check():
    return {"status": "running"}

@app.post("/process-question")
# --- UPDATED SIGNATURE: Use the new simple InputData model ---
async def process_question(data: InputData):
    
    # 1. Identify the Category (case-insensitive check)
    category_key = data.category.upper()
    
    # Looks up the category map (e.g., "GUIDE" -> CategoryEnum.GUIDE)
    category_enum = CATEGORY_MAP.get(category_key, CategoryEnum.UNKNOWN)
    
    if category_enum == CategoryEnum.UNKNOWN:
        raise HTTPException(status_code=400, detail=f"Invalid category provided: {category_key}. Must be one of: {list(CATEGORY_MAP.keys())}")

    # 2. Extract the Question (Pydantic already verified it's a string)
    question_string = data.question
    
    # 3. The Switch (Routing)
    response_text = ""
    
    # Pass the plain question string directly to the pipeline function
    if category_enum == CategoryEnum.OFFERS:
        response_text = run_offers_pipeline(question_string) 
    
    elif category_enum == CategoryEnum.CONVENTIONS:
        response_text = run_conventions_pipeline(question_string)
        
    elif category_enum == CategoryEnum.GUIDE:
        response_text = run_guide_pipeline(question_string)
        
    elif category_enum == CategoryEnum.DEPOT:
        response_text = run_depot_pipeline(question_string)

    # 4. Return to Frontend
    return {
        "status": "success",
        "category": category_enum.value,
        "answer": response_text
    }