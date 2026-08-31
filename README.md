 Local RAG AI Assistant

A locally running **Retrieval-Augmented Generation (RAG)** system that allows a Large Language Model (LLM) to answer questions using information retrieved from a PDF knowledge base.

This project uses a **Probability and Statistics** document as its knowledge source and combines document retrieval with a locally running **Llama 3.2** model through **Ollama**.


📌 Project Overview

Large Language Models can generate answers from their pre-trained knowledge, but they may not know the contents of a specific document.

This project solves that problem using **Retrieval-Augmented Generation (RAG)**.

The PDF document is processed, divided into smaller chunks, converted into vector embeddings, and stored in a vector database.

When a user asks a question, the system searches the vector database for the most relevant information and provides that information to the local LLM as context.

The LLM then generates the final answer based on the retrieved context.


🧠 System Architecture


                 PDF Document
                      │
                      ▼
              Text Extraction
                      │
                      ▼
                Text Chunking
                      │
                      ▼
            Sentence Transformer
                      │
                      ▼
             Vector Embeddings
                      │
                      ▼
                  ChromaDB
                      │
                      │
                User Question
                      │
                      ▼
             Question Embedding
                      │
                      ▼
              Semantic Search
                      │
                      ▼
          Relevant Document Chunks
                      │
                      ▼
             Context + Question
                      │
                      ▼
             Ollama / Llama 3.2
                      │
                      ▼
                Final Answer


## 🛠️ Technologies Used

| Technology            | Purpose                           |
| --------------------- | --------------------------------- |
| Python                | Core programming language         |
| PyPDF                 | PDF text extraction               |
| Sentence Transformers | Text embeddings                   |
| ChromaDB              | Vector database                   |
| Ollama                | Local LLM runtime                 |
| Llama 3.2             | Language model                    |
| Modelfile             | Custom Ollama model configuration |


📁 Project Structure


local-rag/
│
├── docs/
│   └── probability_statistics.pdf
│
├── db/
│
├── ingest.py
├── query.py
├── Modelfile
├── requirements.txt
├── README.md
├── .gitignore
└── venv/


👨‍💻 Author - Raghul
AI/ML Enthusiast | Generative AI | RAG | Local LLMs | Python


```
```
