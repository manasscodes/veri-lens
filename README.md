# 🔍 Veri-Lens: The AI Truth Detector
### Gemini Hack Day 2026 Submission

> **A multimodal forensic tool that combines Gemini's visual reasoning with real-time web grounding to fight misinformation.**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![AI](https://img.shields.io/badge/AI-Gemini%202.5%20Flash-orange)
![Framework](https://img.shields.io/badge/Frontend-Streamlit-red)

## 🚨 The Problem
In the age of AI-generated content, "seeing is no longer believing." Deepfakes, manipulated screenshots, and viral rumors spread faster than verification. Traditional tools are too slow, and standard LLMs hallucinate when asked about real-time events.

## 💡 The Solution: Veri-Lens
Veri-Lens is a "Digital Immune System" that uses a two-step verification process:
1.  **Visual Forensics (Gemini Vision):** Analyzes pixel artifacts, lighting inconsistencies, and shadows to detect deepfakes or Photoshop manipulation.
2.  **Real-Time Grounding (DuckDuckGo Search):** Cross-references the user's claim against live news and fact-checking databases (Snopes, Reuters, AP) to provide verifiable proof.

## ✨ Key Features
* **Trust Score Algorithm:** Assigns a 0-100 credibility score based on visual integrity and source corroboration.
* **Deepfake Detection:** Specifically prompted to catch "glazed" AI skin, warped text, and illogical object placement.
* **Citations included:** Doesn't just say "False"—provides clickable links to the sources that debunk it.
* **Privacy First:** No user data is stored; analysis happens in ephemeral sessions.

## 🛠️ Tech Stack
* **AI Engine:** Google Gemini 2.5 Flash (via `google-generativeai`)
* **Search Engine:** DuckDuckGo Search API (`duckduckgo_search`)
* **Frontend:** Streamlit
* **Image Processing:** Pillow (PIL)

## 🚀 How to Run Locally

### 1. Clone & Setup
```bash
git clone [https://github.com/your-username/verilens.git](https://github.com/your-username/verilens.git)
cd verilens
```

### 2. Install Dependencies
```bash
pip install streamlit google-generativeai python-dotenv duckduckgo-search pillow
```

### 3. Set Up Environment Variables
Create a `.env` file in the root directory with your Gemini API key:
```bash
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the App
```bash
streamlit run main.py
```

### 5. Access the App
Open your browser and navigate to `http://localhost:8501` to see the Veri-Lens app in action.

## 🧠 How It Works (Architecture)
Input: User uploads an image (e.g., a shark on a highway) and/or a text claim.

Search Layer: The app queries DuckDuckGo for the text claim to gather "Web Context" (recent news articles).

Synthesis Layer: The app sends the Image + User Claim + Web Context to Gemini 2.5 Flash.

Verdict: Gemini analyzes the visual anomalies AND the web context to generate a JSON verdict (Truth Score, Explanation, Sources).

Output: The UI renders the verdict, score, and source links.

## 🔮 Future Roadmap
Video Analysis: Support for MP4 upload to detect deepfake videos.

Chrome Extension: Verify images directly on X/Twitter with a right-click.

Voice Mode: Audio-based rumor verification.