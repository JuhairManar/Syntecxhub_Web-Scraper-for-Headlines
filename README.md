
# CNN Headlines Scraper

A simple Python scraper that fetches headlines from CNN
and saves them in JSON format.
Supports keyword filtering, robots.txt compliance, polite delays, and error handling.


## Features

- Fetches headline text, URL, and publish time (if available).
- Respects robots.txt to scrape ethically.
- Adds delays between requests to avoid overloading the server.
- Optional keyword filtering to extract only relevant headlines.
- Saves results in JSON format (output.json).
- Easy to extend for multiple sources in the future.

## Requirements

- Python 3.7+

- Libraries:

``` bash
pip install requests beautifulsoup4

```

## Usage

Run the script from your terminal:

``` bash
python main.py

```


## Prompts and Options

- Keyword filtering: When prompted, you can enter a keyword to filter the headlines. If no keyword is entered, all headlines are fetched.

- Output file: By default, the script will save the data to output.json.

- Delay: The script will add a 1-second delay between requests by default, which can be modified in the script.

## Example Run

``` text
Enter a keyword to filter headlines (press Enter to skip): economy
Fetching headlines...
Saved 12 headlines to output.json

```

## Output Format

The script will create a JSON file with the following structure for each headline:

``` json
{
  "title": "Some CNN headline",
  "url": "https://edition.cnn.com/some-article",
  "time": "2026-01-15T10:30:00Z"
}

```

Each dictionary represents a headline with the following keys:

title: The headline's text

url: The full URL to the article

time: The publication time of the article in ISO 8601 format