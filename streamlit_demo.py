from langchain_openai import ChatOpenAI
import streamlit as st

st.sidebar.title("Enter your api key") 
OPENAI_API_KEY = st.sidebar.text_input("enter your open ai key", type="password")
st.title("Ask anything")

if not OPENAI_API_KEY:
    st.info("Enter your open ai key to continue")
    st.stop()

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)

question = st.text_input("Enter query")

if question: 
    res = llm.invoke(question)
    st.write(res.content)
    print("ueuoue")