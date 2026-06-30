# MindBridge-RAG — Chatbot

## Project Overview

MindBridge-RAG is a safety-aware AI chatbot developed to support students in improving their time management skills. The system provides guidance related to study planning, scheduling, productivity, procrastination, and academic stress management.

The project compares three different AI approaches:

- **S0**: Basic Large Language Model (LLM) chatbot without retrieval.
- **S1**: Retrieval-Augmented Generation (RAG) chatbot using a knowledge base.
- **S2**: Safety-Aware RAG chatbot that combines retrieval with risk detection and safety instructions.

## Features

- Student time management assistance.
- Retrieval of relevant knowledge from a custom corpus.
- Safety risk detection for stress, distress, crisis, medical, and out-of-scope cases.
- Comparison of responses from S0, S1, and S2 systems.
- Performance analysis and evaluation.

## Technologies Used

- Python
- Streamlit
- Groq API (Llama 3.3 70B Versatile)
- Sentence Transformers
- FAISS
- Pandas
- Matplotlib

## Project Structure

- `app.py` – Main Streamlit chatbot application.
- `rag.py` – Retrieval-Augmented Generation implementation.
- `safety.py` – Risk detection and safety handling.
- `data/corpus.txt` – Knowledge base corpus.
- `requirements.txt` – Required Python packages.

## Installation

Install the required packages:

```
pip install -r requirements.txt
```

Create a `.env` file in this folder and add your Groq API key:

```
GROQ_API_KEY=your_api_key_here
```

## Running the Application

Open this folder (`chatbot_app/`) in your editor, then run:

```
streamlit run app.py
```

## Team

**Group 05**

- M.Hassaan – Group Leader, Submission Coordinator, and built the chatbot
- Hashim – Source and Ethics Lead
- Tanveer – Corpus Writer
- Usama – Question Writer, Evaluator and Presenter
