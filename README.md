# 🤖 Maya Companion AI

A modern **AI-powered companion web application** built with **Python and Django**, designed to provide an interactive conversational experience using **Google Gemini AI**.

Maya allows users to have AI-powered conversations, maintain multiple conversations, and interact with responses through a clean and responsive chat interface.

## 🚀 Project Status

**Currently under active development.**

The core AI chat system and multi-conversation functionality have been implemented, with additional features and UI improvements planned for future development.

### ✅ Completed

* Initial Django project setup
* Django authentication system
* User login and authentication flow
* Protected chat access
* Google Gemini AI API integration
* Real-time AI-generated responses
* Multi-conversation chat system
* Conversation creation and management
* Conversation memory
* Persistent chat history
* AI response Markdown rendering
* Typing indicator for AI responses
* Maya chat interface
* Dashboard system
* Chat access control
* Conversation-based AI interaction
* Responsive web interface
* Git and GitHub version control

### ⏳ Planned Features

* Enhanced Maya personality and response behavior
* Improved conversation memory
* User profile management
* Custom AI companion settings
* Conversation search
* Conversation deletion and archiving
* Improved mobile UI
* Voice input and voice responses
* Image understanding
* File/document interaction
* AI-generated conversation summaries
* Advanced personalization
* Improved error handling
* Production deployment
* Final UI/UX improvements

## 🧠 AI Features

Maya is designed as an interactive AI companion rather than a simple question-and-answer system.

### 💬 Conversational AI

Users can communicate with Maya through a dedicated chat interface powered by the **Google Gemini API**.

### 🧠 Conversation Memory

Maya maintains conversation context so that interactions can continue naturally instead of treating every message as an isolated request.

### 🗂️ Multiple Conversations

Users can create and manage multiple conversations, allowing different topics or discussions to be kept separately.

### ✍️ Markdown AI Responses

AI-generated responses support Markdown formatting, making longer responses easier to read.

### ⌨️ Typing Indicator

A typing indicator provides visual feedback while Maya is generating a response.

## 🛠️ Technologies

* **Python**
* **Django**
* **Google Gemini API**
* **HTML5**
* **CSS3**
* **JavaScript**
* **SQLite / Django Database**
* **Bootstrap**
* **Git**
* **GitHub**

## 🔐 Authentication

Maya Companion AI uses Django's authentication system to provide protected access to the chat functionality.

Unauthenticated users attempting to access the chat are redirected to the login page.

This provides a foundation for user-specific conversations and personalized AI interactions.

## 👤 User Experience

The application is designed around a simple conversational workflow:

```text
User
  │
  ▼
Login
  │
  ▼
Dashboard
  │
  ▼
Create / Select Conversation
  │
  ▼
Maya Chat Interface
  │
  ▼
Send Message
  │
  ▼
Gemini AI
  │
  ▼
AI Response
  │
  ▼
Conversation Memory
```

## 📂 Project Structure

```text
Maya_Companion_AI/
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── chat/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── dashboard/
│   ├── templates/
│   ├── urls.py
│   ├── views.py
│   └── ...
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
├── templates/
├── manage.py
├── requirements.txt
└── ...
```

> The project structure may change as development continues.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/jobinjose000/Maya-Companion-AI.git
```

### 2. Navigate into the project

```bash
cd Maya-Companion-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key and other sensitive configuration.

Example:

```env
GEMINI_API_KEY=your_api_key_here
SECRET_KEY=your_django_secret_key
DEBUG=True
```

### 7. Apply migrations

```bash
python manage.py migrate
```

### 8. Create a superuser

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

## 🔑 Gemini AI API

Maya Companion AI uses the **Google Gemini API** to generate AI responses.

You will need your own Gemini API key to run the AI functionality locally.

The API key should be stored securely using environment variables rather than directly inside the Django source code.

## 🖥️ Application Flow

### 🏠 Home

The public landing page introduces Maya Companion AI and provides access to the application.

### 🔐 Authentication

Users can log in before accessing protected application features.

### 📊 Dashboard

The dashboard provides the main entry point for authenticated users and their conversations.

### 💬 Chat

Users can create or select a conversation and communicate with Maya through the chat interface.

### 🧠 Memory

Messages are stored as part of conversations, allowing Maya to maintain context throughout the discussion.

## 📸 Screenshots

### 🏠 Home Page

![Maya Companion AI Home Page](screenshots/home.png)

### 🔐 Login Page

![Maya Companion AI Login Page](screenshots/login.png)

### 💬 Chat Interface

![Maya Companion AI Chat Interface](screenshots/chat.png)


## 🔒 Security

Sensitive information such as:

* Gemini API keys
* Django secret keys
* Database credentials
* Environment variables

should never be committed to the repository.

The project uses a `.gitignore` file to prevent sensitive and unnecessary files from being uploaded.

## 🧪 Development

This project is being developed incrementally with Git version control.

Major development milestones are committed separately to maintain a clear project history.

Example:

```text
Initial Django project setup
Gemini AI API integration
Completed multi-conversation chat system
Added Markdown rendering for AI responses
Enhanced Maya chat interface with conversation memory and typing indicator
Update dashboard and chat access
```

## 🎯 Project Goals

The long-term goal of Maya Companion AI is to develop a more personalized and interactive AI companion experience with:

* Natural conversations
* Persistent memory
* Personalized interactions
* Multiple conversation contexts
* Voice interaction
* Multimodal AI capabilities
* Custom companion settings
* A polished modern interface

## 👨‍💻 Developer

**Jobin Jose**

Python & Django Developer focused on building practical web applications and exploring AI-powered technologies.

GitHub: [@jobinjose000](https://github.com/jobinjose000)

## 📌 Note

Maya Companion AI is an independent development project created for learning, experimentation, and building practical experience with **Django, AI APIs, databases, authentication, and modern web application development**.

The project is actively evolving, and features may change as development continues.

---

> 💡 **Built with Python, Django, and Gemini AI — one conversation at a time.**

⭐ If you find the project interesting, consider giving the repository a star!

### 📄 License

This project is currently intended for **educational and personal development purposes**. Licensing details may be added as the project progresses.

---

<p align="center">
  Made with ❤️ using Python & Django
</p>
