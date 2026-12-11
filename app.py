"""Browser chat interface. Run with:  streamlit run app.py"""

import logging

import streamlit as st
from openai import OpenAIError

from chatbot import FAQChatbot

logger = logging.getLogger("faq_chatbot")

st.set_page_config(page_title="FAQ Assistant", page_icon="💬")


@st.cache_resource
def get_bot_config():
    # Validates the FAQ file and API client once at startup.
    return FAQChatbot()


try:
    base_bot = get_bot_config()
except OpenAIError:
    st.error("OpenAI API key not found. Copy `.env.example` to `.env` and add your key.")
    st.stop()
except (OSError, ValueError) as e:
    st.error(f"Could not load the FAQ file: {e}")
    st.stop()

# Each browser session gets its own conversation history.
if "bot" not in st.session_state:
    st.session_state.bot = FAQChatbot(client=base_bot.client)
    st.session_state.messages = []

bot: FAQChatbot = st.session_state.bot

st.title(f"💬 {bot.business_name}")
st.caption("Ask me anything about our opening hours, menu, services and more.")

with st.sidebar:
    st.subheader("Try asking")
    for item in bot.data["faqs"][:5]:
        st.markdown(f"- {item['question']}")
    if st.button("Clear chat"):
        bot.reset()
        st.session_state.messages = []
        st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Type your question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = bot.ask(question)
            except OpenAIError as e:
                # Full details go to the terminal; the customer sees a friendly message.
                logger.error("API request failed: %s: %s", type(e).__name__, e)
                answer = "Sorry, I'm having trouble connecting right now. Please try again shortly."
        st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
