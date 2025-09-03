import os
from transformers import pipeline
import spacy

# -------------------- PATHS --------------------
BASE_DIR = "/home/sjet/iwazolab/Presidential-analysis"
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

PRESIDENTS = ["Moi", "Ruto", "Uhuru"]

# -------------------- MODELS --------------------
# Sentiment analysis transformer
SENTIMENT_MODEL = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment",
    tokenizer="cardiffnlp/twitter-roberta-base-sentiment"
)

# spaCy NLP for NER
NLP = spacy.load("en_core_web_sm")

# -------------------- PDF EXTRACTION --------------------
import fitz  # PyMuPDF
import pytesseract
from pdf2image import convert_from_path

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF, OCR fallback for scanned pages."""
    text = ""
    doc = fitz.open(pdf_path)
    for page_num, page in enumerate(doc, start=1):
        page_text = page.get_text()
        if page_text.strip():
            text += page_text + "\n"
        else:
            # OCR fallback
            images = convert_from_path(pdf_path, first_page=page_num, last_page=page_num)
            for img in images:
                text += pytesseract.image_to_string(img) + "\n"
    return text.strip()
