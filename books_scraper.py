# 1. Import libraries
# 2. Set the url of the page to scrape
# 3. Download the page
# 4. Parse the page content
# 5. Find the data you need
# 6. Extract data and store 
# 7. Save the csv file
# 8. Visualize the data

# 1. Import libraries:
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Set the url of the page to scrape
BASE_URL = "https://books.toscrape.com/catalogue/category/books_1/index.html"

# 3. Download the page / Fetch the HTML page
try:
    response = requests.get(BASE_URL)
    
    if response.status_code == 200:
        print("✅ Download Successful")
        
        # 4. Parse the page content
        soup = BeautifulSoup(response.text, "html.parser")
        print("✅ Page parsed successfully")
        
        # 5. Find the data you need
        books = soup.select("article.product_pod")
        print(f"✅ Found {len(books)} books")
        
        # 6. Extract data & store
        data = []
        for book in books:
            title = book.h3.a["title"]
            price = book.select_one("p.price_color").text
            availability = book.select_one("p.instock.availability").text.strip()
            
            data.append({"title": title, "price": price, "availability": availability})
        
        print("✅ Data extracted successfully")
        
        # 7. Save the csv file
        df = pd.DataFrame(data)
        df.to_csv("books_page1.csv", index=False)
        print(f"✅ Saved {len(df)} books to books_page1.csv")
        
        # 8. Visualize the data
        plt.figure(figsize=(10,6))
        
        availability_counts = df['availability'].value_counts()
        
        # Create bar chart
        plt.bar(availability_counts.index, availability_counts.values)
        plt.title("Book Availability Status")
        plt.xlabel("Availability")
        plt.ylabel("Number of Books")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('books_availability_chart.png')
        print("✅ Visualization saved as books_availability_chart.png")
        plt.show()
        
    else:
        print(f"❌ Download failed! Status code: {response.status_code}")

except Exception as e:
    print(f"❌ Error: {e}")

print("🎉 Program completed!")