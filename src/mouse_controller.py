import pyautogui
from screeninfo import get_monitors


class MouseController:

    def __init__(self):

        monitor = get_monitors()[0]

        self.screen_width = monitor.width
        self.screen_height = monitor.height

        self.is_dragging = False

    def get_screen_size(self):
        return self.screen_width, self.screen_height

    def move(self, x, y):
        pyautogui.moveTo(x, y)

    def left_click(self):
        pyautogui.click()

    def right_click(self):
        pyautogui.rightClick()

    def double_click(self):
        pyautogui.doubleClick()

    def drag_start(self):
        pyautogui.mouseDown()
        self.is_dragging = True

    def drag_end(self):
        pyautogui.mouseUp()
        self.is_dragging = False

    def scroll(self, amount):
        pyautogui.scroll(amount)

    def left_click(self):
        pyautogui.click()

    def right_click(self):
        pyautogui.rightClick()

    def double_click(self):
        pyautogui.doubleClick()

    def scroll(self, amount):
        pyautogui.scroll(amount)

    def scroll(self, amount):
        pyautogui.scroll(amount)