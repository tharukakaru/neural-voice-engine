from speech_recognition import SpeechRecognizer
from speech_synthesis import SpeechSynthesizer
from voice_assistant import VoiceAssistant


class VoicePipeline:
    def __init__(self):
        self.recognizer = SpeechRecognizer()
        self.synthesizer = SpeechSynthesizer()
        self.assistant = VoiceAssistant()

    def process(self, audio_path, output="response.wav"):
        transcription = self.recognizer.transcribe(audio_path)

        if not transcription["text"]:
            raise ValueError("No speech detected")

        answer = self.assistant.respond(
            transcription["text"]
        )

        audio = self.synthesizer.synthesize(
            answer, output
        )

        return {
            "transcription": transcription,
            "answer": answer,
            "audio": audio
        }
