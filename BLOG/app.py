# Import necessary libraries
from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Function: Process uploaded image
def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()

        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")

# Function: Get Gemini response
def get_gemini_response(input_text, image_data, prompt):
    model = genai.GenerativeModel("gemini-1.5-flash")

    response = model.generate_content(
        [input_text, image_data[0], prompt]
    )

    return response.text

# Streamlit UI
st.set_page_config(page_title="Gemini Artifact Description")

st.header("🗿 Gemini Historical Artifact Description")

input_text = st.text_input(
    "Enter Artifact Name / Prompt:",
    key="input"
)

uploaded_file = st.file_uploader(
    "Upload Artifact Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

submit = st.button("Generate Description")

# Prompt Template
input_prompt = """
You are a historian. Analyze the uploaded historical artifact image
and provide a detailed description including:

- Name of artifact
- Historical period
- Cultural significance
- Materials used
- Historical importance
"""

# Generate Output
if submit:
    try:
        image_data = input_image_setup(uploaded_file)

        response = get_gemini_response(
            input_text,
            image_data,
            input_prompt
        )

        st.subheader("📜 Artifact Description")
        st.write(response)

    except Exception as e:
        st.error(f"Error: {str(e)}")