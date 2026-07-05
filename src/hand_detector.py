import cv2
import mediapipe as mp


class HandDetector:

    def __init__(
        self,
        mode=False,
        max_hands=1,
        detection_confidence=0.7,
        tracking_confidence=0.7
    ):

        self.mode = mode
        self.max_hands = max_hands

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=self.mode,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

        self.drawer = mp.solutions.drawing_utils

        self.results = None

        self.landmark_list = []

    def find_hands(self, frame, draw=True):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb)

        if self.results.multi_hand_landmarks:

            for hand in self.results.multi_hand_landmarks:

                if draw:

                    self.drawer.draw_landmarks(
                        frame,
                        hand,
                        self.mp_hands.HAND_CONNECTIONS
                    )

        return frame

    def find_position(self, frame, hand_no=0, draw=True):

        self.landmark_list = []

        if self.results.multi_hand_landmarks:

            hand = self.results.multi_hand_landmarks[hand_no]

            h, w, c = frame.shape

            for idx, lm in enumerate(hand.landmark):

                cx = int(lm.x * w)
                cy = int(lm.y * h)

                self.landmark_list.append([idx, cx, cy])

                if draw:

                    cv2.circle(frame, (cx, cy), 6, (255, 0, 255), cv2.FILLED)

                    cv2.putText(
                        frame,
                        str(idx),
                        (cx + 5, cy - 5),
                        cv2.FONT_HERSHEY_PLAIN,
                        1,
                        (0, 255, 0),
                        1
                    )

        return self.landmark_list