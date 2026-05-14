# AI Audio Customer Support Agent

This project is an end-to-end AI-powered customer support system that can handle both text and audio queries.  
The application converts user speech into text, retrieves relevant support information using RAG (Retrieval-Augmented Generation), generates a contextual response using an LLM, and converts the response back into speech.

The system was built using FastAPI, Streamlit, Whisper, Groq LLM, ChromaDB, and Edge-TTS.

---

## Project Objective

The goal of this project is to implement a complete:

STT → LLM → TTS

pipeline without using any high-level conversational AI frameworks.

The application supports:
- Text-based customer support
- Audio-based customer support
- Retrieval-Augmented Generation (RAG)
- Real-time AI responses

---

## Working Flow

### Text Chat Flow

1. User enters a query in the Streamlit interface
2. Query is sent to the FastAPI backend
3. ChromaDB retrieves relevant customer support documents
4. Retrieved context is passed to the Groq LLM
5. LLM generates a contextual response
6. Response is displayed in the frontend

Flow:

```text
User Query
   ↓
ChromaDB Retrieval
   ↓
Groq LLM
   ↓
Generated Response