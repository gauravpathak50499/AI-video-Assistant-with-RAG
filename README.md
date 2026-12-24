# AI-video-Assistant-with-RAG
ClipScribe is an AI-powered video assistant using Retrieval-Augmented Generation (RAG) to understand video content and answer user queries with relevant, context-aware responses.


# AI Video Assistant with RAG (AVAWR)

An AI-powered video processing and Retrieval-Augmented Generation (RAG) assistant that downloads YouTube videos or processes local media files, transcribes audio in **English and Hinglish**, stores timestamped embeddings in a local vector database, and lets you chat with, summarize, and extract insights from video content.

---

## Features

- **Audio Ingestion & Preprocessing:** Downloads audio from YouTube URLs using `yt-dlp` and converts/chunks media into 16 kHz mono WAV segments via `ffmpeg` for accurate transcription.
- **Speech-to-Text Transcription:** Transcribes English and Hinglish audio locally using Whisper (`base` model) via `core/transcriber.py`.
- **Semantic Vector Storage:** Chunks transcripts and persists embeddings locally in **ChromaDB** (`vector_db/`).
- **RAG Q&A Engine:** Retrieves relevant transcript chunks to answer questions accurately based on the video content.
- **Summarization & Insight Extraction:** Generates structured summaries and key takeaways through dedicated extractor and summarizer modules.
- **Local LLM Support:** Designed to run with **Ollama** (e.g., `qwen2.5:7b`) for free, local inference without paid API limits.
- **Web Interface & API:** Includes a FastAPI backend (`api.py`) paired with a lightweight frontend (`index.html`).

---

## Project Structure

```text
AI-video-Assistant-with-RAG/
├── core/
│   ├── extractor.py        # Key insight and structured data extraction
│   ├── rag_engine.py       # Retrieval-Augmented Generation query engine
│   ├── summarizer.py       # Video transcript summarization logic
│   ├── transcriber.py      # Whisper-based speech-to-text transcription
│   └── vector_store.py     # ChromaDB embedding & retrieval management
├── utils/
│   └── audio_processor.py  # yt-dlp downloading, WAV conversion, and chunking
├── api.py                  # FastAPI backend server
├── index.html              # Frontend web interface
├── main.py                 # CLI / pipeline entry point
├── Requirements.txt        # Python dependencies
├── .gitignore              # Excludes .env, venv, downloads, and vector_db
└── README.md
