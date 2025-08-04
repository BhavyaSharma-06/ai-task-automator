# 🎁 AI Task Automator: Presentation Generator

An AI-powered web app that creates beautiful PowerPoint presentations from any topic you give it — using GPT summaries, personalized styling, and live downloads!

---

## ✨ Features

- 🔍 Enter a topic like *Photosynthesis*, *Machine Learning*, or *Taj Mahal*
- 🤖 AI (GPT-3.5) fetches content from Wikipedia or fallback sources
- 📑 Automatically creates clean bullet-point summaries for each slide
- 🎨 Customize:
  - Your name (shown on title slide)
  - Number of slides (e.g. 5)
  - Font (e.g. Arial, Comic Sans)
  - Background color (any hex color)
- 📥 Instantly download the generated `.pptx` file
- 🌐 Runs entirely in your browser — no extensions needed
- 🧠 Powered by OpenAI + Flask + python-pptx

---

## 💻 Tech Stack

| Layer         | Tools Used                          |
|--------------|-------------------------------------|
| Frontend     | HTML, CSS, JavaScript               |
| Backend      | Python Flask                        |
| AI/LLM       | OpenAI GPT-3.5 via API              |
| Presentation | python-pptx                         |
| Env Mgmt     | python-dotenv                       |
| Hosting      | Runs locally on `localhost:5000`    |

---

## 🚀 How to Run This Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-task-automator.git
cd ai-task-automator
2. Create a Virtual Environment
bash
Copy
Edit
python -m venv venv
3. Activate the Environment
On Windows:

bash
Copy
Edit
venv\Scripts\activate
On Mac/Linux:

bash
Copy
Edit
source venv/bin/activate
4. Install the Requirements
bash
Copy
Edit
pip install -r requirements.txt
5. Set Up OpenAI API Key
Create a .env file in the root folder and add:

env
Copy
Edit
OPENAI_API_KEY=your_openai_key_here
6. Run the Flask App
bash
Copy
Edit
python app.py
Then visit:
🌐 http://127.0.0.1:5000

📂 Folder Structure
bash
Copy
Edit
├── app.py                  # Main Flask backend
├── templates/
│   └── index.html          # Frontend form UI
├── static/
│   ├── styles.css          # CSS for layout
│   └── script.js           # JS for form + download
├── requirements.txt        # Python dependencies
├── .env                    # Your API key (not pushed)
├── .gitignore              # Files to ignore in git
└── README.md               # Project overview

🙋‍♂️ Author
Bhavya Sharma
Made with 💜 using Flask, OpenAI, and pure frontend magic.