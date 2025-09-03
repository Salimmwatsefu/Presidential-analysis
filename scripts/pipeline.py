from sentiment import process_president as sentiment_process
from wordfreq import process_president as wordfreq_process
from topic_model import process_president as topic_process
from ner import process_president as ner_process
from config import PRESIDENTS

if __name__ == "__main__":
    for president in PRESIDENTS:
        print(f"\n===== Processing {president} =====\n")
        sentiment_process(president)
        wordfreq_process(president)
        topic_process(president)
        ner_process(president)
    print("\n✅ Full pipeline finished for all Presidents!")
