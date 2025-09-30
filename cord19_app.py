# ============================
# cord19_app.py
# Streamlit App for CORD-19 Metadata
# ============================

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv")
    df = df[['title', 'abstract', 'publish_time', 'authors', 'journal', 'source_x']]
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors="coerce")
    df = df.dropna(subset=['publish_time'])
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider("Select year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Visualization: Papers per year
st.subheader("Number of Papers Published per Year")
papers_per_year = filtered_df['year'].value_counts().sort_index()
st.bar_chart(papers_per_year)

# Visualization: Top Journals
st.subheader("Top 10 Journals by Paper Count")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8,5))
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="mako")
ax.set_title("Top Journals")
st.pyplot(fig)

# Data sample
st.subheader("Data Sample")
st.dataframe(filtered_df.head(20))

# Search papers by keyword
st.subheader("Search Papers by Keyword")
keyword = st.text_input("Enter keyword:")
if keyword:
    results = df[df['title'].str.contains(keyword, case=False, na=False)]
    st.write(f"Found {len(results)} papers matching '{keyword}':")
    st.dataframe(results[['title', 'year', 'journal']].head(20))
