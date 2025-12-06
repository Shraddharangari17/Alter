import os
import webbrowser

class Automation:
    def __init__(self):
        self.commands = {
            "open youtube": lambda: webbrowser.open("https://www.youtube.com"),
            "open google": lambda: webbrowser.open("https://www.google.com"),
            "open browser": lambda: webbrowser.open("https://www.google.com"),
            "close browser": self.close_browser,
            "shutdown": self.shutdown_system,
        }

    def close_browser(self):
        try:
            os.system("taskkill /IM chrome.exe /F")  # Windows default
            return "Browser closed."
        except:
            return "I couldn't close the browser."

    def shutdown_system(self):
        os.system("shutdown /s /t 5")
        return "Shutting down in 5 seconds!"

    def handle_automation(self, text: str) -> str:
        text = text.lower()
        for command, action in self.commands.items():
            if command in text:
                try:
                    result = action()
                    return result if result else f"Done! ({command})"
                except Exception:
                    return "I couldn't complete that action."
        return "I can automate many tasks soon. Tell me what to add!"
