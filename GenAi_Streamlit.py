import streamlit as st
import os
import cv2
import tempfile
import numpy as np
# from llama_index.llms.gemini import Gemini
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.core.llms import ChatMessage, ImageBlock, TextBlock, MessageRole
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

#### Set Up API Key for Google
gemini_api = os.getenv("gemini_api_key")

### Initialize Gemini Model

# gemini_pro = Gemini(model_name="gemini-2.0-flash")

gemini_pro = GoogleGenAI(model_name="gemini-2.0-flash", api_key=gemini_api)

# Streamlit UI
st.title("Real-time Object Detection with Gemini")
st.sidebar.write("Click 'Capture' to analyze an image.")

# Webcam capture
img_file_buffer = st.camera_input("Take a picture")

print('hello')

