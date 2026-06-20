# College FAQ Assistant

## Overview

The College FAQ Assistant is a chatbot developed using Python and Streamlit. It helps users obtain answers to frequently asked questions related to college services, admissions, attendance, hostel facilities, and administrative procedures.

## Features

* Interactive chatbot interface
* FAQ-based question answering
* TF-IDF vectorization
* Cosine similarity matching
* User-friendly web application

## Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn

## How It Works

1. User enters a question.
2. The question is converted into a TF-IDF vector.
3. Cosine similarity is calculated between the user's query and stored FAQ questions.
4. The most relevant answer is displayed.

## How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Start the application:
   streamlit run app.py

## Future Improvements

* Voice-based interaction
* Multi-language support
* Database integration
* AI-powered semantic search
