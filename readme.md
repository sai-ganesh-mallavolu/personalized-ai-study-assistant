# Personalized Study Assistant

A document-based AI study assistant that lets students upload PDF or DOCX study material and generate grounded answers, summaries, MCQs, flashcards, and a 5-day study plan.

This project uses a Hybrid Retrieval-Augmented Generation (RAG) pipeline. Uploaded documents are split into chunks and indexed using both FAISS semantic embeddings and BM25 keyword search. When a question is asked, the most relevant chunks are merged using Reciprocal Rank Fusion (RRF) and passed to a Groq-hosted language model to generate an answer with chunk citations.

## Overview

Going through long syllabi, lecture notes, or textbook chapters before exams takes a lot of time.

This project provides a simple web interface where you can upload a PDF or DOCX file, ask specific questions from it, and automatically get structured study materials like a summary, practice quiz, flashcards, and a day-by-day study plan.

The main goal of this project is to build an end-to-end RAG application that goes beyond basic Q&A, while fixing common real-world retrieval issues like missed exact keywords and hallucinations.

## Features

- Upload PDF and DOCX study materials
- Extract text from uploaded documents
- Split documents into overlapping chunks with chunk IDs
- Hybrid retrieval combining FAISS vector search and BM25 keyword search
- Reciprocal Rank Fusion (RRF) to rank retrieved chunks
- Grounded Q&A with chunk citations using the Groq API
- Automated document summary generation
- Multiple-choice quiz (MCQ) generation with answers and explanations
- Flashcard generation for quick revision
- Personalized 5-day study plan based on the uploaded material
- Clean tabbed web interface with Markdown table and code rendering
- Environment variable support for API credentials

## How It Works

The application follows a Hybrid RAG pipeline:

```text
User uploads PDF / DOCX
        ↓
Text extraction
        ↓
Document chunking (with chunk IDs)
        ↓
FAISS vector indexing + BM25 tokenization
        ↓
User asks a question
        ↓
Hybrid Search (FAISS + BM25 merged with RRF)
        ↓
Relevant document chunks
        ↓
Groq LLM
        ↓
Grounded answer (with citations) + Summary, Quiz, Flashcards, Study Plan
```

## Tech Stack

### Frontend
- HTML
- CSS
- JavaScript
- Marked.js (for rendering Markdown tables, headings, and code blocks)

### Backend
- Python
- Flask
- Werkzeug

### RAG and NLP
- LangChain
- FAISS (`faiss-cpu`)
- HuggingFace Embeddings (`sentence-transformers/all-MiniLM-L6-v2`)
- BM25 (`rank-bm25`)
- Reciprocal Rank Fusion (RRF)

### Document Processing
- PyPDF / PyPDF2
- python-docx

### LLM
- Groq API (`langchain-groq`)

### Environment Management
- python-dotenv

## Project Structure

```text
Personalized Study Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── utils/
│   ├── pdf_reader.py
│   ├── docx_reader.py
│   ├── vector_store.py
│   ├── rag_chat.py
│   ├── summary_generator.py
│   ├── quiz_generator.py
│   ├── flashcard_generator.py
│   └── study_plan.py
│
├── uploads/
└── faiss_index/
```

## Getting Started

### Prerequisites

Make sure you have the following installed:
- Python 3.x
- Git
- A Groq API key

### Setup

Clone the repository and navigate into the project folder:

```bash
git clone https://github.com/sai-ganesh-mallavolu/personalized-ai-study-assistant.git
cd "Personalized Study Assistant"
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the root directory (you can copy `.env.example`):

```env
GROQ_API_KEY=your_groq_api_key
```

Do not commit the `.env` file to GitHub.

### Run the Application

Run the Flask server from the root directory:

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

## Using the Application

1. Open the application in your browser.
2. Select a PDF or DOCX file containing your notes or syllabus.
3. Enter a question related to the uploaded document.
4. Click **Generate Study Kit**.
5. Wait while the document is indexed and the LLM generates the outputs.
6. Switch between the **Answer**, **Summary**, **Quiz**, **Flashcards**, and **Study Plan** tabs to view the results.

## Example

Suppose you upload a B.Tech Java syllabus PDF and ask:

> What topics are covered in Unit I?

The system runs hybrid search over the document chunks, retrieves the relevant section, and generates an answer citing the chunk number (for example, `[Chunk 1]`).

If the asked topic is not present in the uploaded document, the assistant clearly states that it is not covered in the uploaded document instead of guessing.

## RAG Implementation

### Document Processing

When a PDF or DOCX file is uploaded, the backend extracts its text using `pdf_reader.py` or `docx_reader.py`. The text is then split into 700-character chunks with a 150-character overlap using `RecursiveCharacterTextSplitter`, and each chunk is tagged with a `chunk_id`.

### Retrieval

This project uses Hybrid Search instead of pure vector search:
- **Semantic Search (FAISS):** Converts chunks into embeddings using `sentence-transformers/all-MiniLM-L6-v2` to capture meaning and context.
- **Keyword Search (BM25):** Matches exact terms like `Unit I`, `CO3`, or specific technical keywords that pure semantic search can sometimes miss.
- **Reciprocal Rank Fusion (RRF):** Combines the rankings from both FAISS and BM25 to pick the top relevant chunks.

### Generation

The top retrieved chunks are passed as context to the Groq language model (`openai/gpt-oss-20b`) with a low temperature (`0.1`) and a strict system prompt so the answer stays grounded in the uploaded notes. Separate utility modules handle the summary, MCQ quiz, flashcards, and 5-day study plan.

## Why Hybrid RAG?

Using only vector search works well for general concepts, but it can occasionally miss exact headings or short labels (like searching for "Unit I" in a syllabus that mentions "Unit II, III, IV" with similar wording). Combining BM25 keyword matching with FAISS semantic search improves retrieval accuracy for both exact terms and conceptual questions.

## Current Limitations

The current version is a working local implementation with a few known limitations:
- One uploaded document is active at a time; uploading a new file overwrites the local FAISS index.
- Every form submission runs all 5 LLM tasks (Answer, Summary, Quiz, Flashcards, Study Plan) together, which increases wait time.
- Asking a follow-up question currently requires submitting the form again instead of chatting in a persistent session.
- Very large documents are trimmed before generating summaries and study plans to stay within token limits.
- Scanned PDFs without extractable text are not supported yet.
- No user authentication or persistent chat history.

## Future Improvements

Planned updates for the next versions:
- Separate endpoints so users can upload a document once and ask unlimited follow-up questions
- Per-session index isolation for multi-user support
- Structured JSON outputs for interactive quizzes and flip-able flashcards
- Page-number metadata citations alongside chunk IDs
- OCR support for scanned PDFs
- Lightweight API-based embeddings for low-memory cloud deployment on Render

## What I Learned

Building this project helped me understand how to move from a basic RAG prototype to a more reliable AI application. Through this project, I worked with:
- PDF and DOCX text extraction
- Overlapping text chunking and metadata tagging
- FAISS vector indexing and HuggingFace embeddings
- Hybrid search using BM25 and Reciprocal Rank Fusion (RRF)
- Prompt engineering and hallucination guardrails
- Integrating Groq LLMs with LangChain
- Caching embedding models at server startup to avoid reload latency
- Flask routing, Jinja templates, and Markdown rendering on the frontend
- Environment management, Git, and GitHub workflows

## Project Status

The current version is a working local implementation of a Personalized AI Study Assistant. Document ingestion, hybrid RAG retrieval, grounded Q&A, summary, quiz, flashcard, and study plan generation are all implemented and functional.

## Author

Mallavolu Sai Ganesh  
Email: mallavolusaiganesh@gmail.com