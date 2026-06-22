# 📄 PDF QA Agent

An AI-powered PDF Question Answering application that allows users to upload a PDF, extract its content, and ask natural language questions about the document. The application uses semantic text chunking, fuzzy search, and a Large Language Model (LLM) to generate accurate answers from the PDF content.

## 🚀 Features

* Upload and read PDF documents
* Extract text from PDFs automatically
* Split large documents into manageable chunks
* Perform fuzzy search to find relevant content
* Ask questions in natural language
* Generate AI-powered answers using Groq LLM
* Modular and beginner-friendly project structure

## 🛠️ Tech Stack

* Python
* Groq API
* PyPDF
* FuzzyWuzzy
* Python-dotenv

## 📂 Project Structure

pdf-qa-agent/
│
├── core/
│ ├── chunker.py
│ ├── fuzzy_search.py
│ └── llm.py
│
├── data/
│ └── sample.pdf
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Bhakti-D-Jadhav/pdf_qa_agent.git
cd pdf_qa_agent
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Mac/Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## ▶️ Run the Project

```bash
python main.py
```

## 📝 How It Works

1. Load the PDF document.
2. Extract text from the PDF.
3. Split text into smaller chunks.
4. Search relevant chunks based on the user's question.
5. Send the context and question to the Groq LLM.
6. Display the generated answer.

## 🎯 Example Questions

* What is Artificial Intelligence?
* Summarize Chapter 1.
* What are the applications mentioned in the document?
* Explain the conclusion of the PDF.

## 🔮 Future Improvements

* Streamlit Web Interface
* Semantic Search using Embeddings
* Vector Database Integration
* Chat History Support
* Multiple PDF Uploads
* PDF Highlighting and Citations

## 👩‍💻 Author

**Bhakti Jadhav**

If you found this project useful, feel free to ⭐ the repository.
