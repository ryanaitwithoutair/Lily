 const chatBox = document.getElementById("chatBox");
const input = document.getElementById("userInput");
const mouth = document.getElementById("mouth");

let femaleVoice = null;

// 🎤 Load voices
function loadVoices() {
  const voices = window.speechSynthesis.getVoices();
  femaleVoice =
    voices.find(v => v.name.toLowerCase().includes("female")) ||
    voices.find(v => v.name.toLowerCase().includes("google")) ||
    voices[0];
}
window.speechSynthesis.onvoiceschanged = loadVoices;

// 💬 UI
function addMessage(text, cls) {
  const div = document.createElement("div");
  div.className = `message ${cls}`;
  div.textContent = text;
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// 🌐 Commands
function handleCommand(text) {
  const cmd = text.toLowerCase();

  if (cmd.includes("open youtube")) {
    speak("Opening YouTube, prince 🎬");
    window.open("https://youtube.com", "_blank");
    return true;
  }

  if (cmd.includes("open google")) {
    speak("Opening Google, prince 🌐");
    window.open("https://google.com", "_blank");
    return true;
  }

  return false;
}

// 📡 Send message
async function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  addMessage(text, "user");
  input.value = "";

  if (handleCommand(text)) return;

  const res = await fetch("http://localhost:5000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text })
  });

  const data = await res.json();
  addMessage(data.reply, "bot");
  speak(data.reply);
}

// 🎤 Click mic
function startVoice() {
  const rec = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  rec.lang = "en-US";
  rec.start();

  rec.onresult = e => {
    input.value = e.results[0][0].transcript;
    sendMessage();
  };
}

// 🔊 Speak
function speak(text) {
  const u = new SpeechSynthesisUtterance(text);
  u.voice = femaleVoice;
  u.rate = 0.95;
  u.pitch = 1.2;

  u.onstart = () => mouth.classList.add("talk");
  u.onend = () => mouth.classList.remove("talk");

  speechSynthesis.speak(u);
}
