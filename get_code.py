import requests
from bs4 import BeautifulSoup
import time

def get_content(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    content_div = soup.find('div', {'id': 'content'})
    return content_div

def save_content(content, filename):
    with open(filename, 'a', encoding='utf-8') as f:  # 'a' for append mode
        f.write(str(content))
        f.write('\n')  # Add a newline between contents from different pages

def main():
    base_url = 'https://filmpalast.to/search/genre/Thriller/'
    for i in range(1, 80):  # Adjust range according to the number of pages
        url = base_url + str(i)
        content = get_content(url)
        save_content(content, 'content.txt')  # Save to the same .txt file
        time.sleep(1)  # To prevent overloading the server

if __name__ == "__main__":
    main()
