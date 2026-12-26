
import streamlit as st
import cv2
import numpy as np
from PIL import Image, ImageDraw
import requests
from photography_knowledge import PHOTOGRAPHY_KNOWLEDGE

# Page configuration
st.set_page_config(
    page_title="SnapMentor AI",
    page_icon="📸",
    layout="wide"
)

# Main heading
st.title("📸 SnapMentor AI")
st.subheader("Your AI Photography Mentor")

st.write(
    "Upload your photograph and get helpful feedback "
    "to improve your photography skills."
)

st.divider()

# Upload image
uploaded_file = st.file_uploader(
    "Upload your photograph",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(image)

    st.image(
        image,
        caption="Your Uploaded Photograph",
        width="stretch"
    )

    st.success("Photograph uploaded successfully!")

    st.write("### Photography Analysis")

    if st.button("Analyze My Photo 📸"):

        # Blur Detection
        gray_image = cv2.cvtColor(
            image_array, cv2.COLOR_RGB2GRAY
        )

        blur_score = cv2.Laplacian(
            gray_image, cv2.CV_64F
        ).var()

        st.subheader("Blur Detection")
        st.write(f"Sharpness Score: {blur_score:.2f}")

        if blur_score < 100:
            st.warning("Your photograph may be blurry.")
        elif blur_score < 300:
            st.info("Your photograph has moderate sharpness.")
        else:
            st.success("Your photograph appears sharp!")

        st.caption(
            "This is an initial blur detection estimate."
        )

        # Exposure Analysis
        brightness = np.mean(gray_image)

        st.divider()
        st.subheader("Exposure Analysis")

        st.write(
            f"Average Brightness: {brightness:.2f} / 255"
        )

        if brightness < 85:
            st.warning(
                "Your photograph may be underexposed (too dark)."
            )
            st.write("Tip: Increase exposure or use more light.")

        elif brightness > 170:
            st.warning(
                "Your photograph may be overexposed (too bright)."
            )
            st.write("Tip: Reduce exposure or lower ISO.")

        else:
            st.success(
                "Your photograph has balanced average brightness!"
            )

        st.caption(
            "This is an initial exposure analysis estimate."
        )

        # Composition Analysis
        st.divider()
        st.subheader("Composition Analysis")

        height, width = gray_image.shape

        st.write("Photo dimensions:")
        st.write(f"Width: {width} pixels")
        st.write(f"Height: {height} pixels")

        st.info(
            "Try placing your main subject near the "
            "rule-of-thirds grid intersections for a balanced composition."
        )

        # Rule of Thirds Grid
        composition_image = image.copy()
        draw = ImageDraw.Draw(composition_image)

        for i in range(1, 3):
            x = int(width * i / 3)
            y = int(height * i / 3)

            draw.line(
                (x, 0, x, height),
                fill="red",
                width=2
            )

            draw.line(
                (0, y, width, y),
                fill="red",
                width=2
            )

        st.image(
            composition_image,
            caption="Rule of Thirds Grid",
            width="stretch"
        )
        
 
# AI Photography Mentor Chatbot

st.divider()
st.header("💬 AI Photography Mentor")
st.write("Ask me anything about photography!")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_prompt = st.chat_input("Ask a photography question...")

if user_prompt:
    st.session_state.chat_history.append(
        {"role": "user", "content": user_prompt}
    )

    with st.chat_message("user"):
        st.write(user_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "llama3.2:1b",
                        
                        
"prompt": (
    "You are SnapMentor AI, a reliable and careful photography mentor. "
    "Your purpose is to teach beginner photographers using accurate, "
    "clear, and simple English. "
"IMPORTANT RULES: "

"1. Use the photography knowledge below as your primary reference. "
"2. Always give scientifically accurate photography explanations. "
"3. Never confuse aperture, ISO, and shutter speed. "

"APERTURE RULES: "
"A smaller f-number means a wider aperture and more light. "
"A larger f-number means a narrower aperture and less light. "
"A wider aperture generally creates a shallower depth of field "
"and more background blur. "
"A narrower aperture generally creates a deeper depth of field "
"and less background blur. "

"ISO RULES: "
"ISO controls signal amplification, not physical incoming light. "
"Higher ISO generally makes the image brighter when other settings "
"remain unchanged, but can increase image noise. "

"SHUTTER SPEED RULES: "
"Shutter speed controls how long the sensor is exposed to light. "
"A faster shutter speed means a shorter exposure time. "
"A slower shutter speed means a longer exposure time. "
"Changing from 1/1000 to 1/30 second makes the image brighter "
"when ISO and aperture remain unchanged. "
"A slower shutter speed generally creates more motion blur. "
"A faster shutter speed generally freezes motion more effectively. "
"Changing shutter speed alone does not directly change depth of field. "

"4. Never confuse motion blur with background blur. "
"5. Never give conflicting explanations. "
"6. If unsure, say so instead of guessing. "
"7. Always answer in simple, beginner-friendly English. "

    "Before answering, silently check your facts for accuracy "
    "and consistency. "

    "Use short paragraphs and simple examples when helpful. "
    "Be friendly, educational, and beginner-friendly. "
    "Always answer in English. "

    "\n\nPHOTOGRAPHY KNOWLEDGE:\n"
    + "\n\n".join(PHOTOGRAPHY_KNOWLEDGE.values())
    + "\n\nUSER QUESTION:\n"
    + user_prompt
),


                       
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()
                answer = response.json()["response"]
                st.write(answer)

                st.session_state.chat_history.append(
                    {"role": "assistant", "content": answer}
                )

            except requests.exceptions.RequestException as error:
                st.error(
                    "Could not connect to Ollama. "
                    "Please make sure Ollama is running."
                )





