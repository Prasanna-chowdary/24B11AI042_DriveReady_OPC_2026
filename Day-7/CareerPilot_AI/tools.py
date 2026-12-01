import csv
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


def create_llm():
    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError("GROQ_API_KEY is missing. Add it to the local .env file.")
    return ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=2)


def save_complaint(data: dict):
    path = BASE_DIR / "data" / "complaints.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["organization", "issue", "date_or_period", "requested_help"]
    new_file = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        if new_file:
            writer.writeheader()
        writer.writerow({key: data.get(key, "") for key in fields})
