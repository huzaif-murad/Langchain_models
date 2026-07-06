from langchain_openai import ChatOpenAI
from langchain_core.prompts import load_prompt
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
model =ChatOpenAI(model='gpt-4',temperature=0.4,max_completion_tokens=100)
st.header('Research Tool')

# user_input=st.text_input('Enter your prompt.')

paper_input=st.selectbox("Select research paper name.",["Attention is all you need","BERT: Pre-training of biderectional tranformers","GPT-3 : Language models are few-shot learners","Diffusion models beats GANs of image synthesis"])

style_input=st.selectbox("Select explanation style",["Beginner-friendly","Code Oriented","Technical","Mathematical"])

length_input=st.selectbox("Select explanation length",["Short","Medium","Long"])

# prompt template

template=load_prompt('template.json')

#filling the placeholder


if st.button('Summarize'):

    chain= template | model
    result=chain.invoke({

    'paper_input':paper_input,
    'style_input':style_input,
    'length_input':length_input

    })
    st.write(result.content)