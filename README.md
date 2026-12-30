# Joseph AI – Personal AI Chatbot

**Joseph AI** is a personal AI chatbot built using Python, Flask, HTML, CSS, JavaScript, and the Groq API.

It provides an interactive chat experience where users can ask questions and receive AI-powered responses.

## Features

- AI-powered conversations using Groq
- Interactive and responsive chat interface
- Chat history during the session
- Clear chat functionality
- Mobile-friendly design
- Progressive Web App (PWA) support
- Offline access to the application interface

## Technologies Used

- Python
- Flask
- Groq API
- HTML5
- CSS3
- JavaScript
- Git and GitHub

## Project Structure

```text
Joseph-ai-chatbot/
│
├── static/
│   ├── icons/
│   │   ├── icon-192.png
│   │   └── icon-512.png
│   ├── manifest.json
│   ├── script.js
│   ├── style.css
│   └── sw.js
│
├── templates/
│   └── index.html
│
├── .gitignore
├── app.py
├── requirements.txt
└── test_groq.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/JOHNCHRISTHUDASU/Joseph-ai-chatbot.git
cd Joseph-ai-chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
FLASK_SECRET_KEY=your_secret_key
```

**Important:** Never upload your `.env` file or expose your API key.

### 4. Run the Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## API Provider

Joseph AI uses the Groq API for AI-powered responses.

Get your API key from: https://console.groq.com/keys

## Future Improvements

- User authentication
- Persistent chat history
- Multiple conversation management
- Improved chatbot interface
- Cloud deployment

## Author

**JOHNCHRISTHUDASU**

GitHub: https://github.com/JOHNCHRISTHUDASU

---

*Joseph AI – Your Personal Intelligent Assistant.*
