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