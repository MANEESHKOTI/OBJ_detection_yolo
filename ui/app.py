import streamlit as st
import requests
from PIL import Image
import os
import time

st.title("YOLOv8 Object Detection")

# Get API URL from environment variable
API_URL = os.getenv("API_URL", "http://api:8000/detect")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
confidence = st.slider("Confidence Threshold", 0.0, 1.0, 0.25, 0.05)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image.', use_container_width=True)
    st.write("")
    
    if st.button("Detect Objects"):
        with st.spinner("Detecting..."):
            files = {"image": uploaded_file.getvalue()}
            data = {"confidence_threshold": confidence}
            
            try:
                response = requests.post(API_URL, files=files, data=data)
                
                if response.status_code == 200:
                    st.success("Detection complete!")
                    result_data = response.json()
                    
                    # Display the annotated image if it exists in the shared volume
                    annotated_img_path = "/app/output/last_annotated.jpg"
                    
                    # Add a slight delay to ensure the file system synced the newly written image
                    time.sleep(0.5)
                    
                    if os.path.exists(annotated_img_path):
                        annotated_image = Image.open(annotated_img_path)
                        st.image(annotated_image, caption='Annotated Image.', use_container_width=True)
                    else:
                        st.warning("Annotated image file not found in output directory.")
                        
                    st.subheader("Summary")
                    st.json(result_data.get("summary", {}))
                    
                    st.subheader("Detections")
                    st.json(result_data.get("detections", []))
                else:
                    st.error(f"Error during detection. Status code: {response.status_code}")
                    st.write(response.text)
            except requests.exceptions.RequestException as e:
                st.error(f"Error communicating with API: {e}")
