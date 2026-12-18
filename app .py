import streamlit as st

st.set_page_config(
page_title="AI Video Generator",
page_icon="🎬",
layout="centered"
)

st.title("🎬 AI Video Generator")
st.subheader("Turn Your Text Into Amazing Videos")

st.write("Welcome to AI Video Generator by Suman Ree!")

prompt = st.text_area(
"Enter Your Video Prompt",
placeholder="Describe the video you want to create..."
)

duration = st.selectbox(
"Select Video Duration",
["5 Seconds", "10 Seconds", "15 Seconds", "30 Seconds"]
)

style = st.selectbox(
"Choose Video Style",
["Realistic", "Cinematic", "3D Animation", "Cartoon"]
)

if st.button("Generate AI Video"):
if prompt.strip():
st.info("Your prompt is ready!")
st.write("Prompt:", prompt)
st.write("Duration:", duration)
st.write("Style:", style)
st.warning("AI video generation API is not connected yet.")
else:
st.error("Please enter a video prompt.")

st.markdown("---")
st.caption("Created by Suman Ree")
