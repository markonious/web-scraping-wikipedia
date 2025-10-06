# 🕸️ Wikipedia Web Scraper — Largest U.S. Companies by Revenue

## 📘 Overview  
This project is a **web scraping automation** built in Python that extracts the table of the *largest companies in the United States by revenue* from [Wikipedia](https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue).  

The scraper uses **Requests** to fetch HTML content, **BeautifulSoup** to parse and locate the relevant table, and **Pandas** to transform and export the data into a structured **CSV file** for analysis.  

This project demonstrates **data collection, web scraping best practices**, and **data preparation for analytics** — valuable skills in data science workflows.

---

## 🧠 Objectives  
- Automate the extraction of structured company data from the web  
- Transform raw HTML tables into clean tabular datasets  
- Store the extracted data in a reusable and accessible CSV format  
- Showcase practical knowledge in Python-based web scraping  

---

## ⚙️ Tools & Libraries  

| Library | Purpose |
|----------|----------|
| **Requests** | Fetch HTML page content |
| **BeautifulSoup4** | Parse and navigate HTML elements |
| **Pandas** | Extract and clean HTML tables; export to CSV |
| **os** | Handle file paths and directories |

---

## 🚀 How It Works  

1. **Fetch the Wikipedia page** using the Requests library  
2. **Parse the HTML** with BeautifulSoup to locate the first “wikitable” element  
3. **Convert the table into a DataFrame** using Pandas’ `read_html()`  
4. **Clean column names** and remove unnecessary characters  
5. **Save the final dataset** as a CSV file in the project directory  

---

## 💾 Output Example  

| Rank | Name | Industry | Revenue (USD millions) | Employees | Headquarters |
|------|------|-----------|------------------------|------------|---------------|
| 1 | Walmart | Retail | 611,289 | 2,100,000 | Bentonville, Arkansas |
| 2 | Amazon | E-commerce | 513,983 | 1,560,000 | Seattle, Washington |
| 3 | UnitedHealth Group | Healthcare | 324,162 | 400,000 | Minnetonka, Minnesota |

> The full dataset is saved automatically as **`largest_us_companies.csv`**

---

## ▶️ How to Run  

1. **Clone the repository**
   ```bash
   git clone https://github.com/markonious/web-scraping-wikipedia.git
   cd web-scraping-wikipedia

## Author - Mark Adly