# Analysis Report for Moi Datasets

## Overview

This report analyzes four CSV datasets derived from natural language processing (NLP) tasks applied to content related to Daniel arap Moi, former President of Kenya. The datasets include topic modeling results, sentiment analysis, named entity recognition, and word frequency counts, extracted from speeches from Moi's era. The datasets are:

- **Moi_topics_combined.csv**: Topic modeling output with word distributions for five topics.
- **Moi_sentiment_combined.csv**: Sentiment analysis for mentions of "Moi."
- **Moi_entities_combined.csv**: Named entities extracted from the text.
- **Moi_wordfreq_combined.csv**: Word frequency counts.

This report summarizes key findings, providing insights into the political, social, and economic themes in the texts, as well as the sentiment and key entities associated with Moi. The analysis highlights patterns and trends, with a focus on their implications for understanding Moi's presidency and Kenyan political discourse.

## Findings

### 1. Topic Modeling (Moi_topics_combined.csv)

**Description**: This dataset contains five topics generated through topic modeling , with each topic represented by a weighted list of top words.

**Key Findings**:
- **Common Themes**: The topics revolve around Kenyan politics, governance, and socio-economic issues:
  - **Topic 0**: Focuses on "economy," "government," "kenya," and "hon" (shorthand for "honourable"), suggesting discussions on economic policy and parliamentary proceedings.
  - **Topic 1**: Emphasizes "members," "honourable," "government," "speaker," and "public," indicating formal parliamentary discourse.
  - **Topic 2**: Contains Swahili terms like "za," "kwamba" (that), "serikali" (government), "bunge" (parliament), and "nchi" (country), reflecting bilingual content and national governance.
  - **Topic 3**: Includes "pia" (also), "yetu" (our), "nchi," and "bunge," pointing to national unity and parliamentary activities.
  - **Topic 4**: Highlights "national," "parliament," "president," and "honourable," focusing on high-level political leadership and national governance.
- **Bilingual Nature**: The presence of Swahili words (e.g., "serikali," "bunge") alongside English terms suggests the texts include bilingual speeches or discussions, typical of Kenyan parliamentary settings.

- **Implications**: The topics reflect Moi’s presidency as centered on governance, economic challenges, and parliamentary activities, with a mix of formal English and Swahili reflecting Kenya’s linguistic diversity.


### 2. Sentiment Analysis (Moi_sentiment_combined.csv)

**Description**: This dataset summarizes the sentiment of the speeches categorized as positive, neutral, or negative.

**Key Findings**:
- **Sentiment Distribution** (379 total chunks):
  - **Positive**: 38 (10% of total).
  - **Neutral**: 329 (87% of total).
  - **Negative**: 12 (3% of total).
- **Dominant Sentiment**: The overwhelmingly neutral sentiment (87%) suggests that mentions of Moi were primarily factual or formal, likely due to the official nature of the texts (parliamentary speeches).
- **Positive vs. Negative**: Positive sentiments (10%) significantly outweigh negative ones (3%), indicating a generally favorable or respectful tone toward Moi, possibly reflecting his authoritative position or the formal context of the texts.
- **Implications**: The low negativity aligns with Moi’s long tenure as a dominant political figure, where critical discourse may have been limited in official settings. The positive sentiment may reflect praise for leadership or policy achievements.



### 3. Named Entity Recognition (Moi_entities_combined.csv)

**Description**: This dataset lists entities extracted from the text, labeled as PERSON, ORG, GPE (geopolitical entity), DATE, CARDINAL, NORP (nationality or group), etc.

**Key Findings**:
- **Prominent Entities**:
  - **Persons**: "mheshimiwa" (honourable), "arap moi," "hon daniel," "george kapten."
  - **Organizations**: "republic kenya," "hon,"  "nasa," "bank international monetary fund."
  - **Geopolitical Entities**: "kenya," "nairobi," "wakenya" (Kenyans), "paris," "tanzania."
  - **Dates**: "tuesday," "august," "tuesday 26th march," "last year."
  - **Other**: Ordinals (e.g., "first," "second"), cardinals (e.g., "one," "three"), and quantities (e.g., "maendeleo").

- **Contextual Insights**: Entities reflect a focus on Kenyan politics ("republic kenya," "bunge"), Moi’s leadership ("arap moi," "president"), and external influences ("el nino," "bank international monetary fund"). References to "tuesday" and specific dates suggest parliamentary sessions or official events.
- **Implications**: The entities highlight Moi’s engagement with national governance, international relations, and challenges like El Niño-related disasters, which likely impacted Kenya’s economy and infrastructure during his tenure.


### 4. Word Frequency Analysis (Moi_wordfreq_combined.csv)

**Description**: This dataset lists words and their frequency counts, providing insight into the most common terms in the texts.

**Key Findings**:
- **Top Words**:
  - "members": 147 (referring to parliamentarians).
  - "honourable": 123 (parliamentary honorific).
  - "bunge" (parliament): 122.
  - "serikali" (government): 109.
  - "kenya": 104.
- **Thematic Focus**: High-frequency words like "government," "parliament," "kenya," "economy," "development," and "maendeleo" (development) underscore discussions on governance, policy, and national progress.
- **Bilingual Content**: Swahili terms ("za," "kwamba," "serikali," "bunge," "nchi") are prevalent, reflecting the bilingual nature of the texts, likely from parliamentary or official speeches.
- **Political Context**: Words like "speaker," "bill," "sheria" (law), and "wabunge" (MPs) indicate a focus on legislative processes. Terms like "amani" (peace), "unity," and "maendeleo" suggest Moi’s emphasis on stability and development.
- **Implications**: The word frequencies confirm a formal, policy-heavy discourse, with Moi addressing parliament on national issues like economic growth, legislative reforms, and social challenges (e.g., "umaskini" for poverty, "ukimwi" for AIDS).



## Synthesis and Implications

- **Political Discourse**: The datasets collectively paint a picture of Moi’s presidency as focused on governance, economic development, and national unity. The frequent use of terms like "government," "parliament," and "kenya," alongside Swahili equivalents, reflects a formal, bilingual approach to addressing national issues.
- **Sentiment Context**: The predominantly neutral sentiment (87%) with low negativity (3%) suggests that Moi was discussed respectfully in official contexts, possibly due to his authoritative role or the formal nature of parliamentary records.
- **Challenges Highlighted**: Entities and topics point to challenges like economic struggles ("kiuchumi," "umaskini"), natural disasters ("el nino"), and health issues ("ukimwi"), indicating Moi’s speeches addressed pressing national concerns.
- **Bilingual Nature**: The mix of English and Swahili reflects Kenya’s linguistic diversity, with Moi likely appealing to both English-speaking elites and Swahili-speaking broader audiences.
- **Historical Context**: References to dates (e.g., "tuesday 26th march") and entities like "el nino" suggest the texts cover Moi’s later presidency (1990s-2002), a period marked by economic reforms, multi-party politics, and environmental challenges.


## Conclusion

The Moi datasets provide valuable insights into the political and social discourse of Daniel arap Moi’s presidency, emphasizing governance, economic challenges, and national unity. The bilingual nature of the texts, formal tone, and focus on parliamentary activities reflect Moi’s role as a central figure in Kenyan politics. 

---

