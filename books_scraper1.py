# 1.Import libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sn
import numpy as np


# 2. Set the url of the website to scrape
BASE_URL = "https://books.toscrape.com/catalogue/category/books_1/index.html"

#3. Download the page/ Fetch the HTML page
response = requests.get(BASE_URL)
if response.status_code == 200:
    print("Successfully fetched the page")
else:
    print(f"Failed to retrieve the page. Status code: {response.status_code}")

# 4. Parse the HTML content
soup=BeautifulSoup(response.content,'html.parser')
print("Page parsed successfully")

# 5. Find the data you want to scrape
books = soup.select("article.product_pod")
print(f"Found {len(books)} books")

# 6. Extract data and store
data=[]
for book in books:
    title = book.h3.a["title"]
    price = book.select_one("p.price_color").text
    availability = book.select_one("p.instock.availability").text.strip()

    data.append({"title": title, "price": price, "availability" : availability})

print("Data extracted successfully")

# 7.    Create a DataFrame
df=pd.DataFrame(data)
df.to_csv("books_page1.csv", index=False)
print(f"Data {len(df)} saved to books_page1.csv")

# 8. Visualize the data


        
        
        # Clean price data 
df['price_numeric'] = df['price'].str.replace('£', '').astype(float)
        
        # Create enhanced visualizations
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('📚 Book Analysis - Page 1', fontsize=16)
        
        # 1. Individual book prices
axes[0, 0].bar(range(len(df)), df['price_numeric'], color='skyblue')
axes[0, 0].set_title('📊 Individual Book Prices')
axes[0, 0].set_xlabel('Book Index')
axes[0, 0].set_ylabel('Price (£)')
        
        # 2. Price distribution
axes[0, 1].hist(df['price_numeric'], bins=8, color='lightgreen', alpha=0.7)
axes[0, 1].set_title('📈 Price Distribution')
axes[0, 1].set_xlabel('Price (£)')
axes[0, 1].set_ylabel('Count')
        
        # 3. Top 5 expensive books
top_5 = df.nlargest(5, 'price_numeric')
axes[1, 0].barh(range(len(top_5)), top_5['price_numeric'], color='coral')
axes[1, 0].set_title('💰 Top 5 Most Expensive')
axes[1, 0].set_xlabel('Price (£)')
axes[1, 0].set_yticks(range(len(top_5)))
axes[1, 0].set_yticklabels([title[:15] + '...' for title in top_5['title']], fontsize=9)
        
        # 4. Availability (original)
availability_counts = df['availability'].value_counts()
axes[1, 1].bar(availability_counts.index, availability_counts.values, color='gold')
axes[1, 1].set_title('📦 Availability Status')
plt.tight_layout()
plt.savefig('books_enhanced_analysis.png', dpi=300, bbox_inches='tight')
print("✅ Enhanced visualization saved!")
plt.show()
        
        # Price statistics
print(f"\n💰 Price Stats: Min=£{df['price_numeric'].min():.2f}, Max=£{df['price_numeric'].max():.2f}, Avg=£{df['price_numeric'].mean():.2f}")











