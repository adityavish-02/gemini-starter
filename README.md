# Gemini API Starter

A simple Python project to learn the fundamentals of the Gemini API using the official Google GenAI SDK.

## Concepts Covered

### 1. Text Generation
Send text prompts to Gemini and receive AI-generated responses using `generate_content()`.

### 2. Chatbot
Build an interactive terminal-based chatbot that maintains conversation history using `client.chats.create()`.

### 3. Multimodal File Upload
Upload images, PDFs and audio files using `client.files.upload()` and analyze their content.

### 4. Inline Data
Read files as binary data and send them directly to Gemini using `types.Part.from_bytes()` with the appropriate MIME type.

## Installation

pip install google-genai

## API Key Setup (PowerShell)

$env:GEMINI_API_KEY = "your_api_key"

## Technologies Used

- Python
- Google GenAI SDK
- Gemini API