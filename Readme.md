Advanced Multi-Page Ecommerce Web Scraper

Project Overview

This project is a Python-based multi-page web scraper developed to automate product data collection from an ecommerce website. The scraper navigates through multiple pages using pagination logic, extracts structured product information, performs data cleaning, removes duplicate records, and exports the final dataset into a clean CSV file.

The project was built by manually inspecting real website elements using browser developer tools and implementing custom extraction logic with BeautifulSoup.


---

Problem Statement

Many ecommerce websites display products across multiple pages. Manually collecting product information from every page is time-consuming and inefficient.

This scraper automates the entire workflow by:

Visiting multiple pages automatically

Extracting product information from each page

Cleaning and organizing the data

Exporting the final dataset into CSV format



---

Features

Multi-page scraping using pagination

Automated page URL generation

Product name extraction

Product price extraction and formatting

Product rating extraction

Duplicate record removal

Structured CSV export

Real website inspection using browser developer tools

Data cleaning and formatting

Beginner-to-intermediate scraping workflow



---

Technologies Used

Python

requests

BeautifulSoup4

pandas



---

Website Used

Books to Scrape

https://books.toscrape.com/

This website is designed for web scraping practice and was used to simulate real-world ecommerce scraping workflows.


---

Data Extracted

The scraper collects the following fields:

Field Description

Product Name Full product title
Price Cleaned numeric product price
Rating Product rating extracted from HTML classes



---

Core Concepts Practiced

1. HTML Inspection

Used browser Inspect Element tools to:

Identify repeating product containers

Understand HTML hierarchy

Detect tags, classes, and attributes

Locate pagination links



---

2. Pagination Handling

Implemented dynamic URL generation using Python loops to scrape multiple pages automatically.

Example:

for page in range(2, 11):


---

3. Data Cleaning

Performed:

Currency symbol removal

String-to-float conversion

Duplicate removal

Structured dataset creation



---

4. Structured Data Export

Used pandas DataFrame to organize extracted data and export it into CSV format.


---

Project Workflow

1. Send HTTP request to webpage


2. Parse HTML using BeautifulSoup


3. Identify repeating product containers


4. Loop through multiple pages


5. Extract product details


6. Clean extracted values


7. Remove duplicate records


8. Create structured DataFrame


9. Export final CSV dataset




---

Output

The scraper generates a clean CSV file containing structured product information collected from multiple pages.

Example Output:

Product Name Price Rating

Product A 51.77 Three
Product B 35.02 Five



---

Skills Demonstrated

Web Scraping

Multi-Page Scraping

Pagination Automation

HTML Inspection

Data Cleaning

CSV Export Automation

Structured Data Extraction

Python Automation

Debugging and Problem Solving

Real Website Scraping Workflow



---

Learning Highlights

This project focused heavily on understanding how real websites are structured and how data can be extracted efficiently using Python.

Special focus areas included:

Manual selector identification

Pagination logic

Dynamic URL handling

Nested loops

Data cleaning techniques

Debugging scraping issues



---

Future Improvements

Potential upgrades for future versions:

Excel export support

Selenium integration for dynamic websites

Email extraction using regex

Database storage

Scheduling automated scraping tasks

Scraping larger ecommerce datasets



---

Author

Prateek Gupta

Python Web Scraping & Data Automation Projects