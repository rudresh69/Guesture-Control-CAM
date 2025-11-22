import cv2
import time

class Overlay:
    def __init__(self):
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.fps_start_time = time.time()
        self.fps_counter = 0
        self.fps = 0

    def update_fps(self):
        self.fps_counter += 1
        if (time.time() - self.fps_start_time) > 1:
            self.fps = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = time.time()

    def draw(self, frame, debug_info=None):
        self.update_fps()
        
        # Draw FPS
        cv2.putText(frame, f"FPS: {self.fps}", (10, 30), self.font, 0.7, (0, 255, 0), 2)

        # Draw Debug Info
        if debug_info:
            y = 60
            for key, value in debug_info.items():
                text = f"{key}: {value}"
                cv2.putText(frame, text, (10, y), self.font, 0.6, (0, 255, 255), 1)
                y += 25
        
        return frame
