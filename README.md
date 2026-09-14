# RAG-Based Voice Query

A Retrieval-Augmented Generation (RAG) based question-answering system that retrieves relevant information from a knowledge document and uses an LLM to generate answers based on the retrieved context.

## Overview

This project demonstrates a simple RAG pipeline for building a domain-specific AI assistant.

The system:

1. Reads information from a PDF knowledge source.
2. Splits the extracted text into overlapping chunks.
3. Converts the chunks into vector embeddings.
4. Stores the embeddings in a vector database.
5. Converts the user's question into an embedding.
6. Retrieves relevant chunks based on similarity.
7. Sends the retrieved context to an LLM.
8. Generates an answer using only the available context.
9. Stores the conversation history using SQLite.

## Architecture

```text
PDF Knowledge Base
       |
       v
   PDF Reader
       |
       v
 Text Extraction
       |
       v
 Text Chunking
       |
       v
 Sentence Transformer
   Embeddings
       |
       v
   Vector Store
       |
       |              User Question
       |                    |
       |                    v
       |             Question Embedding
       |                    |
       +----------> Similarity Search
                            |
                            v
                    Relevant Context
                            |
                            v
                     LLM (Groq)
                            |
                            v
                         Answer
                            |
                            v
                    SQLite Chat History

Key Features
PDF-based knowledge retrieval
Overlapping text chunking
Semantic embeddings using Sentence Transformers
Vector similarity search
Retrieval-Augmented Generation (RAG)
Context-grounded responses
Conversation history
Session-based chat history
SQLite persistence
Environment variable support for API keys
Technologies Used
Python
PyPDF - PDF text extraction
Sentence Transformers - text embeddings
NumPy - numerical operations
Groq API - LLM-based response generation
Llama 3.3 70B - language model
SQLite - conversation history
python-dotenv - environment variable management
Project Structure
RAG-_BASED_VOICE_QUERY/
│
├── dataprocessor.py       # Main RAG pipeline and question answering
├── pdfreader.py           # Extracts text from PDF files
├── chunker.py             # Splits text into overlapping chunks
├── embedded.py            # Generates vector embeddings
├── chathistory.py         # Stores and retrieves chat history
├── checkdb.py             # Database checking utility
├── requirements.txt       # Python dependencies
│
├── resources/
│   └── ulavi_datast.pdf   # Knowledge source
│
└── README.md
How the RAG Pipeline Works
1. Document Processing

The PDF is read and its text is extracted using PyPDF.

The extracted pages are then combined and divided into smaller chunks.

2. Text Chunking

The project uses overlapping chunks to reduce the possibility of losing important information between chunk boundaries.

Default configuration:

Chunk size: 900 characters
Overlap: 150 characters
3. Embedding Generation

Each text chunk is converted into a numerical vector using:

sentence-transformers/all-MiniLM-L6-v2

These embeddings allow the system to compare the semantic similarity between the user's question and the stored knowledge.

4. Retrieval

When a user asks a question, the question is also converted into an embedding.

The vector store searches for the most relevant chunks.

5. Answer Generation

The retrieved chunks are provided as context to the LLM.

The system prompt instructs the model to answer only using the provided context. If the required information is not available, the assistant is instructed to respond that it does not have the information.

This helps reduce unsupported answers.

6. Conversation History

The application creates a unique session ID for each conversation.

User questions and generated answers are stored in SQLite so that previous messages can be included when generating the next response.

Installation

Clone the repository:

git clone https://github.com/divyadharshiniv945/RAG-_BASED_VOICE_QUERY.git

cd RAG-_BASED_VOICE_QUERY

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install the dependencies:

pip install -r requirements.txt
Environment Variables

Create a .env file in the project directory:

GROQ_API_KEY=your_groq_api_key

Do not commit your API key to GitHub.

Running the Project

Run the main application:

python dataprocessor.py

The application processes the knowledge document and starts an interactive question-answering session.

Type:

exit

to end the conversation.

Type:

clear

to clear the current conversation history.

Example
Ask something: What services does Ulavi Tech provide?

Answer: [Response generated from the retrieved knowledge context]
What I Learned

Through this project, I worked with:

Retrieval-Augmented Generation
Document processing
Text chunking strategies
Semantic embeddings
Vector similarity search
LLM integration
Prompt design
Conversation memory
SQLite databases
Python modular programming
Environment variable management
Future Improvements
Add a dedicated voice input pipeline
Add speech-to-text processing
Add text-to-speech responses
Improve retrieval and ranking
Add metadata filtering
Add a web-based user interface
Add evaluation metrics for retrieval and answer quality
Improve error handling and configuration management
Author

Divyadharshini V

GitHub:
https://github.com/divyadharshiniv945


### One important thing

Your repository is named **RAG-Based Voice Query**, but from the code I inspected, the current implementation is primarily a **text-based RAG chatbot**; the main loop takes questions with `input()` and returns text answers. 

That's why I put **voice input under “Future Improvements”** instead of falsely claiming that voice functionality is already implemented. For an evaluator/recruiter, that's actually better: **accurate README > exaggerated README**.

Also, your current `requirements.txt` includes several packages that the shown main pipeline doesn't directly use, while `dataprocessor.py` imports `groq`; you should eventually clean that up so a fresh installation reliably runs. 

:contentReference[oaicite:5]{index=5}
