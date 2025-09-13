# 1. Data Loading and Exploration 
# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CORD-19 metadata
try:
    df = pd.read_csv("metadata.csv")
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("File not found. Please check your path.")

# Inspect data
print(df.shape)
print(df.info())
print(df.head())

# Check missing values
print("Missing values per column:")
print(df.isnull().sum())

# Basic statistics for numerical columns
print(df.describe())

# 2. Data Cleaning and Preparation
# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Drop rows without publish_time
df_clean = df.dropna(subset=['publish_time'])

# Extract year
df_clean['year'] = df_clean['publish_time'].dt.year

# Create abstract word count column
df_clean['abstract_word_count'] = df_clean['abstract'].fillna("").apply(lambda x: len(x.split()))

# 3. Data Analysis and Visualization
# Publications by year
year_counts = df_clean['year'].value_counts().sort_index()

plt.figure(figsize=(8,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette='viridis')
plt.title("Number of Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# Top journals
top_journals = df_clean['journal'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(x=top_journals.values, y=top_journals.index, palette='magma')
plt.title("Top 10 Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.show()

# Word frequency in titles (simple)
from collections import Counter
import re

all_titles = " ".join(df_clean['title'].dropna()).lower()
words = re.findall(r'\b\w+\b', all_titles)
word_counts = Counter(words)
common_words = dict(word_counts.most_common(20))

plt.figure(figsize=(10,5))
sns.barplot(x=list(common_words.values()), y=list(common_words.keys()), palette='coolwarm')
plt.title("Top 20 Words in Paper Titles")
plt.xlabel("Frequency")
plt.ylabel("Word")
plt.show()

# 4. Basic Streamlit App
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research paper metadata interactively.")

# Load data
df = pd.read_csv("metadata.csv")
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df_clean = df.dropna(subset=['publish_time'])
df_clean['year'] = df_clean['publish_time'].dt.year

# Sidebar for filtering by year
min_year = int(df_clean['year'].min())
max_year = int(df_clean['year'].max())
year_range = st.sidebar.slider("Select Year Range", min_year, max_year, (min_year, max_year))

filtered_df = df_clean[(df_clean['year'] >= year_range[0]) & (df_clean['year'] <= year_range[1])]

st.write(f"Showing papers from {year_range[0]} to {year_range[1]}")

# Plot publications by year
year_counts = filtered_df['year'].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, palette='viridis', ax=ax)
ax.set_title("Number of Publications by Year")
ax.set_xlabel("Year")
ax.set_ylabel("Number of Papers")
st.pyplot(fig)

# Display top journals
top_journals = filtered_df['journal'].value_counts().head(10)
st.write("Top 10 Journals:")
st.bar_chart(top_journals)

# Show a sample of the data
st.write("Sample Papers:")
st.dataframe(filtered_df[['title', 'journal', 'year']].head(10))

