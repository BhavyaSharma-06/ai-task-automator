# 🎁 AI Task Automator: Presentation Generator

An AI-powered web application that generates beautiful PowerPoint presentations from any topic using OpenAI, Flask, and python-pptx.

---

## ✨ Features

- Enter any topic (e.g., Photosynthesis, Machine Learning)
- Summarizes content using GPT-3.5
- Automatically generates slides with:
  - Clean bullet points
  - Title slide with your name
  - Custom font and background color
- Instant `.pptx` download

---

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python Flask
- **AI:** OpenAI GPT-3.5
- **Presentation Engine:** python-pptx
- **Environment Management:** python-dotenv

---

## 🚀 How to Run Locally

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/ai-task-automator.git
   cd ai-task-automator
Create Virtual Environment

bash
Copy
Edit
python -m venv venv
Activate Environment

On Windows:

bash
Copy
Edit
venv\Scripts\activate
On macOS/Linux:

bash
Copy
Edit
source venv/bin/activate
Install Dependencies

bash
Copy
Edit
pip install -r requirements.txt
Add Your OpenAI API Key

Create a .env file in the root directory and add:

ini
Copy
Edit
OPENAI_API_KEY=your_openai_key_here
Run the App

bash
Copy
Edit
python app.py
Open in Browser
Visit http://127.0.0.1:5000

📁 Project Structure
bash
Copy
Edit
├── app.py               # Flask backend
├── templates/
│   └── index.html       # Main frontend page
├── static/
│   ├── styles.css       # Styling
│   └── script.js        # Frontend JS logic
├── .env                 # OpenAI key (not pushed)
├── .gitignore           # Ignore sensitive/env files
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
👨‍💻 Author
Bhavya Sharma
Made with 💜 using Flask + GPT + PowerPoint automation.
