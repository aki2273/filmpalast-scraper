import pandas as pd
from bs4 import BeautifulSoup
import html

def extract_info(html_content):
    # Convert HTML entities back into actual tags
    html_content = html.unescape(html_content)

    soup = BeautifulSoup(html_content, 'html.parser')

    # Find all movie entries
    movie_entries = soup.find_all('article', class_=['liste', 'glowliste', 'rb'])

    print(f"Number of movie entries found: {len(movie_entries)}")  # Debug print

    movie_info = []
    for i, movie in enumerate(movie_entries):
        # Find the movie title
        try:
            movie_title = movie.find('a').get('title')
        except AttributeError:
            print(f"Error while finding movie title at entry {i+1}. Skipping this entry.")
            continue

        # Find the movie link
        try:
            movie_link = movie.find('a').get('href')
        except AttributeError:
            print(f"Error while finding movie link at entry {i+1}. Skipping this entry.")
            continue

        # Count the number of 'star_on' and 'star_off'
        try:
            star_on_count = len(movie.find_all('img', src='https://filmpalast.to/themes/downloadarchive/images/star_on.png'))
            star_off_count = len(movie.find_all('img', src='https://filmpalast.to/themes/downloadarchive/images/star_off.png'))
        except AttributeError:
            print(f"Error while counting stars at entry {i+1}. Skipping this entry.")
            continue

        movie_info.append((movie_title, star_on_count, star_off_count, movie_link))

    return movie_info


def write_info_to_excel(file_name, movie_info):
    df = pd.DataFrame(movie_info, columns=['Movie Title', 'Star_On_Count', 'Star_Off_Count', 'Movie Link'])
    df.to_excel(file_name, index=False)


def main():
    # Open and read the HTML file
    with open('content.txt', 'r') as file:
        html_content = file.read()

    movie_info = extract_info(html_content)

    # Write the info to a new Excel file
    write_info_to_excel('movie_info.xlsx', movie_info)


if __name__ == "__main__":
    main()
