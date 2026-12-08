# Step 1 : Import Libraries
from groq import Groq
import streamlit as st
st.title("Tense Generator App")
st.write("Write A Sentence In The Text Box")

# Step 2 : Creating Api Key
key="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"

# Step 3 : Connect To groqoq/llm
client=Groq(api_key=key)
user_input=st.text_input("Enter A Sentence Down Here")

# Step 4 : Generate Response
if st.button("Submit"):
    response=client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=
    [
        {
        "role":"system",
        "content":"act as an teacher, and if the user says an sentence tell it which tence is it tell it in 5 words"


        },
        {
            "role":"user",
            "content":user_input
        }
    ]
    )
    answer=response.choices[0].message.content
    st.success(answer)


