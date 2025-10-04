# Frameworks_Assignment.py
# Name: Stephen_Deniyet
# Simple analysis of the CORD-19 metadata.csv file
# Beginner version – for PLP Python Frameworks Assignment

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# =================================
# PART 1: Loading and Exploring Data

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

try:
    # load the dataset
    data = pd.read_csv("metadata.csv", encoding='utf-8', on_bad_lines='skip')
    st.success("Data loaded successfully!")
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# showing first few rows
st.subheader("Sample Data")
st.write(data.head())

# showing basic info
st.write("Number of rows and columns:", data.shape)

# checking missing values
st.subheader("Missing Values (Top Columns)")
st.write(data.isnull().sum().head())

# ================================
# PART 2: Data Cleaning

st.subheader("Data Cleaning")

# only clean if publish_time exists
if "publish_time" in data.columns:
    data = data.dropna(subset=["publish_time"])
    data["publish_time"] = pd.to_datetime(data["publish_time"], errors='coerce')
    data["year"] = data["publish_time"].dt.year
else:
    st.warning("Column 'publish_time' not found in dataset, skipping date cleaning.")
    data["year"] = None

# create title word count if title column exists
if "title" in data.columns:
    data["title"] = data["title"].astype(str)
    data["title_word_count"] = data["title"].apply(lambda x: len(x.split()))
else:
    st.warning("Column 'title' not found in dataset, skipping title word count.")
    data["title_word_count"] = 0

st.write("Cleaned data sample:")
st.write(data.head())

# =====================================
# PART 3: Simple Analysis

st.subheader("Basic Analysis")

# publications per year
if "year" in data.columns and data["year"].notnull().any():
    year_counts = data["year"].value_counts().sort_index()
    st.write("Publications per Year:")
    st.write(year_counts)
else:
    st.write("No year data available for analysis.")

# top 10 journals
if "journal" in data.columns:
    top_journals = data["journal"].value_counts().head(10)
    st.write("Top 10 Journals:")
    st.write(top_journals)
else:
    st.write("No 'journal' column found in dataset.")

# ======================================
# PART 4: Visualizations

st.subheader("Visualizations")

if "year" in data.columns and data["year"].notnull().any():
    min_year = int(data["year"].min())
    max_year = int(data["year"].max())

    year_range = st.slider("Select year range", min_year, max_year, (min_year, max_year))

    filtered = data[(data["year"] >= year_range[0]) & (data["year"] <= year_range[1])]

    # bar chart for publications by year
    st.write("Publications by Year")
    fig, ax = plt.subplots()
    filtered["year"].value_counts().sort_index().plot(kind='bar', ax=ax)
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Publications")
    ax.set_title("Publications Over Time")
    st.pyplot(fig)
else:
    st.write("No year data to visualize.")

# bar chart for top journals
if "journal" in data.columns:
    st.write("Top Publishing Journals")
    fig2, ax2 = plt.subplots()
    data["journal"].value_counts().head(10).plot(kind='bar', color='skyblue', ax=ax2)
    ax2.set_title("Top 10 Journals")
    ax2.set_xlabel("Journal")
    ax2.set_ylabel("Count")
    st.pyplot(fig2)



