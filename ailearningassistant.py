import streamlit as st 
from google import genai
from google.genai import types
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_paramstypes.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(model="gemini-3-flash-preview",content=contents,config=config_params)
        return response.text
    except Exception as e:
        return f"Error {str(e)}"

def setup_ui():
    st.title("AI Teaching Assistant")
    st.write("Welcome! you can ask me anything about various subjects")
    user_setup=st.text.text_input("Enter your question here: ")

    if user_input:
        st.write(f"Your question : {user_input}")
        response=generate_response(user_input)
        st.write(f"AI answer : {response}")

    else:
        st.write("Please enter a question to ask")

if __name__=="__main__":
    setup_ui()