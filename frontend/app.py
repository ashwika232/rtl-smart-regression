import streamlit as st
import pandas as pd
import sys
import os

# Add parent directory to path to enable imports from agent and backend modules
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
sys.path.insert(0, project_root)

from agent.verification_agent import verification_agent

df = pd.read_csv(os.path.join(project_root, "data", "rtl_verification_dataset.csv"))

st.title("AI RTL Verification Assistant")

index = st.slider("Select Verification Run",0,len(df)-1)

if st.button("Analyze Run"):

    verification_agent(index)