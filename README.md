Nepal News Now: A Python-Based News Aggregator
Project Overview

Nepal News Now is a Python-based news aggregation application that collects and displays the latest news articles from multiple Nepali and international news sources. The project provides users with a single platform to view current headlines, summaries, publication time, and direct links to full articles. It demonstrates how Python can be used for real-world data extraction, processing, and presentation using modern tools.

Objective

-The main objective of this project is to develop a Python application that:

-Collects news articles from multiple Nepali and international news websites

-Displays top headlines and summaries in one place

-Allows users to filter news by source, category, and keywords

-Demonstrates the use of web scraping, data processing, and an interactive user interface

Features

-Aggregates news from multiple sources:

-The Kathmandu Post

-OnlineKhabar (English)

-BBC News (World)

Extracts key article information:

-Title (headline)

-Summary/description

-Publication time

-Article link (URL)

-Automatically categorizes articles (e.g., Sports, Politics, Business, Technology, etc.)

-Provides an interactive Streamlit dashboard

Filtering options:

-Filter by news source

-Filter by category

-Keyword search across title and summary

Displays results in:

-Card-style headline view

-Table view (Pandas DataFrame)

-Allows exporting news results as a CSV file

-Ready for deployment on Streamlit Cloud

Technologies and Tools Used

Programming language:

-Python

Python libraries:

-Requests (fetching news feed data)

-BeautifulSoup / bs4 (parsing and extracting data)

-Pandas (data cleaning, structuring, table view)

-Streamlit (interactive interface and deployment)

Basic Flow / Methodology

Data Collection:

-Fetch news from reliable sources using RSS feeds

-Extract headline, summary, publication time, and link

Data Processing:

-Clean and structure the extracted content

-Store data in a Pandas DataFrame

-Categorize articles using keyword-based logic

User Interface:

-Build a Streamlit dashboard for users to:

-View top headlines and summaries

-Filter by source and category

-Search by keywords

-Click links to read full articles

-View data in both card and table formats

Deployment:

-Deploy the application on Streamlit Cloud for public access

-How to Run the Project Locally

-Install required libraries using the requirements file

-Run the Streamlit app from the project folder

-Open the local URL shown in the terminal (usually http://localhost:8501)

Project Structure

Main files:

-app.py (Streamlit application)

-requirements.txt (dependencies)

-README file (documentation)

Expected Outcome

-A working news aggregator that:

-Automatically fetches and displays up-to-date headlines

-Combines multiple sources into one interface

-Provides filtering and easy access to full articles

-Demonstrates practical Python skills in:

-Web data extraction

-Data processing and organization

-Interactive app development and deployment

Conclusion

Nepal News Now successfully combines data extraction, processing, and visualization into one application. By integrating web scraping techniques with an interactive Streamlit interface, the project shows how Python can be used to build a practical real-world system that helps users stay informed in an organized and efficient way.