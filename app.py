import streamlit as st
import os

st.set_page_config(
    page_title="AI Long Video Generator",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI LONG VIDEO GENERATOR")
st.subheader("Create Your Own AI Videos")

st.success("Welcome to Your Personal AI Video Studio!")

st.markdown("---")

prompt = st.text_area(
    "✍️ Enter Your Video Story",
    placeholder="Example: A poor farmer becomes rich..."
)

duration = st.selectbox(
    "⏱️ Select Video Length",
    ["1 Minute", "2 Minutes", "3 Minutes", "5 Minutes"]
)

quality = st.selectbox(
    "🎥 Video Quality",
    ["720p HD", "1080p Full HD"]
)

ratio = st.selectbox(
    "📱 Video Format",
    ["9:16 Vertical", "16:9 Landscape", "1:1 Square"]
)

voice = st.selectbox(
    "🎙️ AI Voice",
    ["Hindi", "English", "Bengali"]
)

music = st.checkbox("🎵 Background Music", value=True)

uploaded_image = st.file_uploader(
    "🖼️ Upload Image (Optional)",
    type=["jpg", "jpeg", "png"]
)

if st.button("🚀 GENERATE MY VIDEO", use_container_width=True):
    if not prompt.strip():
        st.error("Please enter your video story.")
    else:
        st.info("Your video request is ready.")
        st.warning(
            "Connect your video generation API to create real videos. "
            "Video generation is not active yet."
        )

st.markdown("---")
st.caption("AI Long Video Generator | Made with ❤️")
