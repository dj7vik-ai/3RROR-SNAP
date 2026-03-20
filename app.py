import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. App Design
st.set_page_config(page_title="ErrorSnap", page_icon="🔧")
st.title("🔧 ErrorSnap: Appliance Fixer")
st.write("Take a picture of the error code on your broken appliance.")

# 2. Get API key from Streamlit's secure server (No typing required!)
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except KeyError:
    st.error("API Key not found in secrets. Please set it in Streamlit Cloud.")
    st.stop()

# 3. Open Camera
picture = st.camera_input("Take a photo of the error screen")

# 4. Core Logic
if picture:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    img = Image.open(picture)
    
    prompt = """
    You are an expert appliance technician. Look at this image carefully. 
    1. Identify the appliance brand and type if visible.
    2. Read the specific error code shown on the screen.
    3. Provide a short, 3-step DIY fix for this exact error in simple English.
    If the image is not an appliance error, politely ask for a better picture.
    """
    
    with st.spinner("Diagnosing the machine..."):
        try:
            response = model.generate_content([prompt, img])
            st.success("Diagnosis Complete!")
            st.write(response.text)
        except Exception as e:
            st.error(f"Error: {e}")