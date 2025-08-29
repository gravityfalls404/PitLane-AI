import streamlit as st
from services import agent
from utils import load_f1_theme
import time

st.set_page_config(page_title="F1 Chat", page_icon="🏎️", layout="wide")

# Apply F1 theme
load_f1_theme()

st.title("🏁 Formula 1 Chat")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "is_typing" not in st.session_state:
    st.session_state["is_typing"] = False

# Display messages
for msg in st.session_state["messages"]:
    st.markdown(msg, unsafe_allow_html=True)

# Show typing indicator if bot is typing
if st.session_state["is_typing"]:
    typing_html = """
    <div class="stChatMessage" style="margin-right: 20px;">
        <div style="color: #00aaff;">
            <span>Bot is typing</span>
            <span class="dot">.</span>
            <span class="dot">.</span>
            <span class="dot">.</span>
        </div>
    </div>
    """
    st.markdown(typing_html, unsafe_allow_html=True)

# Input
query = st.chat_input("Ask me about Formula 1...")

if query:
    # Add user message immediately
    st.session_state["messages"].append(f"<div style='color:red'>You: {query}</div>")
    
    # Set typing state to True
    st.session_state["is_typing"] = True
    
    # Rerun to show user message and typing indicator
    st.rerun()

# Process response if typing is active
if st.session_state["is_typing"] and st.session_state["messages"]:
    # Get the last user message
    last_user_message = None
    for msg in reversed(st.session_state["messages"]):
        if "color:red" in msg:
            last_user_message = msg.split("You: ")[1].split("</div>")[0]
            break
    
    if last_user_message:
        # Simulate processing time for better UX
        time.sleep(0.5)
        
        # Get response from agent
        response = agent.invoke(last_user_message)
        
        # Add bot response
        st.session_state["messages"].append(f"<div style='color:white'>Bot: {response}</div>")
        
        # Set typing to False
        st.session_state["is_typing"] = False
        
        # Rerun to show the complete conversation
        st.rerun()