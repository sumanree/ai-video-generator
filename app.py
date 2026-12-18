import streamlit as st
import requests
import os

st.set_page_config(
page_title="AI Video Generator",
page_icon="🎬",
layout="centered"
)

st.title("🎬 AI Video Generator")
st.write("Create AI videos from your text prompts.")

api_key = st.text_input(
"Enter your API Key",
type="password"
)

prompt = st.text_area(
"Describe your video",
placeholder="A beautiful village with green fields and a river..."
)

duration = st.selectbox(
"Video Duration",
[5, 10, 15, 20]
)

if st.button("Generate Video"):
if not api_key:
st.error("Please enter your API key.")
elif not prompt.strip():
st.error("Please enter a video prompt.")
else:
st.info("Your prompt is ready.")
st.warning(
"Connect a supported video-generation API "
"to generate the actual video."
)

st.caption("AI Video Generator | Made with ❤️")
