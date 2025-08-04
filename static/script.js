document.getElementById("chat-form").onsubmit = async (e) => {
  e.preventDefault();

  const topic = document.getElementById("user-input").value;
  const name = document.getElementById("user-name")?.value || "Student";
  const slideCount = parseInt(document.getElementById("slide-count")?.value || "5");
  const font = document.getElementById("font-choice")?.value || "Segoe UI";
  const bgColor = document.getElementById("bg-color")?.value || "#ffffff";

  const output = document.getElementById("chat-output");
  const downloadSection = document.getElementById("download-section");

  output.innerHTML += `<div class="message user">📤 ${topic}</div>`;

  const loadingMsg = document.createElement("div");
  loadingMsg.className = "message ai";
  loadingMsg.textContent = "⏳ Generating presentation...";
  output.appendChild(loadingMsg);

  downloadSection.innerHTML = "";

  try {
    const res = await fetch("/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ topic, name, slideCount, font, bgColor })
    });

    if (res.ok) {
      const blob = await res.blob();
      const url = URL.createObjectURL(blob);

      loadingMsg.textContent = "✅ Presentation generated! Scroll down to download.";

      downloadSection.innerHTML = `
        <a href="${url}" download="presentation.pptx" class="message ai">📥 Download your presentation</a>
      `;
    } else {
      loadingMsg.textContent = "❌ Something went wrong while generating.";
    }
  } catch (err) {
    console.error(err);
    loadingMsg.textContent = "❌ Server error. Please try again.";
  }
};
