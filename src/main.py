
from fastapi import FastAPI, UploadFile, File
from src.extractor import extract_information
from src.validator import validate_prompt


app = FastAPI(title="Multi-Modal Prompt Refinement System")

@app.post("/refine")
async def refine_prompt(text: str = None, file: UploadFile = File(None)):
    extracted = extract_information(text, file)
    validated = validate_prompt(extracted)
    return validated
