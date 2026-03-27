# Filmpalast Rating Scraper

Scripts to scrape and process movie ratings from [filmpalast.to](https://filmpalast.to), a German film streaming directory.

## Scripts

| File | Description |
|------|-------------|
| `get_code.py` | Scrapes thriller genre listings (79 pages) and saves raw HTML to `content.txt` |
| `gpt4.py` | Parses `content.txt` → extracts titles, star ratings, links → writes `movie_info.xlsx` |
| `getyear.py` | Reads `movie_info.xlsx`, fetches publication year per film, updates the file |
| `film.py` | Standalone prototype showing BeautifulSoup parsing of a single movie article |

## Usage

### 1. Scrape movie listings
```bash
python get_code.py
```
Generates `content.txt` (~7 MB of raw HTML from 79 pages of thriller listings).

### 2. Extract movie info to Excel
```bash
python gpt4.py
```
Generates `movie_info.xlsx` with columns: `Movie Title`, `Star_On_Count`, `Star_Off_Count`, `Movie Link`.

### 3. Add publication years
```bash
python getyear.py
```
Reads `movie_info.xlsx`, fetches the publication year for each film from its individual page, and updates the file in place.

## Installation

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.8+
