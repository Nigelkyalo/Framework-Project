# ============================
# cord19_analysis.py
# Basic Analysis of CORD-19 Metadata
# ============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv("metadata.csv")

# ---------------------------
# Part 1: Data Loading and Basic Exploration
# ---------------------------
print("First 5 rows:")
print(df.head())
print("\nShape:", df.shape)
print("\nInfo:")
print(df.info())
print("\nMissing values:")
print(df.isnull().sum())

# ---------------------------
# Part 2: Data Cleaning and Preparation
# ---------------------------
df = df[['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']]
df['publish_time'] = pd.to_datetime(df['publish_time'], errors="coerce")
df = df.dropna(subset=['publish_time'])
df['year'] = df['publish_time'].dt.year
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# ---------------------------
# Part 3: Data Analysis and Visualization
# ---------------------------

# Papers per year
year_counts = df['year'].value_counts().sort_index()
plt.figure(figsize=(10,5))
year_counts.plot(kind="bar", color="skyblue")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("papers_per_year.png")
plt.close()

# Top journals
top_journals = df['journal'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(y=top_journals.index, x=top_journals.values, palette="viridis")
plt.title("Top 10 Journals by Paper Count")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.close()

# Word frequency in titles
words = " ".join(df['title'].dropna()).lower().split()
common_words = Counter(words).most_common(20)
print("\nMost common words in titles:", common_words)

# Word cloud
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.tight_layout()
plt.savefig("wordcloud.png")
plt.close()

# Distribution by source
plt.figure(figsize=(10,5))
sns.countplot(y=df['source_x'], order=df['source_x'].value_counts().index)
plt.title("Distribution of Papers by Source")
plt.tight_layout()
plt.savefig("source_distribution.png")
plt.close()
