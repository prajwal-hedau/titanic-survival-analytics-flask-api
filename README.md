# Titanic Survival Analysis & web API Project
 
An end-to-end data analytics and backend project that clean titanic dataset,
engineering feature generates visualizations, and server summary data through
a Flask REST API validated with Postman.

## Table  of Contents:
1. [Project Overview]
2. [Tech Stack]
3. [How It Works]
4. [Project Structure]
5. [Getting and started & Installation]
6. [API Endpoints]
7. [Postman Testing]

## Project Overview:
This project demonstrates a complete data analysis workflow. loading raw Titanic data, handling missing 
values, engineering family_size, exploring survival and exposing results through a simple Flask web API.

## Key highlights:
-- **Data cleaning: Filled missing age values using median values and removed duplicates.
-- **Feature Engineering: Added 'Family_size' column and check how family size affected survival. 
-- **API Development: Built a Flask API to serve data summaries and passengers records.
-- **API Testing: Tested all endpoints in Postman.

requirements.txt:
-- **Data Analysis:** Python (pandas, Numpy)
-- ** Visualization:** Matplotlib, Seaborn
-- **Backend:** Flask
__ **API Testing:** Postman

How It Works:
1. **Data load:** Read 'titanic.csv' into a pandas DataFrame.
2. **Cleaning:** Remove duplicates and handle missing values.
3. **API:** Serves the clean data in JSON format using Flask.
4. **Testing:** Verify the API using Postman test code.

## Project Structure:
Titanic_analysis_project/
|---app.py
|---titanic.csv
|---cleaned_titanic.csv
|---age_distribution.png
|---correlation_heatmap.png
|---family_size_survival.png
|---requirements.txt
|___README.md

## Getting started & Installation
To run this project on your computer follow these simple steps
1. Create or download the project folder.
2. Install the required libraries.
   pip install -r requirements.txt
   python app.py

The server will start locally : 'http://127.0.0.1:5000'

## API Endpoints

| Method & Endpoint | Description |
| :--- | :--- |
| `GET /api/health` | Checks if the dataset is working |
| `GET /api/summary` | Returns total passengers and overall survival rate |
| `GET /api/insights` | Shows survival insights grouped by gender and class |
| `GET /api/passengers` | Filters passenger records |

## Postman Testing
-- Open the postman and test the endpoints.
-- Varify the server return '200 OK' status and valid data.













