from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QTextEdit
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import Qt, QThread, pyqtSignal

from core.stt_engine import STTEngine
from core.tts_engine import TTSEngine
from core.controller import Controller


class ListenThread(QThread):
    text_ready = pyqtSignal(str)

    def run(self):
        stt = STTEngine()
        text = stt.listen_once()
        self.text_ready.emit(text)


class AlterWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ALTER - AI Voice Assistant 🤖")
        self.controller = Controller()
        self.tts = TTSEngine()

        self.tts.finished.connect(self.enable_button)

        layout = QVBoxLayout()

        self.avatar_label = QLabel()
        movie = QMovie("assets/avatar.gif")
        self.avatar_label.setMovie(movie)
        movie.start()

        self.chat_box = QTextEdit()
        self.chat_box.setReadOnly(True)

        self.mic_button = QPushButton("🎤 Talk to ALTER")
        self.mic_button.clicked.connect(self.start_listening)

        layout.addWidget(self.avatar_label, alignment=Qt.AlignCenter)
        layout.addWidget(self.chat_box)
        layout.addWidget(self.mic_button)

        self.setLayout(layout)

    def start_listening(self):
        self.mic_button.setEnabled(False)
        self.chat_box.append("🎤 Listening...")

        self.thread = ListenThread()
        self.thread.text_ready.connect(self.process_text)
        self.thread.start()

    def process_text(self, text):
        self.chat_box.append(f"You: {text}")

        reply = self.controller.handle(text)
        self.chat_box.append(f"ALTER: {reply}")

        self.tts.speak(reply)

    def enable_button(self):
        self.mic_button.setEnabled(True)
