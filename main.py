# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from enums import CategoryEnum, CATEGORY_MAP
from fastapi.middleware.cors import CORSMiddleware

# Import your pipelines
from pipelines.guide.guide import run_guide_pipeline
from pipelines.offers.offers import run_offers_pipeline
from pipelines.conventions.conventions import run_conventions_pipeline
from pipelines.depot.depot import run_depot_pipeline 



import sys
import os

# --- GLOBAL PATH FIX START ---
# This block adds the 'offers_code', 'guide_code', etc. folders to Python's search path
base_dir = os.path.dirname(os.path.abspath(__file__))
pipelines_dir = os.path.join(base_dir, 'pipelines')

# Iterate through all pipeline directories (e.g., 'offers', 'guide')
for folder_name in os.listdir(pipelines_dir):
    code_folder = os.path.join(pipelines_dir, folder_name, f'{folder_name}_code')
    
    # Check if the code folder exists and add it to the path
    if os.path.isdir(code_folder) and code_folder not in sys.path:
        sys.path.append(code_folder)

print("starting app...")
app = FastAPI()

# Allow frontend access (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionPayload(BaseModel):
    categorie_id: Dict[str, str]

class InputData(BaseModel):
    equipe: str
    question: QuestionPayload

@app.get("/")
def health_check():
    return {"status": "running"}

@app.post("/process-question")
async def process_question(data: InputData):
    # 1. Identify the Category
    first_cat_id = next(iter(data.question.categorie_id), None)
    
    if not first_cat_id:
        raise HTTPException(status_code=400, detail="No category ID provided")

    category_enum = CATEGORY_MAP.get(first_cat_id, CategoryEnum.UNKNOWN)
    
    # 2. The Switch (Routing)
    response_text = ""
    input_as_dict = data.dict()

    if category_enum == CategoryEnum.OFFERS:
        response_text = run_offers_pipeline(input_as_dict)
    
    elif category_enum == CategoryEnum.CONVENTIONS:
        response_text = run_conventions_pipeline(input_as_dict)
    elif category_enum == CategoryEnum.GUIDE:
        response_text = run_guide_pipeline(input_as_dict)
    elif category_enum == CategoryEnum.DEPOT:
        response_text = run_depot_pipeline(input_as_dict)
    else:
        response_text = f"Category '{first_cat_id}' not found in map."

    # 3. Return to Frontend
    return {
        "status": "success",
        "category": category_enum,
        "answer": response_text
    }