# 📚 StoryNest AI – AI-Powered Story Generator

**StoryNest AI** is an AI-powered story generation application that creates unique and creative stories based on user inputs. It helps users bring their imagination to life by generating personalized stories using Generative AI.

## 🌟 Project Overview

StoryNest AI allows users to generate creative stories by providing prompts or story ideas. The application uses Google's Gemini AI to generate meaningful and engaging stories.

The project aims to make storytelling easier, more interactive, and enjoyable for everyone.

## ✨ Features

- 🤖 **AI Story Generation** – Generate stories using Generative AI.
- ✍️ **Custom Prompts** – Create stories based on user ideas.
- 📖 **Creative Storytelling** – Generate unique and engaging content.
- 💾 **Story Storage** – Store generated stories using SQLite.
- 🎨 **User-Friendly Interface** – Simple and easy-to-use application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework |
| Google Gemini AI | AI-powered story generation |
| SQLite | Database management |
| HTML, CSS | Frontend development |

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd StoryNest-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 📂 Project Structure

```text
StoryNest-AI/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
└── stories.db
```

*Note: The structure above is a suggested layout. Adjust it to match your actual project files.*

## 🎯 Objective

The main objective of StoryNest AI is to combine creativity and artificial intelligence to provide an interactive storytelling experience. It demonstrates how Generative AI can be used to create personalized digital content.

## 🚀 Future Enhancements

- Text-to-speech story narration.
- Multiple story genres.
- Story illustrations using AI image generation.
- Download stories as PDF.
- User authentication and personal story collections.
- Support for multiple languages.

## 👩‍💻 Developer

**Developed by:** Ishwariya D

**Project Name:** StoryNest AI

**Domain:** Artificial Intelligence and Generative AI

---

⭐ If you find this project interesting, don't forget to star the repository!

**Bringing imagination to life, one story at a time!** ✨
