import streamlit as st
import google.generativeai as genai
from PIL import Image
from duckduckgo_search import DDGS
import os
import json
from dotenv import load_dotenv

# --- CONFIGURATION ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("🚨 API Key missing! Check your .env file.")
    st.stop()

# --- SETUP ---
genai.configure(api_key=api_key)
# We use Gemini 2.5 Flash purely for reasoning and vision (No tools attached to avoid crashes)
model = genai.GenerativeModel('gemini-2.5-flash')

# --- HELPER FUNCTIONS ---

def get_web_sources(query, max_results=3):
    """
    Fetches real search results using DuckDuckGo.
    Returns a list of dictionaries: [{'title':, 'href':, 'body':}]
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as e:
        print(f"Search Error: {e}")
        return []

def analyze_content(user_text, user_image, web_context):
    """
    Analyzes the image/text AND looks at the web search results to form a verdict.
    """
    # We format the search results as a string to feed into Gemini
    context_str = "\n".join([f"- {r['title']}: {r['body']} (Source: {r['href']})" for r in web_context])
    
    prompt_content = [
        f"""
        ROLE: You are Veri-Lens, an expert digital forensics and fact-checking AI.
        
        INPUT DATA:
        1. User Claim: "{user_text}"
        2. Web Search Context (Real-time news): 
        {context_str}
        
        TASK: 
        Analyze the image (if provided) for manipulation. 
        Compare the claim against the Web Search Context.
        
        OUTPUT: Return strictly a JSON object with: 
        - "trust_score": (int 0-100), 
        - "verdict": (string: "VERIFIED REAL", "DEBUNKED / FAKE", "MISLEADING", "UNVERIFIED"), 
        - "explanation": (concise summary citing the evidence), 
        - "forensics": (visual anomalies if image is present, else 'N/A')
        """
    ]
    
    if user_image:
        prompt_content.append("Analyze this visual evidence:")
        prompt_content.append(user_image)

    try:
        response = model.generate_content(
            prompt_content,
            generation_config={"response_mime_type": "application/json"}
        )
        return json.loads(response.text)
    except Exception as e:
        return {"error": str(e)}

# --- UI DESIGN ---
st.set_page_config(page_title="Veri-Lens", page_icon="🔍", layout="wide")

st.markdown("## 🕵️‍♂️ Veri-Lens: The Truth Detector")
st.caption("Powered by Gemini 2.5 Flash + Real-Time Search")

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 1. Evidence")
    uploaded_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])
    image = None
    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, use_container_width=True)

with col2:
    st.markdown("### 2. Context")
    text_input = st.text_area("Paste rumor/headline (Required for Search):", height=150)

# Main Action
if st.button("🚀 Analyze & Verify", type="primary", use_container_width=True):
    if not text_input:
        st.warning("Please enter text context (a headline or rumor) to perform the search.")
    else:
        with st.spinner("🌍 Scanning the live web & analyzing pixels..."):
            
            # 1. SEARCH STEP (Python side)
            search_query = text_input
            if uploaded_file: search_query += " fact check"
            web_results = get_web_sources(search_query)
            
            # 2. AI STEP (Gemini side)
            # We pass the web results TO Gemini so it can "Read" them
            result = analyze_content(text_input, image, web_results)
            
            if "error" in result:
                st.error(f"Error: {result['error']}")
            else:
                st.divider()
                
                # --- RESULTS ---
                score = result.get('trust_score', 0)
                if score > 70: color = "green"
                elif score < 40: color = "red"
                else: color = "orange"
                
                c1, c2 = st.columns(2)
                c1.markdown(f"## Score: :{color}[{score}/100]")
                c2.markdown(f"## Verdict: :{color}[{result.get('verdict')}]")
                
                st.info(f"**Analysis:** {result.get('explanation')}")
                
                # --- SOURCES DISPLAY ---
                st.markdown("### 🔗 Corroborating Sources")
                if web_results:
                    for item in web_results:
                        with st.expander(f"📄 {item['title']}", expanded=True):
                            st.write(item['body'])
                            st.markdown(f"[Read Source]({item['href']})")
                else:
                    st.warning("No relevant web sources found.")
                
                if image:
                    with st.expander("🔍 Visual Forensics", expanded=False):
                        st.write(result.get('forensics'))