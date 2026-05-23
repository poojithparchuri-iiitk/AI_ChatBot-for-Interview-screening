import streamlit as st
from groq import Groq

# 🔑 Paste your Groq API key here
client = Groq(api_key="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")

# Page configuration
st.set_page_config(
    page_title="TalentScout Hiring Assistant",
    page_icon="🤖",
    layout="centered"
)

# UI Title
st.title("🤖 TalentScout Hiring Assistant")

st.write("""
Welcome to **TalentScout**.

I will collect some information and ask technical questions 
based on your **tech stack**.
""")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to TalentScout.\n\nPlease enter your **Full Name**."
        }
    ]

# Function to generate AI response
def generate_response(user_input):

    system_prompt = """
You are an AI Hiring Assistant for a technology recruitment agency.

Your tasks:

1. Collect candidate information step-by-step:
- Full Name
- Email Address
- Phone Number
- Years of Experience
- Desired Position
- Current Location
- Tech Stack

2. After the tech stack is provided, generate 3–5 technical interview questions
for each technology mentioned.

3. Keep responses short, professional, and clear.

4. If the user input is unclear, politely ask for clarification.
"""

    messages = [{"role": "system", "content": system_prompt}]

    for msg in st.session_state.messages:
        messages.append(msg)

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    return response.choices[0].message.content


# Display chat history
for msg in st.session_state.messages:

    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])


# Input box
user_input = st.chat_input("Type your message...")

if user_input:

    # Exit condition
    if user_input.lower() in ["exit", "quit", "stop"]:
        st.chat_message("assistant").write(
            "Thank you for your time. Our recruitment team will review your responses and contact you soon."
        )
        st.stop()

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    # Generate response
    bot_response = generate_response(user_input)

    # Save bot response
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_response}
    )

    st.rerun()