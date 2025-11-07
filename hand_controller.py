# hand_controller.py

import cv2
import mediapipe as mp
import numpy as np

class HandController:
    def __init__(self, threshold=10, buffer_size=5):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(max_num_hands=1)
        self.mp_draw = mp.solutions.drawing_utils
        self.threshold = threshold
        self.buffer_size = buffer_size

        # Buffers for smoothing
        self.x_buffer = []
        self.y_buffer = []

    def smooth_position(self, x, y):
        """Apply moving average smoothing"""
        self.x_buffer.append(x)
        self.y_buffer.append(y)

        if len(self.x_buffer) > self.buffer_size:
            self.x_buffer.pop(0)
        if len(self.y_buffer) > self.buffer_size:
            self.y_buffer.pop(0)

        return sum(self.x_buffer) / len(self.x_buffer), sum(self.y_buffer) / len(self.y_buffer)

    def get_hand_direction(self, frame):
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(frame_rgb)

        direction = None

        if result.multi_hand_landmarks:
            for hand_lms in result.multi_hand_landmarks:
                # Draw landmarks
                self.mp_draw.draw_landmarks(frame, hand_lms, self.mp_hands.HAND_CONNECTIONS)

                # Get wrist landmark (ID 0)
                wrist = hand_lms.landmark[self.mp_hands.HandLandmark.WRIST]
                h, w, _ = frame.shape
                raw_x = wrist.x * w
                raw_y = wrist.y * h

                # Smooth position
                smoothed_x, smoothed_y = self.smooth_position(raw_x, raw_y)

                # Detect horizontal movement
                diff_x = smoothed_x - getattr(self, 'last_x', smoothed_x)
                if abs(diff_x) > self.threshold:
                    direction = "RIGHT" if diff_x > 0 else "LEFT"

                # Detect vertical movement
                diff_y = smoothed_y - getattr(self, 'last_y', smoothed_y)
                if abs(diff_y) > self.threshold:
                    direction = "DOWN" if diff_y > 0 else "UP"

                self.last_x = smoothed_x
                self.last_y = smoothed_y

        return direction, frame