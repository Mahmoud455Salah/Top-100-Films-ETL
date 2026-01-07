# Importing Libraries
import requests
import pandas as pd
from bs4 import BeautifulSoup
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- Create Folders if they don't exist ---
if not os.path.exists('data'):
    os.makedirs('data')
if not os.path.exists('images'):
    os.makedirs('images')

# ==========================================
# 1. Extraction
# ==========================================
# Loading the Page
print("1. Loading the webpage...")
url = 'https://web.archive.org/web/20230902185655/https://en.everybodywiki.com/100_Most_Highly-Ranked_Films'

try:
    response = requests.get(url)
    html_page = response.text
    # HTML Parsing
    soup = BeautifulSoup(html_page, 'html.parser')
    # Specifying the table
    table = soup.find('table', class_='wikitable')
    rows = table.find_all('tr')
except Exception as e:
    print(f"Error fetching data: {e}")
    rows = []

films_data = []

# Loop through rows
print("2. Extracting rows...")
for row in rows[1:]: # skip header
    cols = row.find_all('td')

    if len(cols)>=3:
        avg_rank = cols[0].get_text(strip=True)
        film = cols[1].get_text(strip=True)
        year = cols[2].get_text(strip=True)

        films_data.append({
            'Average Rank': avg_rank,
            'Film': film,
            'Year': year
        })


# DataFrame
df = pd.DataFrame(films_data)

# ==========================================
# 2. Transformation
# ==========================================
print("3. Cleaning Data...")
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df['Average Rank'] = pd.to_numeric(df['Average Rank'], errors='coerce')

# Droping any empty(NaN) rows if it exists
df.dropna(inplace=True)

# Transform Year to Intager
df['Year'] = df['Year'].astype(int)

print('✅ Data is ready!')


# ==========================================
# 3. Loading (Updated Paths)
# ==========================================

# Saving to CSV (Inside 'data' folder)
csv_filename = 'data/top_100_films.csv'
df.to_csv(csv_filename, index=False)
print(f"✅ Saved to {csv_filename}")

# Saving to Excel (Inside 'data' folder)
exl_name = 'data/Top_Movies.xlsx'
df.to_excel(exl_name ,index= False, engine='openpyxl')
print(f"✅ Saved to EXCEL : {exl_name}")

# Saving to SQLite db (Inside 'data' folder)
db_name = 'data/movies_db.sqlite'
conn = sqlite3.connect(db_name)
df.to_sql('Top_Films', conn, if_exists='replace', index=False)
print(f"✅ Saved to SQLite Database: {db_name}")
conn.close()
 

# ==========================================
# 4. Insights & Visualizations (Updated Paths)
# ==========================================

# Insight 1: What is the oldest & newest film in the list
df_sorted = df.sort_values(by='Year')

oldest = df_sorted.iloc[0]
newest = df_sorted.iloc[-1]

print("\n--- 🧠 Insights ---")
print(f"🎥 Oldest film in the list: {oldest['Film']} ({oldest['Year']})")
print(f'🎥 Newest film in the list: {newest['Film']} ({newest['Year']})')

# Visualization 1
plt.figure(figsize=(10, 6))
sns.histplot(data=df, x='Year', bins=20, kde=True, color='skyblue')
plt.title('Distribution of Top 100 Films by Year', fontsize=16)
plt.xlabel('Release Year')
plt.ylabel('Number of Films')
plt.grid(axis='y', linestyle='--', alpha=0.7)
# Saving to 'images' folder
plt.savefig('images/films_per_year.png')
# plt.show() # Commented out for automated running, uncomment if you want to see it

# Insight 2: Years with the Most Top-Ranked Films
top_years = df['Year'].value_counts().head(5)
print("\n📅 Top 5 Years with most entries:")
print(top_years)

# Visualization 2
plt.figure(figsize=(8, 5))
sns.barplot(x=top_years.index, y=top_years.values, palette='viridis')
plt.title('Years with the Most Top-Ranked Films', fontsize=14)
plt.xlabel('Year')
plt.ylabel('Count')
# Saving to 'images' folder
plt.savefig('images/years_top_ranked.png')
# plt.show()

print("\n✅ Project Completed Successfully!")