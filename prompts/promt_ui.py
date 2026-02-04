from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
import streamlit as st
from embadding_model import document_similarity
load_dotenv()


model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")

st.header('Reasearch tool')
user_input = st.text_input('Enter your promt')

if st.button('Submit'):
    result = model.invoke(user_input)
    st.write(result.content)

