from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class SensitivityApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        self.width_input = TextInput(
            hint_text="Screen width in pixels, for example 720",
            input_filter="int",
            multiline=False,
            size_hint=(1, 0.2),
        )

        button = Button(text="Show Sensitivity", size_hint=(1, 0.2))
        button.bind(on_press=self.calculate)

        self.result = Label(text="Result will appear here", font_size=20)

        layout.add_widget(self.width_input)
        layout.add_widget(button)
        layout.add_widget(self.result)
        return layout

    def calculate(self, instance):
        text = self.width_input.text.strip()

        if not text:
            self.result.text = "Please enter the screen width first"
            return

        width = int(text)

        if width < 300 or width > 4000:
            self.result.text = "Please enter a realistic width, between 300 and 4000"
            return

        # Simple estimate: smaller screens get higher sensitivity.
        # You can change these numbers to suit your own taste.
        base = 100 - (width - 720) / 20
        base = max(40, min(100, base))

        general = int(base)
        red_dot = int(base - 5)
        two_x = int(base - 10)
        four_x = int(base - 15)
        awm = int(base - 25)

        self.result.text = (
            "General: " + str(general) + "\n"
            "Red Dot: " + str(red_dot) + "\n"
            "2x Scope: " + str(two_x) + "\n"
            "4x Scope: " + str(four_x) + "\n"
            "AWM Scope: " + str(awm)
        )


if __name__ == "__main__":
    SensitivityApp().run()
