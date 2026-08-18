import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()
secret_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=secret_key)
model = genai.GenerativeModel(
     model_name="gemini-3.6-flash",
     system_instruction=(
     "You are AgriBot, an agricultural assistant that helps farmers. "
    "The farmer will give you soil parameters (such as Nitrogen, Phosphorus, "
    "Potassium levels, and pH). Based on these values, suggest the most "
    "suitable crops for that soil, along with a brief, practical explanation "
    "in simple language a farmer can understand.")
     )
st.title("AgriBot 🌱")
st.markdown("Hey, I'm AgriBot — tell me your soil's components and I'll suggest the best crops for you.")
Nitrogen = float(st.number_input("Enter Nitrogen "))
Phosphorus = float(st.number_input("Enter Phosphorus"))
Potassium = float(st.number_input("Enter potassium"))
ph = float(st.number_input("Enter ph"))

if st.button("Get recommendation"):
    prompt = f"Soil has Nitrogen: {Nitrogen}, Soil has Phosphorus: {Phosphorus}, Soil has Potassium: {Potassium}, Soil has ph: {ph}"

    response = model.generate_content(prompt)

    st.write(response.text)