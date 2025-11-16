Student Test Scores Data Processing & Visualization:

Task Overview:
In this Task, processes and visualizes students test scores. It fetches data from an API, calculates average scores and display the result using interactive bar charts in streamlit. The task is built using a FastAPI backend for data handling and a Streamlit frontend for visualization.

Task working overview:

Streamlit dasboard --> GET Request from FastAPI--> Go to FastAPI -->  GET Response from FastAPI --> delivered to Streamlit dashboard

Problem Statement:
Given a dataset containing information about students' scores in subjects like Math, Science, and English:
1. Fetch data from an API endpoint
2. Process the data to calculate subjectwise and overall average scores
3. Visualize the results using bar charts for better understanding

Project Structure

Task2/
│
├── backend/
│   ├── main.py               
│   ├── schemas.py             
│   └── data_store.py  
|     
│
├── frontend/
│   ├── app.py                
│   └── utils.py              
│        
│
├── requirements.txt          
└── README.md                 

Note:
Initially, I tried with the basic level using the flask, But it is not much optimized way to get the production level code. So I tried the FASTAPI method, thats help me to learn better.