# 🎬 Top 100 Films ETL & Analysis

## 📌 Project Overview

This project is an **ETL (Extract, Transform, Load)** pipeline that scrapes the top 100 highly-ranked films from the web, cleans the data, saves it in multiple formats (CSV, Excel, SQLite), and generates visual insights about the history of cinema.

## 🔄 Pipeline Steps

1.  **Extract**: Scrape data from _EverybodyWiki_ using `BeautifulSoup`.
2.  **Transform**:
    - Convert data types (Strings -> Integers/Floats).
    - Handle missing values (NaN removal).
3.  **Load**: Save clean data into:
    - `data/top_100_films.csv`
    - `data/Top_Movies.xlsx`
    - `data/movies_db.sqlite`
4.  **Visualize**: Generate charts to analyze the "Golden Age" of cinema.

## 📊 Visual Insights

### 1. Distribution of Films by Year

![Distribution](images/films_per_year.png)

### 2. Years with Most Top-Ranked Films

![Top Years](images/years_top_ranked.png)

## 🛠️ Tech Stack

- **Python 3.x**
- **BeautifulSoup4** (Web Scraping)
- **Pandas** (Data Manipulation)
- **SQLite** (Database Storage)
- **Matplotlib & Seaborn** (Data Visualization)

## 🚀 How to Run

1.  Clone the repository:
    ```bash
    git clone [https://github.com/Mahmoud455Salah/Top-100-Films-ETL.git](https://github.com/Mahmoud455Salah/Top-100-Films-ETL.git)
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the script:
    ```bash
    python main.py
    ```

## 📂 Project Structure

```text
├── data/           # Generated Output files (CSV, Excel, DB)
├── images/         # Generated Visualizations
├── main.py         # Main script
├── requirements.txt
└── README.md
```
