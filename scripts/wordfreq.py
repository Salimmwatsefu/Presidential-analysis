import os
import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from config import DATA_DIR, OUTPUT_DIR, PRESIDENTS, extract_text_from_pdf, clean_text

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

    tokens = combined_text.split()
    counts = Counter(tokens)
    df = pd.DataFrame(counts.items(), columns=["word", "count"]).sort_values(by="count", ascending=False)
    df.to_csv(os.path.join(output_path, f"{president}_wordfreq_combined.csv"), index=False)

    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(" ".join(tokens))
    plt.figure(figsize=(12,6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")
    plt.savefig(os.path.join(output_path, f"wordcloud_{president}.png"))
    plt.close()

    print(f"✅ Word frequency & wordcloud saved for {president}")

if __name__ == "__main__":
    for president in PRESIDENTS:
        process_president(president)
