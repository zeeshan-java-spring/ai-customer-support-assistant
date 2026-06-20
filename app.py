
import streamlit as st
from google import genai
from classifier import classify_persona

client = genai.Client(api_key="")

st.title("AI Customer Support Assistant")

query = st.text_input("Enter your question")

if st.button("Submit"):

    if query.strip() == "":
        st.warning("Please enter a question.")

    else:

        persona = classify_persona(client, query)

        st.write("### User Question")
        st.write(query)

        st.write("### Persona")
        st.write(persona)
