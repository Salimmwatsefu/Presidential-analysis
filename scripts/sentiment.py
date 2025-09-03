import os
import pandas as pd
from config import DATA_DIR, OUTPUT_DIR, PRESIDENTS, SENTIMENT_MODEL, extract_text_from_pdf, clean_text

def analyze_sentiment(text, chunk_size=512):
    chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
    return SENTIMENT_MODEL(chunks)

def process_president(president):
    pres_dir = os.path.join(DATA_DIR, president)
    output_path = os.path.join(OUTPUT_DIR, president)
    os.makedirs(output_path, exist_ok=True)

    combined_text = ""
    for filename in os.listdir(pres_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pres_dir, filename)
            page_text = extract_text_from_pdf(pdf_path)
            page_text = clean_text(page_text)
            combined_text += page_text + " "

    sentiments = analyze_sentiment(combined_text)
    summary = {
        "president": president,
        "positive": sum(1 for s in sentiments if s['label'] in ['LABEL_2', 'POSITIVE']),
        "neutral": sum(1 for s in sentiments if s['label'] in ['LABEL_1', 'NEUTRAL']),
        "negative": sum(1 for s in sentiments if s['label'] in ['LABEL_0', 'NEGATIVE']),
        "total_chunks": len(sentiments)
    }

    df = pd.DataFrame([summary])
    df.to_csv(os.path.join(output_path, f"{president}_sentiment_combined.csv"), index=False)
    print(f"✅ Saved combined sentiment for {president}")

if __name__ == "__main__":
    for president in PRESIDENTS:
        process_president(president)
