import os
import pandas as pd
from gensim import corpora, models
from config import DATA_DIR, OUTPUT_DIR, PRESIDENTS, extract_text_from_pdf, clean_text

def process_president(president, num_topics=5):
    pres_dir = os.path.join(DATA_DIR, president)
    output_path = os.path.join(OUTPUT_DIR, president)
    os.makedirs(output_path, exist_ok=True)

    combined_texts = []
    for filename in os.listdir(pres_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pres_dir, filename)
            text = extract_text_from_pdf(pdf_path)
            text = clean_text(text)
            tokens = text.split()
            combined_texts.append(tokens)

    dictionary = corpora.Dictionary(combined_texts)
    corpus = [dictionary.doc2bow(text) for text in combined_texts]
    lda = models.LdaModel(corpus, num_topics=num_topics, id2word=dictionary, passes=10)

    topics = lda.print_topics(num_words=8)
    df = pd.DataFrame(topics, columns=["topic_id", "words"])
    df.to_csv(os.path.join(output_path, f"{president}_topics_combined.csv"), index=False)

    print(f"✅ LDA topics saved for {president}")

if __name__ == "__main__":
    for president in PRESIDENTS:
        process_president(president)
