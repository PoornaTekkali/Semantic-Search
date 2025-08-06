# SEMANTICSEARCH
README FILE

*Project Description*

Using Streamlit as a user interface and Qdrant as a vector database, this project implements a semantic search engine. 
It's made up of several Python files that perform different tasks, from creating and cleaning the database, to inserting the text, 
and finally building a search function.
---------------------------------------------------------------------------------------------------
*System Requirements*

Windows 
Python 3.x(https://www.python.org/downloads/)

macOS
Python 3.x(https://www.python.org/downloads/)

Python Version -- Python 3.12.2

Visual Studio code
To run this project using Visual Studio download and install the application using given link - "https://code.visualstudio.com/Download"
Run all 3 py files individually to generate the output files in this VisualStudio 

---------------------------------------------------------------------------------------------------
*File Structure*

•create_dataset.py: Download the Kaggle dataset and prepare it for further processing
•clean_data.py: We will clean the dataset by selecting relevant columns and concatenating them.
•embed_and_store_data.py: Embeds the cleaned text using a chosen sentence embedding model and stores the embeddings in a vector database (Qdrant).
•search.py: Implements a Streamlit app that takes user input, embeds it, searches the vector database for similar entries, and displays the results.


--------------------------------------------------------------------------------------------------
*Installation instructions*

Install Python 
Libraries used:
	1. Pandas  
	2. Kaggle
    3.Streamlit
    4.Qdrant 


These are the standard libraries and we do not need to install them explicitly, if Python is already installed.


-------------------------------------------------------------------------------------------------		
*Usage Guidelines*

•Setup: We need to install all the requirements that are needed from requirements.txt and then start running files.
•Creating Dataset: Run create_dataset.py to download the dataset from Kaggle and prepare it for cleaning.
•Cleaning Data: Run clean_data.py which cleans our dataset.
•Start Docker container using Qdrant services.
•Embedding and Storing Data: Run embed_and_store_data.py to embed the cleaned text and store the embeddings in Qdrant.
•Launching the Search App: To start the Streamlit app, run search.py.And we will paste the arguments in chrome and we will be able to input queries, and the application will find appropriate data in a database.


----------------------------------------------------------------------------------------------------








