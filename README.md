# 📖 AI Personal Storyteller

> *"Transform any topic into an engaging educational story with AI-powered narration."*

[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Gradio](https://img.shields.io/badge/Gradio-4.44.0-orange?style=for-the-badge&logo=gradio&logoColor=white)](https://gradio.app)
[![IBM watsonx](https://img.shields.io/badge/IBM%20watsonx-Mistral%20Medium-purple?style=for-the-badge&logo=ibm&logoColor=white)](https://www.ibm.com/watsonx)
[![gTTS](https://img.shields.io/badge/gTTS-Google%20Text--to--Speech-blue?style=for-the-badge&logo=google&logoColor=white)](https://gtts.readthedocs.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

---

## 📌 Overview

**AI Personal Storyteller** is a smart web application that generates educational stories on any topic you choose — and reads them aloud to you! 

Built with **IBM watsonx.ai** (Mistral Medium LLM) for intelligent text generation and **gTTS** (Google Text-to-Speech) for natural audio narration, this tool is perfect for:

- 🎓 **Students** — Learn new concepts through engaging stories
- 📚 **Teachers** — Create educational content for students
- 🧠 **Curious Minds** — Explore any topic in an accessible format
- 🎧 **Audio Learners** — Listen to stories while multitasking

**The experience:** You enter a topic like *"How photosynthesis works"* or *"The history of space exploration"* — and within seconds, the app generates a well-crafted story and narrates it with natural-sounding voice.

---

## 🎯 Features

| Feature | Description |
|---------|-------------|
| 📝 **Intelligent Story Generation** | Uses IBM Mistral Medium LLM to create engaging educational stories |
| 🎧 **Text-to-Speech Conversion** | Converts generated stories to natural-sounding audio using gTTS |
| 🖥️ **Modern Web Interface** | Clean, responsive Gradio interface with gradient styling |
| 📚 **Single Paragraph Format** | Optimized for text-to-speech — no headings, no commas, continuous flow |
| 🔄 **Instant Processing** | Generate story and audio in seconds |
| 🌐 **Shareable** | Gradio's `share=True` creates a public link for easy sharing |
| 🎨 **Custom UI** | Professional dark gradient theme with modern aesthetics |

---

## 🧠 How It Works (Under the Hood)

### Architecture Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                      AI PERSONAL STORYTELLER ARCHITECTURE                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐       │
│   │   User Input    │    │   LLM Engine    │    │   TTS Engine    │       │
│   │   (Topic)       │───▶│   (IBM watsonx  │───▶│   (gTTS)        │       │
│   │   "Photosyn-    │    │    Mistral      │    │   Converts      │       │
│   │   thesis"       │    │    Medium)      │    │   text to       │       │
│   └─────────────────┘    └────────┬────────┘    │   audio         │       │
│                                    │              └────────┬────────┘       │
│                                    ▼                       │                │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │                         Gradio Web Interface                        │   │
│   │              Displays generated story + Audio player                │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Data Flow — Step by Step

| Step | Component | What It Does |
|:----:|-----------|--------------|
| **1** | **User Input** | User enters a topic (e.g., "How photosynthesis works") |
| **2** | **Prompt Engineering** | App constructs a carefully formatted prompt for the LLM |
| **3** | **IBM watsonx.ai** | Mistral Medium generates an educational story as a single paragraph |
| **4** | **Text Cleaning** | Commas and line breaks are removed for better TTS performance |
| **5** | **gTTS Engine** | Converts cleaned text to MP3 audio using Google TTS |
| **6** | **Gradio UI** | Displays both the story text and audio player with autoplay |

### Prompt Engineering

The app uses a **strictly constrained prompt** to ensure optimal text-to-speech output:

```python
prompt = f"""Write an engaging and educational story about {topic} for beginners in English.
The entire story must be written as a single plain paragraph without any line breaks.
Do not include any headings titles or subtitles.
Do not use any commas anywhere in the story.
Keep the sentences clear simple and continuously flowing for text-to-speech reading."""
```

**Why this matters:** Commas and line breaks can disrupt natural-sounding text-to-speech. By removing them, the audio output sounds smoother and more natural.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **LLM Engine** | IBM watsonx.ai — Mistral Medium (`mistralai/mistral-medium-2505`) |
| **Text-to-Speech** | gTTS (Google Text-to-Speech) |
| **Web Framework** | Gradio |
| **Language** | Python 3.11+ |
| **API Integration** | IBM Watsonx Python SDK |
| **Audio Format** | MP3 |

---

## 📦 Installation

### Prerequisites

- Python 3.11 or higher
- IBM Cloud account (for watsonx.ai access)
- Google Cloud account (optional — gTTS works without)

### Step 1: Clone the Repository

```bash
git clone https://github.com/umer302203/ai-personal-storyteller.git
cd ai-personal-storyteller
```

### Step 2: Create Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Set Environment Variables

```bash
export IBM_API_KEY="your-ibm-api-key"
export IBM_PROJECT_ID="skills-network"
```

> **Note:** If you're running in IBM Skills Network lab, credentials are automatically injected. Otherwise, you'll need to set up your own IBM Cloud account.

### Step 5: Run the Application

```bash
python storyteller.py
```

Open your browser at `http://127.0.0.1:7860`

---

## 🖥️ Usage Guide

### 1. Enter a Topic
Type any topic you want to learn about:
- *"How photosynthesis works"*
- *"The history of space exploration"*
- *"What is machine learning?"*
- *"The water cycle explained"*
- *"How does the internet work?"*

### 2. Generate Story & Audio
Click **"Generate Story & Audio"** — wait 2-5 seconds.

### 3. Read & Listen
- 📚 The generated story appears in the text box
- 🎧 The audio automatically plays (autoplay enabled)

### 4. Share
Use the Gradio public link to share with friends, students, or colleagues.

---

## 📂 Project Structure

```
ai-personal-storyteller/
│
├── 📄 storyteller.py           # Main application code
├── 📦 requirements.txt         # Python dependencies
├── 📖 README.md                # This documentation
└── 🔒 .gitignore
```

---

## 📋 Requirements (`requirements.txt`)

```
gradio>=4.44.0
ibm-watsonx-ai>=1.1.2
gtts>=2.3.0
```

---

## 🎬 Demo Video

> *Watch the AI Personal Storyteller in action — enter a topic and hear the narrated story instantly.*

[Add your video link or embed here]

---

## 🐛 Troubleshooting

| Error | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError: No module named 'ibm_watsonx_ai'` | Watsonx SDK not installed | `pip install ibm-watsonx-ai` |
| `401 Unauthorized` | Invalid IBM API key | Check your API key and project ID |
| `gTTS error` | Network issue or invalid text | Ensure the text is not empty and you have internet access |
| `Gradio not launching` | Port already in use | Change `server_port` in `demo.launch()` |

---

## 🚢 Deployment (Hugging Face Spaces)

1. Go to [huggingface.co/spaces](https://huggingface.co/spaces)
2. Click **"Create new Space"**
3. Select **"Gradio"** as the SDK
4. Upload `storyteller.py` and `requirements.txt`
5. In **Settings > Repository Secrets**, add:
   - `IBM_API_KEY`
   - `IBM_PROJECT_ID` (usually `skills-network`)
6. The Space will auto-build and deploy

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing`)
5. Open a Pull Request

---

## 📄 License

This project is distributed under the **MIT License** — free to use, modify, and distribute.

---

## 🙏 Acknowledgments

- **IBM watsonx.ai** for the Mistral Medium LLM
- **gTTS** for Google Text-to-Speech integration
- **Gradio** for the modern web interface framework

---

## 📬 Connect with Me

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rana-umer-05a9a9359/)
[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/umer302203)
[![Hugging Face](https://img.shields.io/badge/HuggingFace-FF9D00?style=for-the-badge&logo=huggingface&logoColor=white)](https://huggingface.co/Umer78786)

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&height=120&section=footer&text=AI%20Personal%20Storyteller&fontSize=24&fontColor=white&fontAlignY=65" />
</p>

> Built with ❤️ by [Rana Umer](https://www.linkedin.com/in/rana-umer-05a9a9359/) 🚀
