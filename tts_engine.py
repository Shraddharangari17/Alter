import pyttsx3
from PyQt5.QtCore import QObject, pyqtSignal
import time

class TTSEngine(QObject):
    finished = pyqtSignal()

    def __init__(self):
        super().__init__()
        print("🔊 TTS Ready!")

    def speak(self, text: str):
        print("ALTER Speaking:", text)
        try:
            engine = pyttsx3.init()  # NEW ENGINE EVERY TIME ✔
            engine.setProperty("rate", 160)
            engine.setProperty("volume", 1.0)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
            del engine
            time.sleep(0.1)  # Small cooldown ✔
        except Exception as e:
            print("TTS ERROR:", e)

        self.finished.emit()
