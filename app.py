import streamlit as st
import anthropic

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

st.title("My First AI Chat")

# 1. Create a memory store the first time the app loads
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2. Redraw the whole conversation on screen every rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 3. The chat box pinned to the bottom
if prompt := st.chat_input("Say something"):

    # store and show what the user just typed
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # 4. send the ENTIRE history to Claude, not just the new message
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1000,
                messages=st.session_state.messages,
            )
            answer = response.content[0].text
            st.write(answer)

    # remember Claude's reply so it's included next turn
    st.session_state.messages.append({"role": "assistant", "content": answer})