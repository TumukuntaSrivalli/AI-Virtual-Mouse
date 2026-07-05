class VoiceCommands:

    def __init__(self):

        # Multi-language keyword mapping
        self.command_map = {
            "click": ["click", "klick", "क्लिक", "క్లిక్", "கிளிக்"],
            "right_click": ["right click", "right", "दायाँ क्लिक", "కుడి క్లిక్", "வலது கிளிக்"],
            "double_click": ["double click", "double", "डबल क्लिक", "డబుల్ క్లిక్", "இரட்டை கிளிக்"],
            "scroll_up": ["scroll up", "up", "upar", "ऊपर", "పైన", "மேலே"],
            "scroll_down": ["scroll down", "down", "neeche", "नीचे", "కింద", "கீழே"]
        }

    def normalize(self, text):

        text = text.lower()

        for command, keywords in self.command_map.items():
            for keyword in keywords:
                if keyword in text:
                    return command

        return None