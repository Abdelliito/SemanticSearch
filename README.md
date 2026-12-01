# University FAQ Semantic Search

A beginner-friendly semantic search system built using Python, Sentence Transformers, and ChromaDB.

## Project Description

This project demonstrates how text can be converted into numerical embeddings, stored in a vector database, and searched using semantic similarity.

The system contains 8 fictional university FAQs. Users can enter natural-language questions and retrieve relevant FAQs, even when their wording differs from the stored questions.

## Technologies Used

- Python
- Sentence Transformers
- ChromaDB

## Features

- Generates embeddings for university FAQ questions.
- Stores embeddings, original text, and metadata in ChromaDB.
- Performs semantic similarity search.
- Retrieves the most relevant FAQs for user queries.

## How to Run

1. Clone the repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Run the program:

   `python main.py`

4. Enter a question when prompted.

The embedding model will be downloaded automatically the first time it is used.

## Learning Outcomes

- Understanding text embeddings.
- Learning how vector databases store information.
- Understanding semantic search.
- Building a basic vector search application.