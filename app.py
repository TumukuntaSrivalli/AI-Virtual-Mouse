import cv2
import numpy as np
import pyautogui
import time

from src.camera import Camera
from src.fps import FPS
from src.hand_detector import HandDetector
from src.mouse_controller import MouseController
from src.gesture_recognition import GestureRecognition
from src.utils import Smoothener

from src.whisper_voice import WhisperVoiceController

def draw_ui(frame, fps, hand_count, status):

    cv2.putText(frame, f"FPS: {fps}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.putText(frame, f"Hands: {hand_count}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    cv2.putText(frame, f"Status: {status}", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

def handle_voice_command(text, mouse):

    text = text.lower()

    valid_commands = ["click", "right click", "double", "scroll up", "scroll down"]

    if not any(cmd in text for cmd in valid_commands):
        return   # ignore noise

    if "click" in text:
        mouse.left_click()

    elif "right" in text:
        mouse.right_click()

    elif "double" in text:
        mouse.double_click()

    elif "scroll up" in text:
        mouse.scroll(20)

    elif "scroll down" in text:
        mouse.scroll(-20)
def handle_voice_command(command, mouse):

    print("Command received:", command)

    if command == "click":
        mouse.left_click()

    elif command == "right_click":
        mouse.right_click()

    elif command == "double_click":
        mouse.double_click()

    elif command == "scroll_up":
        mouse.scroll(100)

    elif command == "scroll_down":
        mouse.scroll(-100)

def main():

    camera = Camera()
    fps_counter = FPS()
    hand_detector = HandDetector()
    mouse = MouseController()
    gesture = GestureRecognition()
    smoothener = Smoothener(alpha=0.3)
    voice = WhisperVoiceController(
        lambda text: handle_voice_command(text, mouse)
    )

    voice.start()
    
    screen_width, screen_height = mouse.get_screen_size()
    FRAME_MARGIN = 100
    

    while True:

        frame = camera.read_frame()
        if frame is None:
            break

        h, w, _ = frame.shape

        cv2.rectangle(
            frame,
            (FRAME_MARGIN, FRAME_MARGIN),
            (w - FRAME_MARGIN, h - FRAME_MARGIN),
            (255, 0, 255),
            2
        )

        frame = hand_detector.find_hands(frame)
        landmarks = hand_detector.find_position(frame)

        hand_count = 1 if landmarks else 0
        status = "ACTIVE" if landmarks else "NO HAND"

        if landmarks:

            # LEFT CLICK
            if gesture.is_left_click(landmarks):
                pyautogui.click()
                gesture.last_click_time = time.time()

                cv2.putText(frame, "Left Click", (20, 160),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # RIGHT CLICK
            if gesture.is_right_click(landmarks):
                pyautogui.rightClick()
                gesture.last_click_time = time.time()

                cv2.putText(frame, "Right Click", (20, 200),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            # CURSOR MOVEMENT
            x = landmarks[8][1]
            y = landmarks[8][2]

            screen_x = np.interp(
                x,
                (FRAME_MARGIN, w - FRAME_MARGIN),
                (0, mouse.screen_width)
            )

            screen_y = np.interp(
                y,
                (FRAME_MARGIN, h - FRAME_MARGIN),
                (0, mouse.screen_height)
            )

            smooth_x, smooth_y = smoothener.smooth(screen_x, screen_y)
            mouse.move(smooth_x, smooth_y)

            # DRAG LOGIC
            if gesture.is_drag(landmarks):

                if not mouse.is_dragging:
                    mouse.drag_start()

                cv2.putText(frame, "DRAGGING", (20, 200),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

            else:

                if mouse.is_dragging:
                    mouse.drag_end()

            # SCROLL LOGIC
            if gesture.is_scroll_up(landmarks):
                mouse.scroll(100)
                cv2.putText(frame, "SCROLL UP", (20, 240),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

            elif gesture.is_scroll_down(landmarks):
                mouse.scroll(-100)
                cv2.putText(frame, "SCROLL DOWN", (20, 280),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

            # UI EXTRA INFO
            cv2.circle(frame, (x, y), 12, (0, 255, 255), cv2.FILLED)

            cv2.putText(
                frame,
                f"Index : ({x}, {y})",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

        fps = fps_counter.get_fps()

        draw_ui(frame, fps, hand_count, status)

        cv2.putText(
            frame,
            "AI Virtual Mouse",
            (20, 160),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 0, 0),
            2
        )

        cv2.imshow("AI Virtual Mouse", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()


if __name__ == "__main__":
    main()