
import streamlit as st
import os
import io

st.set_page_config(
    page_title="NEXORA AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 NEXORA AI - MASTER AGENT")
st.subheader("Your Personal AI Studio")

menu = st.sidebar.selectbox(
    "Choose Your Work",
    ["Dashboard", "Video Maker", "Voice Over",
     "Thumbnail Maker", "Social Media", "About"]
)

if menu == "Dashboard":
    st.success("Welcome to Your Personal AI Studio!")
    st.write("Create videos, voice overs and thumbnails.")

elif menu == "Voice Over":
    st.header("🎤 Voice Over Studio")

    text = st.text_area(
        "Enter voice-over text",
        placeholder="Apni voice-over script yahan likho..."
    )

    voice = st.selectbox(
        "Select Voice",
        ["Male", "Female"]
    )

    language = st.selectbox(
        "Language",
        ["Hindi", "English", "Bengali", "Assamese"]
    )

    if st.button("🎙️ Generate Voice"):
        if text.strip():
            try:
                from gtts import gTTS

                lang_codes = {
                    "Hindi": "hi",
                    "English": "en",
                    "Bengali": "bn",
                    "Assamese": "as"
                }

                tts = gTTS(
                    text=text,
                    lang=lang_codes[language],
                    slow=False
                )

                audio = io.BytesIO()
                tts.write_to_fp(audio)
                audio.seek(0)

                st.success("Voice Generated!")
                st.audio(audio, format="audio/mp3")

                st.download_button(
                    "⬇️ Download Voice",
                    data=audio.getvalue(),
                    file_name="nexora_voice.mp3",
                    mime="audio/mpeg"
                )

            except Exception as e:
                st.error(f"Voice generation failed: {e}")
        else:
            st.warning("Please enter your script first.")

elif menu == "Video Maker":
    st.header("🎬 AI Video Maker")
    st.text_area("Enter your video story")
    st.info("Video generation feature coming soon.")

elif menu == "Thumbnail Maker":
    st.header("🖼️ Thumbnail Maker")
    st.text_input("Enter thumbnail title")

elif menu == "Social Media":
    st.header("📱 Social Media Studio")
    st.text_area("Enter your post content")

elif menu == "About":
    st.header("About NEXORA AI")
    st.write("Your Personal AI Studio")
