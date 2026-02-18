import streamlit as st
import pandas as pd 
import time
from google import genai

def cook_food(prompt):
    if prompt:
        msg = st.toast("Getting started...")
        time.sleep(2)
        msg = st.toast("Narating...")
        time.sleep(2)
        msg = st.toast("Ready!", icon="🥞")
        time.sleep(2)
        st.write(f"So you want to create a poetry {prompt} today.")
        time.sleep(1)
        st.write("Here is the poem.")
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=f"Create a poem on {prompt} that is soothing, heart touching, add appropriate emojis in each line and create an image as thumbnail.")
        st.write(response.text)

# a function to pull up images goes here
# I will write this function later 

if __name__=="__main__":
    API_KEY = "AIzaSyA4RmsPgDUSKz3FNt1SdRCc7R9tg5DJzfk"   # YOUR API
    # initialize the client
    client = genai.Client(api_key=API_KEY)
    # title 
    st.title("Poetry Generator")
    prompt = st.chat_input("Which Poem?")
    cook_food(prompt)