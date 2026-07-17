# Jarvis - AI Voice Assistant

A Python-based voice assistant that listens for a wake word ("Jarvis"), understands spoken commands, and responds using text-to-speech. It can open websites, play music, fetch live news, and answer general questions using an LLM (via the Groq API).

## Features
- Wake word detection - Activates when it hears "Jarvis"
- Voice commands - Open YouTube, Google, Instagram, or Spotify by voice
- Music player - Play predefined songs from a local music library
- Live news - Fetches and reads out the top 5 headlines using NewsAPI
- AI Q&A - Falls back to an LLM (Llama 3.1 via Groq) for general questions
- Text-to-speech - Speaks all responses back using pyttsx3

## Tech Stack
- Speech recognition: SpeechRecognition (Google Speech API)
- Text-to-speech: pyttsx3
- AI / LLM: Groq API (Llama 3.1 / 3.3)
- News: NewsAPI
- Web automation: webbrowser
- Config: python-dotenv

## Setup
1. Clone the repo
2. Create a virtual environment: python -m venv .venv
3. Activate it: .venv\Scripts\Activate.ps1
4. Install dependencies: pip install -r requirements.txt
5. Copy .env.example to .env and add your GROQ_API_KEY and NEWS_API_KEY
6. Run: python main.py

## Author
Saurabh Pandey
GitHub: https://github.com/SaurabhPandey77-git
LinkedIn: https://linkedin.com/in/saurabh-pandey-91s
