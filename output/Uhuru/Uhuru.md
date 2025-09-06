# Analysis Report for Uhuru Datasets

## Overview

This report analyzes four CSV datasets derived from natural language processing (NLP) tasks applied to content related to Uhuru Kenyatta, former President of Kenya. The datasets include topic modeling results, sentiment analysis, named entity recognition, and word frequency counts, extracted from speeches, state addresses, or related texts from Uhuru's presidency. 

This report summarizes key findings, providing insights into the political, social, and economic themes in the texts, as well as the sentiment and key entities associated with Uhuru. The analysis highlights patterns and trends, with a focus on their implications for understanding Uhuru's presidency and Kenyan political discourse. Note that some data appears truncated (e.g., entity and word frequency files), suggesting these are excerpts from larger datasets. An accompanying word cloud image visually represents the most prominent terms, emphasizing themes like "kenya," "administration," "nation," "number," "government," and "economy."

## Findings

### 1. Topic Modeling (Uhuru_topics_combined.csv)

**Description**: This dataset contains five topics generated through topic modeling , with each topic represented by a weighted list of top words.

**Key Findings**:
- **Common Themes**: The topics revolve around Kenyan governance, national development, and administrative issues:
  - **Topic 0**: Emphasizes  "us" (0.009), "members" (0.007), "hon" (0.007), "kenyans" (0.007), "kenya" (0.006), "year" (0.006), and "will" (0.005), suggesting discussions on national unity, parliamentary members, and future-oriented policies.

  - **Topic 2**: Highlights "<number>" (0.052), "kenya" (0.007), "will" (0.006), "administration" (0.006), "years" (0.004), "kenyans" (0.004), "national" (0.004), and "country" (0.004), focusing on long-term administration and national progress.
  - **Topic 3**: Includes "<number>" (0.042), "kenya" (0.008), "will" (0.007), "national" (0.007), "speaker" (0.006), "mr" (0.006), "kenyans" (0.005), and "nation" (0.004), emphasizing parliamentary addresses and national identity.
- **Numeric Dominance**: "<number>" has high weights across topics, likely representing statistical references to budgets, timelines, or metrics in speeches.

- **Implications**: The topics reflect Uhuru’s emphasis on administration, national development, and future planning, aligning with his "Big Four" agenda (e.g., health, economy).



### 2. Sentiment Analysis (Uhuru_sentiment_combined.csv)

**Description**: This dataset summarizes the sentiment of text chunks mentioning "Uhuru," categorized as positive, neutral, or negative.

**Key Findings**:
- **Sentiment Distribution** (458 total chunks):
  - **Positive**: 108 (24% of total).
  - **Neutral**: 339 (74% of total).
  - **Negative**: 11 (2% of total).
- **Dominant Sentiment**: Neutral sentiment prevails (74%), indicating primarily factual or official references, common in presidential addresses.
- **Positive vs. Negative**: Positive sentiments (24%) greatly exceed negative ones (2%), suggesting a largely favorable portrayal, possibly tied to achievements in development or unity.
- **Implications**: The low negativity reflects Uhuru's focus on progress and stability, with positives highlighting successes in areas like devolution or economic growth.

**Potential Use**: Link sentiments to specific entities or topics for deeper context on public perception.

### 3. Named Entity Recognition (Uhuru_entities_combined.csv)

**Description**: This dataset lists entities extracted from the text, labeled as PERSON, ORG, GPE (geopolitical entity), DATE, CARDINAL, NORP (nationality or group), etc.

**Key Findings**:
- **Prominent Entities**:
  - **Persons**: "uhuru kenyatta" (frequent), "hon,"  "yoweri kaguta," 

  - **Organizations**: "senate," "nation address house," "l7 world health organization," "covidl9," "national assembly national government constituency development fund," "office ministry health full responsibility spearheading national response latest disruption social order nations," "mathari l7 national," "universal heatth care programme," "united nations," "african union," "united nations security council," "fidelity international law commitment international obligations critical structured management international diplomatic relations," "united states america canada," "fidelity."
  - **Geopolitical Entities**: "kenya" (highly frequent), "nairobi," "africa," "nyeri machakos kisumu isiolo preparation roll," "east africas," "judiciary county," "nairobi county," "nairobi naivasha," "new york," "ethiopia," "ltamibia uganda," "france," "china," "united kingdom," "republic uganda," "museveni."
  - **Dates**: "november," "eleven years five years," "six years," "six months," "third decade 21st century," "nearly entire year," "january last year," "30th january 2o2o," "march 2o2o," "28th february," "202q," "13th march," "2l days weeks," "thursday 12s november," "august," "preceding years 25th," "annually," "january 2o2l," "second year," "december 2o2o," "almost sixty years," "19th century," "21st century," "last month," "last year," "early month," "fiscal year," "last three years," "2o2o," "zol9," "scheme weeks," "later year," "2ol3," "october."
  - **Other**: Cardinals (e.g., "one," "two," "three," "four," "millions," "seven," "eight," "thirty," "100oo," "5rooo," "11roo0," "25oooo," "4l," "10ro0o," "1o billion," "two hundred eighty," "nevertheles$," "the$e"), quantities (e.g., "million tons," "4l km kisumu kakamega"), money (e.g., "kshs").

- **Contextual Insights**: Entities focus on Uhuru's leadership, international relations ("united nations," "african union"), health crises ("covid," "world health organization"), infrastructure ("roads," "nairobi naivasha"), and devolution ("counties," "national assembly national government constituency development fund").
- **Implications**: The data underscores Uhuru's engagement with global challenges (e.g., COVID-19), regional diplomacy, and domestic reforms like devolution and the Big Four Agenda.



### 4. Word Frequency Analysis (Uhuru_wordfreq_combined.csv)

**Description**: This dataset lists words and their frequency counts, providing insight into the most common terms in the texts.

**Key Findings**:
- **Top Words**:
  - "<number>": 1617 (dominant, numeric placeholders).
  - "kenya": 237.
  - "will": 223 (future-oriented language).
  - "national": 159.
  - "kenyans": 154.
  - "administration": 151.
  - "country": 128.
  - "year": 124.
  - "speaker": 123.
  - "mr": 121.
  - "us": 120.
- **Thematic Focus**: Terms like "health" (99), "security" (89), "development" (81), "economic" (80), "economy" (62), "programme" (62), "infrastructure" (40), "devolution" (30), "covid" (35), and "corruption" (41) highlight priorities in health, security, economic growth, and anti-corruption efforts.
- **Policy Emphasis**: Words such as "big" (45, possibly "Big Four"), "universal" (22), "affordable" (23), "jobs" (28), and "unity" (36) reflect Uhuru's agenda on universal health, housing, manufacturing, and national cohesion.
- **Implications**: The frequencies indicate a discourse centered on administration, national progress, and challenges like the pandemic, with a strong emphasis on metrics and future commitments.



## Synthesis and Implications

- **Political Discourse**: The datasets depict Uhuru's presidency as administrative and development-focused, with strong themes of national unity, economic reforms, health (especially COVID-19), and infrastructure. The word cloud captures this with visuals of "kenya," "administration," and "nation."
- **Sentiment Context**: Mostly neutral (74%) with significant positives (24%) and minimal negatives (2%) suggest an emphasis on achievements and stability in official narratives.

- **Modern Governance**: The focus on metrics ("<number>"), health, and economy reflects Uhuru's efforts to modernize Kenya through initiatives like the Big Four Agenda.
- **Historical Context**: Dates and entities point to Uhuru's second term (2017-2022), marked by COVID-19 responses, devolution, and global engagements.

## Conclusion

The Uhuru datasets offer a view of a presidency centered on administration, national development, and resilience against challenges like COVID-19. The data-driven, positive-leaning discourse highlights Uhuru's legacy in devolution, health, and economic progress, providing valuable material for political and linguistic studies on Kenya's recent history.



