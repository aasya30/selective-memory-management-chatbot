# Selective Memory Management Chatbot

## Overview

Selective Memory Management Chatbot is a cognitive-inspired conversational AI system that selectively stores, retrieves, and forgets user information based on contextual importance. The project integrates local Large Language Models (LLMs) through Ollama to provide personalized and privacy-focused interactions.

## Features

- AI-powered conversational chatbot
- Selective memory retention
- Adaptive forgetting mechanism
- AI-based importance scoring (1–10)
- Persistent SQLite memory storage
- Memory deletion functionality
- Memory statistics dashboard
- Dark/Light theme support
- Interactive Streamlit UI
- 100% local AI execution

## Technologies Used

- Python
- Streamlit
- Ollama
- Phi-3
- SQLite

## Project Architecture

User → Streamlit UI → Chatbot Engine → AI Importance Scoring → Memory Manager → SQLite Database

## How to Run

### Clone Repository

git clone https://github.com/YOUR_USERNAME/selective-memory-management-chatbot.git

### Install Dependencies

pip install -r requirements.txt

### Start Ollama

ollama run phi3

### Run Application

streamlit run app.py

## Future Scope

- Vector databases
- Memory decay mechanisms
- Multi-user support
- Emotion-aware AI systems

## Screenshots

### Chat Interface

![Chat Interface](screenshots/chat_interface.png)

### Dark Mode

![Dark Mode](screenshots/dark_mode.png)

### Importance Scoring

![Importance Scoring](screenshots/importance_scoring.png)

## Author

Riya Shetty