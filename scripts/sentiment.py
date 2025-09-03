import os
import pandas as pd
from config import DATA_DIR, OUTPUT_DIR, PRESIDENTS, SENTIMENT_MODEL, extract_text_from_pdf

def analyze_sentiment(text, chunk_size=512):
    """Split text into chunks for transformer sentiment model."""
    chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
    results = SENTIMENT_MODEL(chunks)
    return results

def process_president(president):
    pres_dir = os.path.join(DATA_DIR, president)
    output_path = os.path.join(OUTPUT_DIR, president)
    os.makedirs(output_path, exist_ok=True)

    all_results = []

    for filename in os.listdir(pres_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pres_dir, filename)
            print(f"Processing {president} - {filename} ...")
            text = extract_text_from_pdf(pdf_path)
            sentiments = analyze_sentiment(text)

            summary = {
                "speech": filename,
                "positive": sum(1 for s in sentiments if s['label'] in ['LABEL_2', 'POSITIVE']),
                "neutral": sum(1 for s in sentiments if s['label'] in ['LABEL_1', 'NEUTRAL']),
                "negative": sum(1 for s in sentiments if s['label'] in ['LABEL_0', 'NEGATIVE']),
                "total_chunks": len(sentiments)
            }
            all_results.append(summary)

    df = pd.DataFrame(all_results)
    df.to_csv(os.path.join(output_path, f"{president}_sentiment.csv"), index=False)
    print(f"✅ Saved results for {president} → {output_path}")

if __name__ == "__main__":
    for president in PRESIDENTS:
        process_president(president)
