import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Download the page
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}
resp = requests.get(url, headers=headers)
print("Status code:", resp.status_code)  # Expect 200

# 2. Parse the HTML
soup = BeautifulSoup(resp.text, "html.parser")

# 3. Find the right table
# Wikipedia often uses <table class="wikitable"> for such lists
table = soup.find("table", {"class": "wikitable"})

# 4. Read the table into pandas directly (pandas can parse HTML tables)
df_list = pd.read_html(str(table))
if len(df_list) > 0:
    df = df_list[0]
else:
    raise Exception("No table found")

# 5. Clean & inspect
print(df.head())
print(df.columns)

# (Optional) rename columns, drop unwanted columns, or convert types
# For example, strip “(USD millions)” from a column name:
df.columns = [col.replace("\n", " ").strip() for col in df.columns]


