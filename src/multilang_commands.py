class MultiLangCommands:

    def __init__(self):

        self.map = {
            "click": [
                "click", "click karo", "click करें", "mouse click"
            ],

            "right_click": [
                "right click", "right", "right click karo", "दायाँ क्लिक"
            ],

            "double_click": [
                "double click", "double", "double click karo"
            ],

            "scroll_up": [
                "scroll up", "upar scroll", "ऊपर", "upar jao"
            ],

            "scroll_down": [
                "scroll down", "neeche", "down", "neeche scroll"
            ]
        }

    def normalize(self, text):

        text = text.lower()

        for command, phrases in self.map.items():
            for phrase in phrases:
                if phrase in text:
                    return command

        return None