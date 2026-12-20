
import streamlit as st
import requests
import io
import random
from gtts import gTTS

st.set_page_config(
    page_title="NEXORA AI MASTER STUDIO",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #101321;
    color: white;
}
[data-testid="stSidebar"] {
    background: #191d30;
}
h1, h2, h3 {color: #a78bfa;}
.stButton button {
    border-radius: 10px;
    background: #6539b8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 NEXORA AI")
st.subheader("Your All-in-One AI Master Studio")

# Session
if "result" not in st.session_state:
    st.session_state.result = ""

if "history" not in st.session_state:
    st.session_state.history = []

# AI ENGINE
def ai_generate(prompt, api_key):
    if not api_key:
        return None
    try:
        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are NEXORA AI, a creative and helpful assistant. Give accurate, original, well-formatted answers."
                    },
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7
            },
            timeout=60
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        st.error(f"AI connection error: {e}")
        return None

# Sidebar
with st.sidebar:
    st.header("⚙️ NEXORA SETTINGS")

    api_key = st.text_input(
        "Groq API Key (optional)",
        type="password"
    )

    language = st.selectbox(
        "Select Language",
        ["Hindi", "English", "Bengali"]
    )

    voice = st.selectbox(
        "Voice",
        ["Male", "Female"]
    )

    st.divider()

    menu = st.radio(
        "CHOOSE YOUR WORK",
        [
            "Dashboard",
            "AI Chat Assistant",
            "Fact Generator",
            "Video Script Generator",
            "Comedy Story Generator",
            "Motivational Story",
            "YouTube Shorts",
            "Facebook Reels",
            "Title Caption Hashtags",
            "Image Prompt Generator",
            "Content Ideas",
            "Text to Speech",
            "History",
            "About NEXORA"
        ]
    )

# Language instruction
lang_instruction = {
    "Hindi": "Write in simple Hindi.",
    "English": "Write in English.",
    "Bengali": "Write in Bengali."
}[language]

def generate(prompt, fallback):
    result = ai_generate(
        prompt + "\n" + lang_instruction,
        api_key
    )
    if not result:
        return fallback
    return result

def show_result(result):
    st.session_state.result = result
    st.session_state.history.append(result)
    st.markdown("### ✨ Your Result")
    st.write(result)
    st.download_button(
        "⬇️ Download TXT",
        data=result,
        file_name="nexora_result.txt",
        mime="text/plain"
    )
    st.code(result)

# Dashboard
if menu == "Dashboard":
    st.success("Welcome to NEXORA AI MASTER STUDIO")
    c1, c2, c3 = st.columns(3)
    c1.metric("AI Tools", "13+")
    c2.metric("Languages", "3")
    c3.metric("Studio", "Ready")

    st.markdown("### 🚀 Your Creative Studio")
    st.write(
        "Create facts, scripts, stories, captions, "
        "voiceovers and content ideas in one place."
    )

    st.info("Select any tool from the left sidebar.")

# Chat
elif menu == "AI Chat Assistant":
    st.header("💬 AI Chat Assistant")
    question = st.text_area("Ask NEXORA anything")
    if st.button("Generate Answer"):
        if question.strip():
            with st.spinner("NEXORA is thinking..."):
                answer = generate(
                    question,
                    "AI Chat ke liye Groq API key add karo."
                )
            show_result(answer)

# Facts
elif menu == "Fact Generator":
    st.header("🧠 Amazing Facts Generator")
    topic = st.selectbox(
        "Choose Topic",
        ["Animals", "Ocean", "Space", "Science",
         "Human Body", "History", "Technology",
         "Nature", "India", "General Knowledge"]
    )
    count = st.slider("Number of Facts", 1, 20, 5)

    if st.button("Generate Facts"):
        with st.spinner("Creating facts..."):
            answer = generate(
                f"Give {count} interesting, accurate and verified "
                f"facts about {topic}. Make them engaging for reels.",
                "API key add karo to AI se naye facts generate honge."
            )
        show_result(answer)

# Video Script
elif menu == "Video Script Generator":
    st.header("🎬 AI Video Script Generator")
    topic = st.text_input("Video Topic")
    duration = st.selectbox(
        "Video Duration",
        ["10 seconds", "15 seconds", "30 seconds",
         "60 seconds", "2 minutes", "5 minutes"]
    )
    style = st.selectbox(
        "Video Style",
        ["Informative", "Cinematic", "Funny",
         "Emotional", "Breaking News", "Documentary"]
    )

    if st.button("Create Video Script"):
        if topic.strip():
            answer = generate(
                f"Write a complete {duration} video script "
                f"about {topic}. Style: {style}. Include hook, "
                "voiceover and ending.",
                "Enter Groq API key to generate a complete AI script."
            )
            show_result(answer)

# Comedy
elif menu == "Comedy Story Generator":
    st.header("😂 Comedy Story Generator")
    subject = st.text_input("Character or Topic",
                            "Kekda Don")
    location = st.selectbox(
        "Scene",
        ["Fish Market", "Village", "Restaurant",
         "Police Station", "Wedding", "School"]
    )
    if st.button("Create Comedy"):
        answer = generate(
            f"Create a funny short comedy story with dialogues. "
            f"Character: {subject}. Location: {location}.",
            "Comedy story ke liye Groq API key add karo."
        )
        show_result(answer)

# Motivation
elif menu == "Motivational Story":
    st.header("🔥 Motivational Story")
    topic = st.text_input("Enter Topic", "Never Give Up")
    if st.button("Create Story"):
        answer = generate(
            f"Write an emotional and inspiring short story about {topic}.",
            "Add API key for AI story generation."
        )
        show_result(answer)

# YouTube
elif menu == "YouTube Shorts":
    st.header("▶️ YouTube Shorts Maker")
    topic = st.text_input("Shorts Topic")
    if st.button("Create Shorts Content"):
        answer = generate(
            f"Create YouTube Shorts content on {topic}. "
            "Include hook, 30 second script, title, description and hashtags.",
            "Add Groq API key to create Shorts content."
        )
        show_result(answer)

# Facebook
elif menu == "Facebook Reels":
    st.header("📘 Facebook Reels Maker")
    topic = st.text_input("Reel Topic")
    style = st.selectbox(
        "Reel Style",
        ["Comedy", "Facts", "Breaking News",
         "Emotional", "Motivational"]
    )
    if st.button("Create Facebook Reel"):
        answer = generate(
            f"Create a viral-style Facebook Reel about {topic}. "
            f"Style: {style}. Give hook, script and ending.",
            "Add API key to generate Reel content."
        )
        show_result(answer)

# Caption
elif menu == "Title Caption Hashtags":
    st.header("📢 Social Media Caption Maker")
    topic = st.text_input("Post or Reel Topic")
    platform = st.selectbox(
        "Platform",
        ["Facebook", "Instagram", "YouTube"]
    )
    if st.button("Generate Caption"):
        answer = generate(
            f"Create a catchy title, caption and relevant hashtags "
            f"for {platform} about {topic}.",
            "Add API key to generate captions."
        )
        show_result(answer)

# Image Prompt
elif menu == "Image Prompt Generator":
    st.header("🎨 AI Image Prompt Generator")
    subject = st.text_input("Image Subject")
    style = st.selectbox(
        "Image Style",
        ["Realistic 8K", "3D Pixar", "Cinematic",
         "Fantasy", "Professional DSLR", "Cartoon"]
    )
    ratio = st.selectbox(
        "Aspect Ratio",
        ["9:16", "16:9", "1:1", "4:5"]
    )
    if st.button("Create Image Prompt"):
        answer = generate(
            f"Write a detailed image generation prompt for {subject}. "
            f"Style: {style}. Aspect ratio: {ratio}.",
            f"{subject}, {style}, {ratio}, high detail, professional lighting."
        )
        show_result(answer)

# Ideas
elif menu == "Content Ideas":
    st.header("💡 Content Ideas Generator")
    niche = st.text_input("Your Content Niche", "Comedy and Facts")
    number = st.slider("Number of Ideas", 5, 30, 10)
    if st.button("Generate Ideas"):
        answer = generate(
            f"Give {number} original Facebook and YouTube video ideas "
            f"for the niche {niche}.",
            "Add API key to generate fresh content ideas."
        )
        show_result(answer)

# TTS
elif menu == "Text to Speech":
    st.header("🎙️ Text to Speech Studio")
    text_input = st.text_area("Enter Your Voiceover Text")
    tts_language = st.selectbox(
        "Speech Language",
        ["Hindi", "English", "Bengali"]
    )
    lang_codes = {
        "Hindi": "hi",
        "English": "en",
        "Bengali": "bn"
    }

    if st.button("Generate Voice"):
        if text_input.strip():
            try:
                with st.spinner("Generating voice..."):
                    audio = io.BytesIO()
                    tts = gTTS(
                        text=text_input,
                        lang=lang_codes[tts_language],
                        slow=(voice == "Female") and False
                    )
                    tts.write_to_fp(audio)
                    st.audio(audio.getvalue(), format="audio/mp3")
                    st.download_button(
                        "Download MP3",
                        audio.getvalue(),
                        "nexora_voice.mp3",
                        "audio/mpeg"
                    )
            except Exception as e:
                st.error(f"Voice error: {e}")

# History
elif menu == "History":
    st.header("📚 Generation History")
    if st.session_state.history:
        for i, item in enumerate(
            reversed(st.session_state.history), 1
        ):
            with st.expander(f"Result {i}"):
                st.write(item)
    else:
        st.info("No generation history yet.")

# About
elif menu == "About NEXORA":
    st.header("🤖 About NEXORA AI")
    st.write("""
    NEXORA AI is an all-in-one creative studio.

    Features:
    - AI Content Generation
    - Fact and Story Creation
    - Video Scripts
    - Social Media Content
    - Image Prompts
    - Text to Speech
    - Downloadable Results
    """)

st.divider()
st.caption("NEXORA AI MASTER STUDIO | Created by Suman Ree")
