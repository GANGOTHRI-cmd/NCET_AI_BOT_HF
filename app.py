import streamlit as st
from transformeres import pipeline

# Load the summarization model
@st.cache_resource
def load_summarizer():
  return pipeline("Summarization",model="sshleifer/distilbart-cnn-12-6")
