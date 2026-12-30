# RAG AI Teaching Assistant

A Python-based Retrieval-Augmented Generation (RAG) application that answers questions using the content of educational video lectures.

## 🎥 Project Demo

[Watch Project Demo](https://github.com/user-attachments/assets/2e7f16a5-b5c9-4330-a79e-b6a67f1ea511)

## 📸 Screenshots

### 1. Asking a Question

![Question Ask](assets/Question_ask.png)

### 2. Output 1
![Output 1](assets/Output_1.png)

### 3. Output 2
![Output 2](assets/Outpur_2.png)

## 📌 About the Project

The RAG AI Teaching Assistant converts educational video lectures into a searchable knowledge base and answers questions based on their content.

It uses OpenAI Whisper large-v2 to transcribe Hindi audio into English text and organizes the transcripts into timestamped JSON chunks.

The system generates text embeddings using BGE-M3 through Ollama and stores them in ChromaDB, a persistent vector database.

When a user asks a question, the application generates a query embedding and retrieves the top 5 relevant transcript chunks using dense semantic search. Finally, Llama 3.2 generates a contextual answer using the retrieved information, including relevant video titles and timestamps.

## ✨ Features

- Video-to-audio conversion using FFmpeg.
- Speech transcription using Whisper (large-v2).
- Hindi-to-English transcription and translation.
- Transcript preprocessing and chunk merging.
- Text embedding generation using BGE-M3.
- Persistent vector storage using ChromaDB.
- Dense semantic search to retrieve relevant transcript chunks.
- Context-based answer generation using Llama 3.2.
- Relevant video titles and timestamps in answers.

## 🛠️ Technologies Used

- Python
- OpenAI Whisper(large-v2)
- Ollama
- BGE-M3 Embeddings
- Llama 3.2
- ChromaDB
- FFmpeg
- JSON

## 🔍 RAG Pipeline

1. **Audio Extraction:** Converts educational videos into audio files using FFmpeg.
2. **Transcription:** Uses Whisper large-v2 to transcribe and translate Hindi lectures into English.
3. **Chunking:** Organizes transcripts into structured JSON chunks with video titles and timestamps.
4. **Embedding Generation:** Generates vector embeddings using BGE-M3 through Ollama.
5. **Vector Storage:** Stores embeddings, transcript text, and metadata in ChromaDB.
6. **Retrieval:** Converts the user's query into an embedding and retrieves the top 5 relevant chunks using dense semantic search.
7. **Answer Generation:** Uses Llama 3.2 to generate answers based on the retrieved context.

## 📂 Project Structure

```text
RAG-AI-Teaching-Assistant/
├── assets/
│   ├── Question_ask.png
│   ├── Output_1.png
│   ├── Outpur_2.png
│   └── RAG_demo.mp4
├── Videos/
├── Audios/
├── jsons/
├── newjsons/
├── chroma_db/
├── audios_to_json.py
├── videos_to_audios.py
├── preprocess_json.py
├── merge_chunks.py
├── process_incoming.py
├── prompt.txt
├── response.txt
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/avi-11-2002/RAG-AI-Teaching-Assistant.git
cd RAG-AI-Teaching-Assistant
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
```

On Windows (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Install **FFmpeg** separately and ensure it is added to your system PATH.

### 4. Install Ollama and Download Models

Install [Ollama](https://ollama.com/), then download the required models:

```bash
ollama pull bge-m3
ollama pull llama3.2
```

Make sure the Ollama service is running before executing the project.

### 5. Prepare Video Transcripts

Place your educational video files inside the `Videos/` directory.

Run the following scripts in order:

**Extract audio from videos:**

```bash
python videos_to_audios.py
```

**Transcribe and translate audio into English:**

```bash
python audios_to_json.py
```

**Preprocess and merge transcript chunks:**

```bash
python merge_chunks.py
```

### 6. Generate and Store Embeddings

```bash
python preprocess_json.py
```

This generates text embeddings using BGE-M3 and stores the transcript data and metadata in ChromaDB.

**Note:** Run this script whenever you add or update transcript data. ChromaDB uses persistent local storage, so you do not need to regenerate embeddings every time you run the assistant.

### 7. Run the AI Teaching Assistant

```bash
python process_incoming.py
```

Enter your question when prompted. The application retrieves the top 5 relevant transcript chunks and generates a contextual answer using Llama 3.2, along with relevant video titles and timestamps.

## 🎯 Learning Outcomes

- Understanding Retrieval-Augmented Generation (RAG).
- Working with speech transcription and text preprocessing.
- Generating and managing text embeddings.
- Implementing semantic search using vector databases.
- Generating contextual answers using Llama 3.2
- Building an end-to-end AI-powered question-answering application.

## 👨‍💻 Author

[Avinash](https://github.com/avi-11-2002)