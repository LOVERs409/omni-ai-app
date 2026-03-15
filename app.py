import streamlit as st

st.set_page_config(page_title="Omni AI Video Lab")

st.title("Omni AI Video Enhancer")

st.write("Paste a video link and choose enhancement.")

video_url = st.text_input("Video URL")

feature = st.selectbox(
    "Choose AI Feature",
    ["Upscale Video", "Enhance Quality", "AI Restore"]
)

if st.button("Start Processing"):

    if video_url == "":
        st.error("Please paste a video link")

    else:
        st.success("Processing started!")
        st.write("Selected feature:", feature)
