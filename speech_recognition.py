from pathlib import Path


class SpeechRecognizer:
    def __init__(self, model_size="tiny", model=None):
        if model is None:
            from faster_whisper import WhisperModel

            model = WhisperModel(
                model_size,
                device="cpu",
                compute_type="int8"
            )

        self.model = model

    def transcribe(self, path):
        if not Path(path).is_file():
            raise FileNotFoundError(path)

        segments, info = self.model.transcribe(
            str(path),
            beam_size=5
        )

        return {
            "text": " ".join(
                segment.text.strip()
                for segment in segments
            ).strip(),
            "language": info.language,
            "confidence": info.language_probability
        }
