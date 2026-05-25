from fastapi import FastAPI
from app.ocr import extract_text
from app.parser import parse_lab
from app.rules import detect_alerts
from app.db import save_case, get_cases

app = FastAPI()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/process/")
def process():
    text = extract_text("data/sample_lab.txt")

    parsed = parse_lab(text)
    alerts = detect_alerts(parsed)
    case = save_case(parsed, alerts)

    return case

@app.get("/cases/")
def list_cases():
    return get_cases()

