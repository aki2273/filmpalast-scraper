import pandas as pd
from bs4 import BeautifulSoup
import requests

def get_year_of_publication(url):
    
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    try:
        # Find the div with id 'content'
        content_div = soup.find('div', id='content')

        # Find the div with class 'detail rb pDetails'
        detail_div = content_div.find('article', class_=['detail', 'rb', 'pDetails'])

        # Find the div with class 'bgDark rb clearfix'
        clearfix_div = detail_div.find('div', class_=['bgDark', 'rb', 'clearfix'])

        # Find the unordered list with id 'detail-content-list'
        ul_list = clearfix_div.find('ul', id='detail-content-list')

        # find the list item containing the year
        li_item = ul_list.find('li')

        # Extract the year from the text
        year_text = li_item.text
        year_parts = year_text.split('Veröffentlicht: ')
        if len(year_parts) > 1:
            year = year_parts[1].split()[0]  # split the text and take the first word (the year)
        else:
            raise ValueError("Year not found in the expected format")
    except Exception as e:
        print(f"Error while parsing year for {url}: {e}")
        year = 'N/A'
    
    print(year)
    return year



def main():
    # Read your Excel file into a pandas DataFrame
    
    df = pd.read_excel('movie_info.xlsx')

    # Add a new column 'Year_of_Publication' by applying the function to the 'Movie Link' column
    df['Year_of_Publication'] = df['Movie Link'].apply(get_year_of_publication)

    # Write the DataFrame back to the Excel file
    df.to_excel('movie_info.xlsx', index=False)

if __name__ == "__main__":
    main()
