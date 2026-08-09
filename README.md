# 🤖 Beginner Jarvis - AI Voice Assistant

A Python-based desktop voice assistant that Listens for commands, automates desktop control, plays music via Spotify, opens web services, and leverages Google's **Gemini AI** for intelligent conversational responses.

---

## 🌟 Features

* **🎙️ Voice Recognition & Speech:** Hands-free voice activation using SpeechRecognition and text-to-speech output.
* **🧠 Gemini AI Integration:** Powered by Google's Gemini models for smart, witty, and contextual responses.
* **🎵 Spotify Integration:** Search and play tracks directly on your active Spotify devices using Spotify API (`spotipy`).
* **🌐 Web Automation:** Quick voice commands to launch popular websites (YouTube, Google, Spotify, GitHub, LinkedIn, WhatsApp, etc.).
* **💻 System Management:** Control system state via voice commands (Shutdown, Restart, Sleep, Lock).

---

## ⚙️ Prerequisites & Dependencies

Make sure you have Python 3.8+ installed on your machine. Install all necessary dependencies using `pip`:

```bash
pip install spotipy pycaw comtypes openai gTTS google-genai pyttsx3 SpeechRecognition
