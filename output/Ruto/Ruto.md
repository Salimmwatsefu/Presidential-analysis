# Analysis Report for Ruto Datasets

## Overview

This report analyzes four CSV datasets derived from natural language processing (NLP) tasks applied to content related to William Ruto, the current President of Kenya. The datasets include topic modeling results, sentiment analysis, named entity recognition, and word frequency counts, extracted from speeches and state addresses from Ruto's presidency. 

This report summarizes key findings, providing insights into the political, social, and economic themes in the texts, as well as the sentiment and key entities associated with Ruto. The analysis highlights patterns and trends, with a focus on their implications for understanding Ruto's presidency and Kenyan political discourse. 

## Findings

### 1. Topic Modeling (Ruto_topics_combined.csv)

**Description**: This dataset contains five topics generated through topic modeling with each topic represented by a weighted list of top words.

**Key Findings**:
- **Common Themes**: The topics center on Kenyan governance, national issues, and presidential addresses:
  - **Topic 0**: Features "<number>," "kenya," "nation," "william," "state," "president," "forces," and "address," indicating quantitative discussions in national and presidential contexts.
  - **Topic 1**: Includes  "kenya," "nation," "address," "cgh" (possibly a title or acronym like Commander-in-Chief of the Armed Forces), "defence," "national," and "state," focusing on defense and state affairs.
  - **Topic 2**: Dominated by higher weights on "<number>" (0.046), "kenya" (0.013), "nation" (0.010), "state" (0.007), "address" (0.007), "president" (0.006), "forces" (0.006), and "defence" (0.006), emphasizing numerical data in presidential speeches on national defense.


- **Implications**: The topics reflect Ruto’s focus on national transformation, defense, and economic metrics, aligning with his "bottom-up" agenda and state-of-the-nation addresses.



### 2. Sentiment Analysis (Ruto_sentiment_combined.csv)

**Description**: This dataset summarizes the sentiment of text chunks mentioning "Ruto," categorized as positive, neutral, or negative.

**Key Findings**:
- **Sentiment Distribution** (131 total chunks):
  - **Positive**: 28 (21% of total).
  - **Neutral**: 92 (70% of total).
  - **Negative**: 11 (8% of total).
- **Dominant Sentiment**: Neutral sentiment dominates (70%), indicating factual or formal references to Ruto, typical of official speeches or reports.
- **Positive vs. Negative**: Positive sentiments (21%) notably outnumber negative ones (8%), suggesting an overall favorable tone, possibly reflecting achievements in policy areas like economy or security.
- **Implications**: The higher positive sentiment compared to Moi's (10% positive) may indicate Ruto's more dynamic, reform-oriented image, with criticisms (negative) linked to challenges like protests or economic issues.



### 3. Named Entity Recognition (Ruto_entities_combined.csv)

**Description**: This dataset lists entities extracted from the text, labeled as PERSON, ORG, GPE (geopolitical entity), DATE, CARDINAL, NORP (nationality or group), etc.

**Key Findings**:
- **Prominent Entities**:
  - **Persons**: "william ruto" (frequent, often with "phd" and "commanderin chief"), "david maraga," "albert munyi," "samuel chacha," "raphael munavu," "ogutu homabay."
  - **Organizations**: "kenya state nation address," "nato," "bank africa development bank," "kenya medical," "nhif," "supreme transforming," "al shabaab," "african union," "taifa care," "social health insurance fund shif," "ketraco," "ministry transport ministry."
  - **Geopolitical Entities**: "kenya" (highly frequent), "nairobi," "kisii," "kabonyo," "organised beach," "eastern coast," "east africa community," "kingdom saudi arabia," "germany," "saudi arabia," "kuwait," "qatar," "russia," "poland," "jordan," "berlin."
  - **Dates**: "november 9th," "september," "next month," "next year," "yesterday," "last year," "next month december," "last month," "30th november," "last one month," "past month," "coming months," "past year," "two years," "july," "number>6b year ending june," "years," "six months," "previous years," "three," "february," "october," "august," "monthly," "annually," "january," "next week 29th november," "19th october," "daily," "number years," "two quarter years ago."
  - **Other**: Cardinals (e.g., "one," "two," "three," "four," "five," "six," "eleven," "millions"), quantities (e.g., "2kg," "90kg"), money (e.g., "billion ksh23 billion," "millions shillings debt").

- **Contextual Insights**: Entities emphasize Ruto's leadership ("commanderin chief"), international relations ("saudi arabia," "african union"), economic policies ("hustler fund," "bottom-up"), health reforms ("taifa care," "nhif"), and challenges ("al shabaab," "protests").
- **Implications**: The data highlights Ruto's global engagement, domestic reforms (e.g., healthcare, agriculture), and focus on timelines/metrics, reflecting a proactive presidency amid regional security issues.



### 4. Word Frequency Analysis (Ruto_wordfreq_combined.csv)

**Description**: This dataset lists words and their frequency counts, providing insight into the most common terms in the texts.

**Key Findings**:
- **Top Words**:
 
  - "kenya": 109 (central to national identity).
  - "nation": 83.
  - "state": 62.
  - "address": 59 (likely state addresses).
  - "president": 53.
  - "forces": 52 (defense forces).
  - "defence": 52.
  - "national": 52.
  - "cgh": 51 (possibly Commander of the Order of the Golden Heart or similar title).
  - "ruto": 51, "william": 51, "excellency": 51, "phd": 51 (Ruto's full title).
- **Thematic Focus**: Words like "transformation" (38), "healthcare" (34), "security" (31), "affordable" (25), "housing" (24), "economic" (25), "progress" (25), "digital" (15), "education" (15), and "fertiliser" (14) highlight priorities in economy, health, agriculture, and digital transformation.
- **Policy Emphasis**: Terms such as "bottomup" (10), "hustler" (9), "taifa" (6), "nhif" (5), and "corruption" (14) reflect Ruto's "bottom-up" economic model, anti-corruption stance, and health reforms.
- **Implications**: Compared to Moi's frequencies (e.g., more parliamentary terms like "bunge"), Ruto's show a modern focus on metrics, transformation, and sectors like digital and healthcare, aligning with his hustler narrative and post-COVID recovery efforts.



## Synthesis and Implications

- **Political Discourse**: The datasets portray Ruto's presidency as data-driven and transformative, with emphases on national security ("forces," "defence"), economic reforms ("bottomup," "hustler"), health ("healthcare," "taifa care"), and agriculture ("fertiliser," "farmers"). The word cloud reinforces this with visuals of "kenya," "ruto," and "transformation."
- **Sentiment Context**: Predominantly neutral (70%) with positive leaning (21%) suggests official optimism around Ruto's initiatives, though negatives (8%) may tie to protests or challenges.

- **Modern Focus**: Unlike Moi's bilingual, parliamentary-heavy discourse, Ruto's is more metric-oriented and sector-specific, reflecting a contemporary, tech-savvy approach.
- **Historical Context**: References to dates (e.g., "november," "next year") and entities (e.g., "african union") indicate recent addresses (2020s), amid global events like economic recovery and climate issues.


## Conclusion

The Ruto datasets reveal a presidency focused on transformation, security, and inclusive growth, with a positive-leaning tone in formal contexts. The emphasis on metrics, health, and digital initiatives distinguishes Ruto's discourse from predecessors like Moi, offering insights into Kenya's current political landscape. 

