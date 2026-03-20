import streamlit as st
import google.generativeai as genai
from PIL import Image

# 1. App Design
st.set_page_config(page_title="ErrorSnap", page_icon="🔧")
st.title("🔧 ErrorSnap: Appliance Fixer")
st.write("Take a picture or upload an image of the error code.")

# 2. Get API key from Streamlit's secure server
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except KeyError:
    st.error("API Key not found in secrets. Please set it in Streamlit Cloud.")
    st.stop()

# 3. Create Tabs for UI design
tab1, tab2 = st.tabs(["📸 Take Picture", "📁 Upload Image"])

with tab1:
    camera_image = st.camera_input("Take a photo of the error screen")

with tab2:
    uploaded_image = st.file_uploader("Upload an image from your gallery", type=["jpg", "jpeg", "png"])

# Logic to choose whichever image the user provided
image_to_process = camera_image if camera_image else uploaded_image

# 4. Core Logic
if image_to_process:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.5-flash')
    img = Image.open(image_to_process)
    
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
