
from datetime import datetime
import webbrowser

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class EDITH(App):

    def build(self):
        self.title = "EDITH AI"

        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=10
        )

        layout.add_widget(Label(
            text="EDITH - PERSONAL AI",
            font_size=25
        ))

        self.chat = TextInput(
            text="EDITH: Hello! I am ready.",
            readonly=True
        )
        layout.add_widget(self.chat)

        self.message = TextInput(
            hint_text="Talk to EDITH...",
            multiline=False,
            size_hint_y=None,
            height=50
        )
        layout.add_widget(self.message)

        button = Button(
            text="SEND",
            size_hint_y=None,
            height=50
        )
        button.bind(on_press=self.send)
        layout.add_widget(button)

        return layout

    def send(self, instance):
        text = self.message.text.strip().lower()

        if not text:
            return

        if text == "hello":
            answer = "Hello! How can I help?"

        elif "time" in text:
            answer = datetime.now().strftime("%I:%M %p")

        elif "date" in text:
            answer = datetime.now().strftime("%d-%m-%Y")

        elif "your name" in text:
            answer = "I am EDITH, your AI assistant."

        elif "google" in text:
            webbrowser.open("https://google.com")
            answer = "Opening Google."

        else:
            answer = "My AI brain is coming soon!"

        self.chat.text += (
            "\nYOU: " + text +
            "\nEDITH: " + answer + "\n"
        )

        self.message.text = ""


if __name__ == "__main__":
    EDITH().run()
