import streamlit as st
from pathlib import Path
from tempfile import TemporaryDirectory

from speech_recognition import SpeechRecognizer
from speech_synthesis import SpeechSynthesizer
from voice_assistant import VoiceAssistant

st.set_page_config(
    page_title="Neural Voice Engine",
    layout="wide"
)

st.title("Neural Voice Engine")
st.caption("Local conversational speech intelligence")

@st.cache_resource
def load_recognizer():
    return SpeechRecognizer()

if "assistant" not in st.session_state:
    st.session_state.assistant = VoiceAssistant()

mode = st.sidebar.radio(
    "Execution Mode",
    ["Voice Conversation", "Speech Recognition", "Text to Speech"]
)

if st.sidebar.button("Reset Conversation"):
    st.session_state.assistant.reset()

c1, c2, c3 = st.columns(3)
c1.metric("ASR", "Whisper Tiny")
c2.metric("LLM", "Qwen 2.5")
c3.metric("Inference", "Local")

if mode == "Text to Speech":
    text = st.text_area("Enter text")

    if st.button("Generate Speech"):
        try:
            with TemporaryDirectory() as directory:
                path = Path(directory) / "speech.wav"
                SpeechSynthesizer().synthesize(text, path)
                st.audio(path.read_bytes(), format="audio/wav")
        except Exception as exc:
            st.error(str(exc))
else:
    recording = st.audio_input("Record your voice")

    uploaded = st.file_uploader(
        "Upload audio",
        type=["wav", "mp3", "m4a", "ogg"]
    )

    audio = recording if recording is not None else uploaded

    if audio is not None:
        st.audio(audio.getvalue())

        if st.button("Process Audio", type="primary"):
            try:
                with st.spinner("Processing audio..."):
                    with TemporaryDirectory() as directory:
                        suffix = Path(audio.name).suffix or ".wav"
                        path = Path(directory) / ("input" + suffix)
                        path.write_bytes(audio.getvalue())

                        result = load_recognizer().transcribe(path)

                        st.subheader("Transcription")
                        st.write(result["text"])
                        st.write("Language:", result["language"])

                        st.metric(
                            "Language Detection Confidence",
                            f'{result["confidence"] * 100:.2f}%'
                        )

                        if mode == "Voice Conversation":
                            answer = st.session_state.assistant.respond(
                                result["text"]
                            )

                            st.subheader("AI Response")
                            st.write(answer)

                            output = Path(directory) / "response.wav"

                            SpeechSynthesizer().synthesize(answer, output)

                            st.audio(
                                output.read_bytes(),
                                format="audio/wav"
                            )
            except Exception as exc:
                st.error(str(exc))

st.divider()
st.caption("Faster Whisper | Ollama | Qwen | Streamlit")
