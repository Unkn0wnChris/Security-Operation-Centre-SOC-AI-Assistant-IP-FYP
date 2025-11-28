'''import streamlit as st
#from src.log_analysis import load_logs
from src.summarizer import summarize_alert
from src.triage import triage_alert
from src.remediation import suggest_remediation
from src.mitre_mapper import mitre_mapping
from src.ollama_client import ollama_query





st.title("SOCGPT: AI-Powered SOC Assistant")

uploaded_file = st.file_uploader("Upload a log file")




if uploaded_file:
    logs = uploaded_file.read().decode().splitlines()
    for log in logs:
        st.markdown(f"### Log: {log}")
        st.write(f"🔍 Summary: {summarize_alert(log)}")
        st.write(f"🚦 Severity: {triage_alert(log)}")
        st.write(f"📋 MITRE ATT&CK: {mitre_mapping(log)}")
        st.write(f"🛡️ Remediation: {suggest_remediation(log)}")'''

import streamlit as st
from src.ollama_client import ollama_query
from src.persona import Analyst_Persona
from src.summarizer import summarize_alert
from src.triage import triage_alert
from src.remediation import suggest_remediation
from src.mitre_mapper import MITRE_Mapping

#Configuration and title of the SOC AI assistant 
st.set_page_config(page_title="SOCGPT", layout="wide")

st.title(" SOC AI-Powered Assistant")


# SESSION STATE for chatbot memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "logs" not in st.session_state:
    st.session_state.logs = []

#Sidebar settings
with st.sidebar:
    st.header("Settings")
    Persona = st.selectbox(
        "Select Analyst Persona",
        list(Analyst_Persona.keys())
    )

    st.markdown("Upload Log File")
    uploaded_file = st.file_uploader("Choose log file", type=["txt", "log", "json"])

#Parsing of logs
if uploaded_file:
    file_contents = uploaded_file.read().decode().splitlines()
    st.session_state.logs = file_contents

    st.subheader("Uploaded Logs")
    for log in st.session_state.logs:
        st.code(log)


# AI assistant analysis of logs
if st.session_state.logs:
    st.subheader("AI Log Analysis")

    for log in st.session_state.logs:
        with st.expander(f"Log: {log[:80]}..."):
            st.write("Summary")
            st.write(summarize_alert(log))

            st.write("Severity Triage")
            st.write(triage_alert(log))

            st.write("MITRE ATT&CK Mapping")
            st.write(MITRE_Mapping(log))

            st.write("Recommended Remediation")
            st.write(suggest_remediation(log))


#Chatbot 
st.subheader("SOC GPT Chatbot")

user_message = st.text_input("Ask a question about the logs, investigation steps, or SOC procedures:")

if user_message:
    persona_prompt = Analyst_Persona[Persona]

    full_prompt = f"""
{persona_prompt}

You are assisting a SOC investigation. Here are the logs:
{st.session_state.logs}

User question:
{user_message}
"""

    ai_response = ollama_query(full_prompt)

    # save to session memory
    st.session_state.chat_history.append(("You", user_message))
    st.session_state.chat_history.append(("SOCGPT", ai_response))

# Displaying of chat session
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"** {sender}:** {message}")
    else:
        st.markdown(f"** {sender}:** {message}")



