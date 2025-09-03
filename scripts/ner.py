import os
import pandas as pd
from config import DATA_DIR, OUTPUT_DIR, PRESIDENTS, NLP, extract_text_from_pdf, clean_text

def process_president(president):
    pres_dir = os.path.join(DATA_DIR, president)
    output_path = os.path.join(OUTPUT_DIR, president)
    os.makedirs(output_path, exist_ok=True)

    combined_entities = []

    for filename in os.listdir(pres_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pres_dir, filename)
            text = extract_text_from_pdf(pdf_path)
            text = clean_text(text)
            doc = NLP(text)
            combined_entities.extend([(ent.text, ent.label_) for ent in doc.ents])

    df = pd.DataFrame(combined_entities, columns=["entity", "label"])
    df.to_csv(os.path.join(output_path, f"{president}_entities_combined.csv"), index=False)

    print(f"✅ NER saved for {president}")

if __name__ == "__main__":
    for president in PRESIDENTS:
        process_president(president)
