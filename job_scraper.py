import requests
from bs4 import BeautifulSoup
import csv
from collections import Counter

# Step 1: Project Started
print("Job Scraper Project Started!")

# Step 2: Website URL
url = "https://realpython.github.io/fake-jobs/"
print("Website URL:", url)

# Step 3: Fetch Website Data
response = requests.get(url)
print("Status Code:", response.status_code)

# Step 4: Get HTML Content
html_content = response.text

# Step 5: Parse HTML
soup = BeautifulSoup(html_content, "html.parser")
print("Website Title:", soup.title.text)

# Step 6: Find All Job Cards
job_cards = soup.find_all("div", class_="card-content")
print("Total Job Cards:", len(job_cards))

# Step 7: Extract First Job Details
first_job = job_cards[0]

print("\nFirst Job Details:")

job_title = first_job.find("h2", class_="title").get_text(strip=True)
print("Job Title:", job_title)

company_name = first_job.find("h3", class_="subtitle").get_text(strip=True)
print("Company Name:", company_name)

location = first_job.find("p", class_="location").get_text(strip=True)
print("Location:", location)

job_link = first_job.find("a", string="Apply")["href"]
print("Job URL:", job_link)

# Step 8: Extract All Job Listings
jobs_data = []

for job in job_cards:

    title_tag = job.find("h2", class_="title")
    company_tag = job.find("h3", class_="subtitle")
    location_tag = job.find("p", class_="location")
    link_tag = job.find("a", string="Apply")
    date_tag = job.find("time")

    job_title = title_tag.get_text(strip=True) if title_tag else "Not Available"

    company_name = company_tag.get_text(strip=True) if company_tag else "Not Available"

    location = location_tag.get_text(strip=True) if location_tag else "Not Available"

    job_link = link_tag.get("href", "Not Available") if link_tag else "Not Available"

    job_date = date_tag.get_text(strip=True) if date_tag else "Not Available"

    jobs_data.append({
        "Job Title": job_title,
        "Company Name": company_name,
        "Location": location,
        "Job Date": job_date,
        "Job URL": job_link
    })

print("\nTotal Jobs Extracted:", len(jobs_data))

# Step 9: Export Data to CSV
with open("jobs_data.csv", "w", newline="", encoding="utf-8") as csvfile:

    fieldnames = ["Job Title", "Company Name", "Location", "Job Date", "Job URL"]

    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(jobs_data)

print("\nData successfully saved to jobs_data.csv!")

# Step 10: Verify CSV Data
print("\nFirst 5 Job Records:")

for job in jobs_data[:5]:
    print(job)

# Step 11: Basic Data Analysis
print("\n========== JOB DATA ANALYSIS ==========")

# Total Jobs
total_jobs = len(jobs_data)
print("Total Jobs:", total_jobs)

# Total Companies
total_companies = len(set(job["Company Name"] for job in jobs_data))
print("Total Companies:", total_companies)

# Total Locations
total_locations = len(set(job["Location"] for job in jobs_data))
print("Total Locations:", total_locations)

# Company-wise Job Count
company_counts = Counter(job["Company Name"] for job in jobs_data)

print("\nTop 5 Companies by Job Listings:")

for company, count in company_counts.most_common(5):
    print(company, ":", count)

# Location-wise Job Count
location_counts = Counter(job["Location"] for job in jobs_data)

print("\nTop 5 Locations by Job Listings:")

for location, count in location_counts.most_common(5):
    print(location, ":", count)

# Job Title-wise Analysis
title_counts = Counter(job["Job Title"] for job in jobs_data)

print("\nTop 5 Job Titles:")

for title, count in title_counts.most_common(5):
    print(title, ":", count)

# Step 12: Job Posting Date Analysis
date_counts = Counter(
    job["Job Date"] for job in jobs_data
    if job["Job Date"] != "Not Available"
)

print("\nTop 5 Job Posting Dates:")

for date, count in date_counts.most_common(5):
    print(date, ":", count)

print("\n========== PROJECT COMPLETED ==========")