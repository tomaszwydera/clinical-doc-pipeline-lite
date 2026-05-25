# Clinical Document Pipeline (Lite)

Simple clinical document processing pipeline built with Python and FastAPI.

# Features

- Parses lab results (Hb, WBC)
- Detects anomalies (anemia, infection)
- Applies clinical rule engine
- Routes cases for review

#  Use Case

Healthcare organizations process large volumes of unstructured documents (lab reports, discharge summaries).

This project demonstrates:
- document parsing
- data extraction
- decision logic (rule-based alerts)
- workflow routing

## Architecture

Document → Parser → Clinical Rules → Alerts → Case

## Tech Stack

- Python
- FastAPI
- Regex parsing
- Lightweight in-memory storage

##  Run locally 

pip install fastapi uvicorn
uvicorn app.main:app --reload

Then open:
http://127.0.0.1:8000/docs

##  Example Output

```json
{
  "data": {
    "Hb": 9.5,
    "WBC": 14.2
  },
  "alerts": [
    "Possible anemia",
    "Possible infection"
  ],
  "status": "REVIEW"
}
