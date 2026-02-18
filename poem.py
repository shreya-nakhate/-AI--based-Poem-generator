


import streamlit as st
import time
from google import genai

def generate_poem(prompt):
    if prompt:
        msg = st.toast("Thinking of words...")
        time.sleep(2)

        msg = st.toast("Crafting your poem...")
        time.sleep(2)

        msg = st.toast("Your poem is ready!", icon="✍️")
        time.sleep(1)

        st.write(f"### Poem about: {prompt}")

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"Write a short creative poem about {prompt}."
        )

        st.write(response.text)


if __name__ == "__main__":
    API_KEY = "AIzaSyBv3e0SKunG3L-MAWLrXrvyyotj2mLVhzU"   # <-- Replace with your real API key

    # Initialize client
    client = genai.Client(api_key=API_KEY)

    # App title
    st.title("AI Poem Generator")

    # Input prompt
    prompt = st.chat_input("Enter a topic for your poem...")

    # Generate poem
    generate_poem(prompt)
