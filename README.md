# Data Scraping Assignment

## Overview
This project collects data from:
- Blog
- YouTube
- PubMed

## Features
- Multi-source data scraping
- Metadata extraction
- Trust score calculation
- JSON structured output
- Error handling for restricted sources

## Output
Data is stored in output.json file.

## Tech Stack
- Python
- BeautifulSoup
- Requests
- YouTube Transcript API

- ## Error Handling
- Handles HTTP 403 errors (e.g., PubMed)
- Uses fallback values when data is unavailable
