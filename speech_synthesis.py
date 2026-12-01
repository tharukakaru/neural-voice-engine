from pathlib import Path


class SpeechSynthesizer:
    def __init__(self, rate=175):
        self.rate = rate

    def synthesize(self, text, output="speech.wav"):
        if not text.strip():
            raise ValueError("Text cannot be empty")

        import pyttsx3

        path = Path(output).resolve()

        engine = pyttsx3.init()
        engine.setProperty("rate", self.rate)
        engine.save_to_file(text, str(path))
        engine.runAndWait()

        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError("Audio generation failed")

        return str(path)

    def speak(self, text):
        import pyttsx3

        engine = pyttsx3.init()
        engine.setProperty("rate", self.rate)
        engine.say(text)
        engine.runAndWait()
