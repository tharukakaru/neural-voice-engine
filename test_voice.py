import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from speech_recognition import SpeechRecognizer
from speech_synthesis import SpeechSynthesizer
from voice_assistant import VoiceAssistant


class MockSpeechModel:
    def transcribe(self, path, beam_size=5):
        return (
            [SimpleNamespace(text="Hello world")],
            SimpleNamespace(
                language="en",
                language_probability=0.99
            )
        )


class TestVoiceEngine(unittest.TestCase):

    def test_transcription(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "sample.wav"
            path.touch()

            recognizer = SpeechRecognizer(
                model=MockSpeechModel()
            )

            result = recognizer.transcribe(path)

            self.assertEqual(
                result["text"], "Hello world"
            )
            self.assertEqual(result["language"], "en")

    def test_missing_audio(self):
        recognizer = SpeechRecognizer(
            model=MockSpeechModel()
        )

        with self.assertRaises(FileNotFoundError):
            recognizer.transcribe("missing.wav")

    def test_empty_speech(self):
        with self.assertRaises(ValueError):
            SpeechSynthesizer().synthesize("")

    def test_empty_message(self):
        with self.assertRaises(ValueError):
            VoiceAssistant().respond("")

    def test_reset_memory(self):
        assistant = VoiceAssistant()
        assistant.history.append({"role": "user"})
        assistant.reset()
        self.assertEqual(assistant.history, [])


if __name__ == "__main__":
    unittest.main()
