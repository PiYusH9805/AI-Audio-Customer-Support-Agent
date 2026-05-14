import streamlit as st
import requests
import base64

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.set_page_config(
    page_title="Audio Support Agent",
    layout="wide"
)

st.title("Audio Customer Support Agent")

# ---------------- TEXT CHAT ---------------- #

st.subheader("Text Chat")

user_input = st.text_input(
    "Ask your question"
)

if st.button("Send"):

    if user_input.strip() != "":

        with st.spinner("Generating response..."):

            response = requests.post(
                "http://localhost:8000/chat/text",
                json={"text": user_input}
            )

            if response.status_code == 200:

                data = response.json()

                st.success(data["response"])

                st.session_state.chat_history.append(
                    ("User", user_input)
                )

                st.session_state.chat_history.append(
                    ("Assistant", data["response"])
                )

            else:

                st.error("Text Chat Failed")

                st.write(response.text)

    else:

        st.warning("Please enter a question.")

st.divider()

# ---------------- AUDIO CHAT ---------------- #

st.subheader("Enhanced Audio Chat")

uploaded_audio = st.file_uploader(
    "Upload Audio",
    type=["wav", "mp3"]
)

if uploaded_audio:

    if st.button("Process Audio"):

        with st.spinner("Processing audio..."):

            files = {
                "audio": uploaded_audio
            }

            response = requests.post(
                "http://localhost:8000/chat/audio",
                files=files
            )

            if response.status_code == 200:

                data = response.json()

                audio_bytes = base64.b64decode(
                    data["audio_response"]
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.audio(audio_bytes)

                    processing_sec = round(
                        data['processing_time_ms'] / 1000,
                        2
                    )

                    st.write(
                        f"Processing Time: {processing_sec} sec"
                    )

                with col2:

                    st.markdown("### Transcript")

                    st.write(
                        f"User: "
                        f"{data['transcript']['user_input']}"
                    )

                    st.markdown("### User Input")

                    st.info(
                        data['transcript']['user_input']
                    )

                    st.markdown("### Agent Response")

                    st.success(
                        data['transcript']['agent_response']
                    )

                st.session_state.chat_history.append(
                    (
                        "User",
                        data['transcript']['user_input']
                    )
                )

                st.session_state.chat_history.append(
                    (
                        "Assistant",
                        data['transcript']['agent_response']
                    )
                )

            else:

                st.error("Audio Processing Failed")

                st.write(response.text)

st.divider()

# ---------------- CHAT HISTORY ---------------- #

st.subheader("Chat History")

for role, message in st.session_state.chat_history:

    if role == "User":

        st.markdown(f"**You:** {message}")

    else:

        st.markdown(f"**Assistant:** {message}")