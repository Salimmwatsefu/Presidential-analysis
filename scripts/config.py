import os
import re
from cleantext import clean
import fitz  # PyMuPDF
import pytesseract
from pdf2image import convert_from_path
from transformers import pipeline
import spacy
from wordcloud import STOPWORDS as EN_STOPWORDS

# -------------------- PATHS --------------------
BASE_DIR = "/home/sjet/iwazolab/Presidential-analysis"
DATA_DIR = os.path.join(BASE_DIR, "data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
PRESIDENTS = ["Moi", "Ruto", "Uhuru"]

# -------------------- MODELS --------------------
SENTIMENT_MODEL = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment",
    tokenizer="cardiffnlp/twitter-roberta-base-sentiment"
)
NLP = spacy.load("en_core_web_sm")

# -------------------- SWAHILI STOPWORDS --------------------
SWAHILI_STOPWORDS = set([
    "na","ya","kwa","wa","kama","ni","la","mimi","wewe","yeye","sisi",
    "ninyi","wao","hii","hiyo","hawa","katika","cha","vya","yao","kila",
    "pamoja","hapo","bila","nao","ambayo","ambaye","sasa","baada","kila"
])

# -------------------- PDF EXTRACTION --------------------
def extract_text_from_pdf(pdf_path):
    text = ""
    doc = fitz.open(pdf_path)
    for page_num, page in enumerate(doc, start=1):
        page_text = page.get_text()
        if page_text.strip():
            text += page_text + "\n"
        else:
            try:
                images = convert_from_path(pdf_path, first_page=page_num, last_page=page_num)
                for img in images:
                    text += pytesseract.image_to_string(img) + "\n"
            except Exception as e:
                print(f"⚠️ OCR failed for page {page_num} of {pdf_path}: {e}")
    return text.strip()

# -------------------- CLEANING --------------------
def clean_text(text, remove_swahili_stopwords=True):
    text = text.lower()
    text = clean(text,
                 fix_unicode=True,
                 to_ascii=True,
                 lower=True,
                 no_line_breaks=True,
                 no_urls=True,
                 no_emails=True,
                 no_punct=True,
                 no_numbers=True)
    text = re.sub(r'\s+', ' ', text).strip()

    # Remove stopwords
    tokens = text.split()
    tokens = [t for t in tokens if t not in EN_STOPWORDS]
    if remove_swahili_stopwords:
        tokens = [t for t in tokens if t not in SWAHILI_STOPWORDS]

    return " ".join(tokens)
