from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Load model once
model = genai.GenerativeModel("gemini-2.5-flash")

def get_gemini_response(prompt, image_data, user_input):
    response = model.generate_content([
        prompt,
        user_input,
        image_data[0]
    ])
    return response.text

def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        image_parts = [{
            "mime_type": uploaded_file.type,
            "data": bytes_data
        }]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")

# Streamlit UI
st.set_page_config(page_title="Multilanguage Invoice Extractor")
st.title("🧾 Multilanguage Invoice Extractor")

user_input = st.text_input("Ask a question about the invoice:")
uploaded_file = st.file_uploader(
    "Choose an invoice image", type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Invoice", use_column_width=True)

submit = st.button("Analyze Invoice")

input_prompt = """
You are an expert invoice analyst.
You will be given an invoice image.
Answer the user's question accurately using only the invoice content.
"""

if submit:
    if uploaded_file is None:
        st.error("Please upload an invoice image.")
    else:
        image_data = input_image_setup(uploaded_file)
        response = get_gemini_response(input_prompt, image_data, user_input)
        st.subheader("Response")
        st.write(response)
