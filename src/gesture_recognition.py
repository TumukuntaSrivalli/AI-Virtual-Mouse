import math

class GestureRecognition:

    def __init__(self):
        import time

        self.last_click_time = 0
        self.cooldown = 0.5 
        self.click_threshold = 40  # adjust if needed

    def distance(self, p1, p2):

        x1, y1 = p1
        x2, y2 = p2

        return math.hypot(x2 - x1, y2 - y1)

    def is_left_click(self, landmarks):
        import time
        if time.time() - self.last_click_time < self.cooldown:
            return False
        
        # Index tip (8), Middle tip (12)
        if len(landmarks) < 13:
            return False

        index = (landmarks[8][1], landmarks[8][2])
        middle = (landmarks[12][1], landmarks[12][2])

        dist = self.distance(index, middle)

        return dist < self.click_threshold

    def is_right_click(self, landmarks):

        # Thumb tip (4), Index tip (8)
        if len(landmarks) < 9:
            return False

        thumb = (landmarks[4][1], landmarks[4][2])
        index = (landmarks[8][1], landmarks[8][2])

        dist = self.distance(thumb, index)

        return dist < self.click_threshold
    
    def is_drag(self, landmarks):

    # Thumb + Pinky close (gesture example)
        thumb = (landmarks[4][1], landmarks[4][2])
        pinky = (landmarks[20][1], landmarks[20][2])

        dist = self.distance(thumb, pinky)

        return dist < self.click_threshold


    def is_scroll_up(self, landmarks):

        # Index finger up (simplified)
        index_tip = landmarks[8][2]
        index_pip = landmarks[6][2]

        return index_tip < index_pip


    def is_scroll_down(self, landmarks):

        index_tip = landmarks[8][2]
        index_pip = landmarks[6][2]

        return index_tip > index_pip