from speech_synthesis import SpeechSynthesizer
from voice_pipeline import VoicePipeline

tts = SpeechSynthesizer()

audio = tts.synthesize(
    "What is artificial intelligence?",
    "sample.wav"
)

pipeline = VoicePipeline()
result = pipeline.process(audio)

print("\nTRANSCRIPTION:")
print(result["transcription"])

print("\nAI RESPONSE:")
print(result["answer"])

print("\nGENERATED AUDIO:")
print(result["audio"])

tts.speak(result["answer"])
