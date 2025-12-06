import speech_recognition as sr

class STTEngine:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.mic = sr.Microphone()

    def listen_once(self):
        print("🎤 Listening...")
        with self.mic as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.6)
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio, language="en-IN")
            print("🗣 You said:", text)
            return text
        except sr.UnknownValueError:
            print("🤷 Didn't catch that")
            return ""
        except sr.RequestError as e:
            print("❌ STT Error:", e)
            return ""
