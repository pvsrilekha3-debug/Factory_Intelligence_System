# Factory Intelligence System

A manufacturing knowledge assistant designed to help factory operators quickly retrieve Standard Operating Procedures (SOPs), troubleshooting instructions, and safety information from uploaded factory documents.

## Project Overview

In manufacturing environments, operators often need to search through large technical manuals to find instructions for machine alarms and equipment problems.

The Factory Intelligence System simplifies this process by allowing users to upload factory manuals in PDF format and ask questions about their contents.

The system extracts text from uploaded PDF documents, divides the extracted information into searchable chunks, and retrieves relevant information based on the user's query.

## Features

- Upload factory manuals and SOP documents in PDF format
- Search information from uploaded factory documents
- Factory knowledge assistant interface
- Retrieve information related to alarm codes
- Find troubleshooting and operating procedures
- Delete uploaded documents
- Dashboard showing uploaded document information
- Modern manufacturing dashboard interface

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- PyPDF
- JSON-based local storage

## Project Structure

```
Factory_Intelligence_System/
│
├── app.py
├── requirements.txt
├── create_manual.py
├── Boiler_and_Thermal_Systems_SOP.pdf
│
├── utils/
│   ├── pdf_reader.py
│   ├── text_chunker.py
│   └── search_engine.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
├── chunks/
└── extracted_text/
```

## How It Works

1. The user uploads a factory manual in PDF format.
2. The system extracts the text from the PDF.
3. The extracted text is divided into smaller chunks.
4. The chunks are stored locally in JSON files.
5. The user enters a question through the web interface.
6. The search engine analyzes the query and finds relevant information from the indexed document chunks.
7. The retrieved information is displayed through the Factory Intelligence System interface.

## How to Run the Project

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Open the project directory

```bash
cd Factory_Intelligence_System
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

On macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 5. Install the required packages

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open the application

Open the local address displayed in the terminal, usually:

```
http://127.0.0.1:5000
```

## Example Questions

After uploading the included factory SOP document, users can ask questions such as:

- What is alarm code E-402?
- What should an operator do when the core temperature exceeds 180 degrees?
- What should I do during an E-402 thermal spike?
- What is ERR-901?
- How should a mechanical axis misalignment be handled?

## Sample Use Case

If a factory machine reports the alarm code **E-402**, an operator can enter the alarm code into the Factory Intelligence System. The application searches the uploaded factory documentation and retrieves the relevant operating procedure and safety instructions.

## Current Implementation

This project currently uses local file and JSON-based storage for document processing and retrieval. The search functionality uses text-based keyword matching.

No external Large Language Model (LLM) API or vector database is currently used.

## Future Scope

Future versions can include:

- Semantic search using text embeddings
- Vector database integration
- Real-time machine alarm integration
- Incident history tracking
- Role-based authentication
- Integration with industrial IoT systems
- LLM-powered response generation

## Author

**P. V. Srilekha**

B.Tech Computer Science and Engineering
