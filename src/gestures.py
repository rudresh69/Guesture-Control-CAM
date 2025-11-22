import math
import numpy as np

class GestureEngine:
    def __init__(self):
        pass

    def calculate_distance(self, p1, p2):
        x1, y1 = p1[1], p1[2]
        x2, y2 = p2[1], p2[2]
        length = math.hypot(x2 - x1, y2 - y1)
        return length, [x1, y1, x2, y2]

    def is_pinching(self, lm_list, thumb_tip_id=4, index_tip_id=8, threshold=40):
        if len(lm_list) < 21:
            return False, None
        
        p1 = lm_list[thumb_tip_id]
        p2 = lm_list[index_tip_id]
        
        length, info = self.calculate_distance(p1, p2)
        
        if length < threshold:
            return True, info
        return False, info

    def is_open_palm(self, lm_list):
        # Simple logic: check if all fingers are extended
        # This is a placeholder for more robust logic
        if len(lm_list) < 21:
            return False
        
        fingers = []
        tip_ids = [8, 12, 16, 20]
        
        # Thumb (check x coordinates for right hand)
        if lm_list[4][1] > lm_list[3][1]:
            fingers.append(1)
        else:
            fingers.append(0)
            
        # 4 Fingers
        for id in tip_ids:
            if lm_list[id][2] < lm_list[id - 2][2]:
                fingers.append(1)
            else:
                fingers.append(0)
                
        if fingers.count(1) == 5:
            return True
        return False

class GazeController:
    def __init__(self, screen_w, screen_h):
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.prev_x, self.prev_y = 0, 0
        self.smoothing = 5 # Smoothing factor

    def get_gaze_point(self, face_lm_list, frame_w, frame_h):
        # Simple implementation using nose tip (landmark 1) for now
        # In a real gaze system, we'd use iris centers
        if not face_lm_list:
            return None
        
        # Nose tip
        nose_pt = face_lm_list[1]
        nx, ny = nose_pt[1], nose_pt[2]
        
        # Map to screen coordinates
        # We need a calibration or a defined active area to map properly
        # For MVP, let's use the center of the frame as the center of the screen
        # and scale movement
        
        # Sensitivity
        sens = 1.5
        
        # Normalize
        norm_x = (nx - frame_w / 2) / (frame_w / 2)
        norm_y = (ny - frame_h / 2) / (frame_h / 2)
        
        # Map to screen
        screen_x = self.screen_w / 2 + (norm_x * self.screen_w * sens)
        screen_y = self.screen_h / 2 + (norm_y * self.screen_h * sens)
        
        # Clamp
        screen_x = max(0, min(self.screen_w, screen_x))
        screen_y = max(0, min(self.screen_h, screen_y))
        
        # Smooth
        curr_x = self.prev_x + (screen_x - self.prev_x) / self.smoothing
        curr_y = self.prev_y + (screen_y - self.prev_y) / self.smoothing
        
        self.prev_x, self.prev_y = curr_x, curr_y
        
        return int(curr_x), int(curr_y)
