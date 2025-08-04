import os
from flask import Flask, request, send_file, render_template, jsonify
from dotenv import load_dotenv
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
import openai
import requests
from io import BytesIO

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found in .env")

client = openai.OpenAI(api_key=api_key)
app = Flask(__name__)

# Utility: Convert HEX to RGB tuple
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

# Fetch from Wikipedia
def fetch_from_wikipedia(topic):
    print("🌐 Fetching from Wikipedia...")
    res = requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic}")
    if res.status_code == 200:
        return res.json().get("extract", "")
    return ""

# Fallback if Wikipedia fails
def fetch_from_bing(topic):
    print("🔎 Fallback used.")
    return f"{topic} is an educational topic. This is a simulated fallback summary."

# Summarize using OpenAI
def summarize_text(content, topic, slide_count):
    prompt = (
        f"Summarize the following content for a student. Break it into about {slide_count} slides. "
        f"Each slide should have:\n- A title line\n- 2 to 3 short bullet points (one per line)\n\n"
        f"Topic: {topic}\n\nContent:\n{content}"
    )
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{ "role": "user", "content": prompt }],
        temperature=0.7
    )
    return response.choices[0].message.content

# Generate PowerPoint
def generate_ppt(summary, name, font_name, bg_color_hex):
    prs = Presentation()
    bg_rgb = hex_to_rgb(bg_color_hex)

    # Title slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.shapes.title.text = f"{name}'s Presentation"
    title_slide.placeholders[1].text = "Generated with AI ✨"

    # Content slides
    slides = summary.strip().split("\n\n")
    for content in slides:
        lines = content.strip().split("\n")
        if not lines:
            continue

        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = lines[0]
        body = slide.placeholders[1]
        tf = body.text_frame
        tf.clear()

        for line in lines[1:]:
            if line.strip():
                p = tf.add_paragraph()
                p.text = line.strip("• ")
                p.font.name = font_name
                p.font.size = Pt(20)

        # Background color
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = RGBColor(*bg_rgb)

    # Save to BytesIO
    ppt_io = BytesIO()
    prs.save(ppt_io)
    ppt_io.seek(0)
    return ppt_io

# Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    topic = data.get("topic", "")
    name = data.get("name", "Student")
    slide_count = int(data.get("slideCount", 5))
    font = data.get("font", "Segoe UI")
    bg_color = data.get("bgColor", "#ffffff")

    if not topic.strip():
        return jsonify({"error": "Topic is required"}), 400

    content = fetch_from_wikipedia(topic) or fetch_from_bing(topic)
    if not content.strip():
        return jsonify({"error": "No content found"}), 500

    summary = summarize_text(content, topic, slide_count)
    ppt = generate_ppt(summary, name=name, font_name=font, bg_color_hex=bg_color)
    return send_file(ppt, as_attachment=True, download_name="presentation.pptx")

# Run server
if __name__ == "__main__":
    app.run(debug=True)

