import requests
from bs4 import BeautifulSoup
import random
import time
import itertools

# Rotating User-Agent strings to mimic different browsers
user_agents = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:93.0) Gecko/20100101 Firefox/93.0',
    'Mozilla/5.0 (Windows NT 6.1; WOW64; rv:61.0) Gecko/20100101 Firefox/61.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36 Edg/91.0.864.59'
]

# Create an iterator for rotating the User-Agent
user_agent_iterator = itertools.cycle(user_agents)

# Function to search for a product and extract content details
def search_amazon_product(product_name):
    # Amazon search URL
    search_url = f"https://www.amazon.com/s?k={product_name.replace(' ', '+')}"

    # Rotate User-Agent for each request
    headers = {
        'User-Agent': next(user_agent_iterator),
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'Connection': 'keep-alive'
    }

    # Send a GET request to the search URL
    try:
        response = requests.get(search_url, headers=headers)
        if response.status_code == 503:
            print("503 Error: Service Unavailable. Retrying in a moment.")
            time.sleep(5)  # Retry after a short delay
            return search_amazon_product(product_name)  # Retry recursively
        elif response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')

            # Find the first product in the search results
            product = soup.find('div', {'class': 's-main-slot'}).find('div', {'data-asin': True})

            if product:
                # Extract product title
                title = product.find('span', {'class': 'a-text-normal'})
                title = title.text if title else "No title available"

                # Extract product link
                link = product.find('a', {'class': 'a-link-normal'})
                product_url = 'https://www.amazon.com' + link['href'] if link else "No link available"

                # Extract product price (if available)
                price = product.find('span', {'class': 'a-price-whole'})
                price = price.text if price else "Price not available"

                # Extract product rating (if available)
                rating = product.find('span', {'class': 'a-icon-alt'})
                rating = rating.text if rating else "Rating not available"

                # Return the extracted product details
                return {
                    'title': title,
                    'url': product_url,
                    'price': price,
                    'rating': rating
                }
            else:
                return "No products found"

        else:
            print(f"Error: Unable to retrieve the page. Status code: {response.status_code}")
            return None
    except requests.RequestException as e:
        print(f"Request error: {e}")
        return None

# Function to add delay between requests
def delay_between_requests():
    time.sleep(random.uniform(3, 7))  # Longer random delay (between 3 to 7 seconds)

# Example usage
product_name = "laptop"
product_details = search_amazon_product(product_name)

if product_details:
    print(product_details)

# Add a delay before making another request
delay_between_requests()
