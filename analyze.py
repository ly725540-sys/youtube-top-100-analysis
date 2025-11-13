# ------------------------------------------------------------
# YouTube Hits 100 Dataset Analysis from ZIP
# ------------------------------------------------------------

# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from zipfile import ZipFile

# Step 2: Load CSV from ZIP file
zip_path = "C:\\Users\\ly725\\Downloads\\deepanshu analysis\\archive.zip"
csv_filename = "youtube-top-100-songs-2025.csv"  

with ZipFile(zip_path) as z:
    with z.open(csv_filename) as f:
        df = pd.read_csv(f)

# Step 3: Explore dataset
print("----- FIRST 5 ROWS -----")
print(df.head())

print("\n----- BASIC INFO -----")
print(df.info())

print("\n----- SUMMARY STATISTICS -----")
print(df.describe())

# Step 4: Check for missing values
print("\n----- MISSING VALUES -----")
print(df.isnull().sum())

# ------------------------------------------------------------
# ANALYSIS 1: Top Categories by Number of Videos
# ------------------------------------------------------------
if 'categories' in df.columns:
    plt.figure(figsize=(10,6))
    sns.countplot(y='categories', data=df, order=df['categories'].value_counts().index, palette="viridis")
    plt.title("Top Categories by Number of Videos")
    plt.xlabel("Count")
    plt.ylabel("Category")
    plt.show()
else:
    print("Column 'categories' not found in dataset")

# ------------------------------------------------------------
# ANALYSIS 2: Relationship Between Views and Likes
# ------------------------------------------------------------
# 'likes' column is missing, so we can skip or analyze another numeric column
if 'view_count' in df.columns and 'channel_follower_count' in df.columns:
    plt.figure(figsize=(8,6))
    sns.scatterplot(x='view_count', y='channel_follower_count', data=df, alpha=0.6)
    plt.title("View Count vs Channel Follower Count")
    plt.xlabel("View Count")
    plt.ylabel("Channel Follower Count")
    plt.show()
else:
    print("Required numeric columns not found in dataset")

# ------------------------------------------------------------
# ANALYSIS 3: Top 10 Most Viewed Videos
# ------------------------------------------------------------
if 'view_count' in df.columns:
    top_videos = df.sort_values('view_count', ascending=False).head(10)
    print("\n----- TOP 10 MOST VIEWED VIDEOS -----")
    print(top_videos[['title', 'view_count', 'channel', 'channel_follower_count']])

    plt.figure(figsize=(10,6))
    sns.barplot(x='view_count', y='title', data=top_videos, palette="coolwarm")
    plt.title("Top 10 Most Viewed Videos")
    plt.xlabel("View Count")
    plt.ylabel("Video Title")
    plt.show()
else:
    print("Column 'view_count' not found in dataset")
