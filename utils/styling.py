import streamlit as st
import base64
import os

def get_image_base64(image_path):
    """Convert image to base64 string"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        st.error(f"Background image not found at {image_path}")
        return None

def load_f1_theme():
    # Get the background image as base64
    background_image = get_image_base64("files/background.jpg")
    
    if background_image:
        background_css = f"""
        .stApp {{
            background-image: url('data:image/jpeg;base64,{background_image}');
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        """
    else:
        background_css = """
        .stApp {
            background-color: #0d0d0d;
        }
        """
    
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
    
    {background_css}
    
    * {{
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
    }}
    
    body {{ 
        color: white; 
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
    }}
    
    .stChatMessage {{ 
        border-radius: 15px; 
        padding: 15px; 
        margin-bottom: 10px; 
        background: linear-gradient(135deg, rgba(255, 0, 0, 0.2), rgba(0, 0, 0, 0.8));
        backdrop-filter: blur(15px);
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
        font-size: 16px;
        border: 1px solid rgba(255, 0, 0, 0.3);
        box-shadow: 0 4px 15px rgba(255, 0, 0, 0.2);
        transition: all 0.3s ease;
    }}
    
    .stChatMessage:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(255, 0, 0, 0.3);
    }}
    
    /* User message specific styling */
    .stChatMessage:has(div[style*="color:red"]) {{
        background: linear-gradient(135deg, rgba(255, 0, 0, 0.3), rgba(0, 0, 0, 0.9));
        border-color: rgba(255, 0, 0, 0.5);
        margin-left: 20px;
    }}
    
    /* Bot message specific styling */
    .stChatMessage:has(div[style*="color:white"]) {{
        background: linear-gradient(135deg, rgba(0, 150, 255, 0.2), rgba(0, 0, 0, 0.8));
        border-color: rgba(0, 150, 255, 0.3);
        margin-right: 20px;
    }}
    
    .stTitle {{
        background-color: rgba(0, 0, 0, 0.8);
        padding: 10px;
        border-radius: 10px;
        backdrop-filter: blur(10px);
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 2px;
    }}
    
    h1, h2, h3, h4, h5, h6 {{
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }}
    
    .stTextInput, .stTextArea, .stSelectbox {{
        font-family: 'Orbitron', 'F1 Turbo', 'Arial', sans-serif !important;
    }}
    
    /* Typing animation styles */
    .dot {{
        display: inline-block;
        animation: typing 1.4s infinite;
        opacity: 0;
        font-weight: bold;
        font-size: 18px;
        margin-left: 2px;
    }}
    
    .dot:nth-child(2) {{
        animation-delay: 0.2s;
    }}
    
    .dot:nth-child(3) {{
        animation-delay: 0.4s;
    }}
    
    .dot:nth-child(4) {{
        animation-delay: 0.6s;
    }}
    
    @keyframes typing {{
        0%, 20% {{
            opacity: 0;
            transform: translateY(0);
        }}
        50% {{
            opacity: 1;
            transform: translateY(-3px);
        }}
        100% {{
            opacity: 0;
            transform: translateY(0);
        }}
    }}
    </style>
    """, unsafe_allow_html=True)
