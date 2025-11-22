import cv2
import math
import time
import sys
import pyautogui
from camera import CameraSource
from detectors import HandDetector, FaceDetector
from gestures import GestureEngine, GazeController
from controller import ActionMapper
from ui import Overlay

def main():
    # Initialize components
    print("Initializing Camera...")
    cam = CameraSource(src=0, width=640, height=480).start()
    
    print("Initializing Detectors...")
    hand_detector = HandDetector(max_hands=1)
    face_detector = FaceDetector(max_faces=1)
    
    print("Initializing Logic...")
    gesture_engine = GestureEngine()
    screen_w, screen_h = pyautogui.size()
    gaze_controller = GazeController(screen_w, screen_h)
    action_mapper = ActionMapper()
    overlay = Overlay()
    
    print("Starting Main Loop. Press 'Esc' to quit.")
    
    # Safety: Fail-safe corner
    pyautogui.FAILSAFE = False 

    try:
        while True:
            # 1. Capture
            frame = cam.read()
            if frame is None:
                continue

            # 2. Detect
            frame = hand_detector.find_hands(frame)
            frame = face_detector.find_face_mesh(frame)
            
            hand_lms = hand_detector.find_positions(frame)
            face_lms = face_detector.find_positions(frame)
            
            debug_info = {}
            
            # 3. Process Gestures & Actions
            
            # --- Gaze Control ---
            gaze_point = gaze_controller.get_gaze_point(face_lms, cam.width, cam.height)
            if gaze_point:
                gx, gy = gaze_point
                action_mapper.move_mouse(gx, gy)
                debug_info['Gaze'] = f"{gx}, {gy}"
            
            # --- Hand Gestures ---
            if hand_lms:
                # Check Pinch (Click)
                is_pinching, info = gesture_engine.is_pinching(hand_lms)
                # Debug print
                if info:
                    dist = math.hypot(info[2]-info[0], info[3]-info[1])
                    print(f"Pinch Dist: {dist:.1f}")

                if is_pinching:
                    action_mapper.click()
                    cx = (info[0] + info[2]) // 2
                    cy = (info[1] + info[3]) // 2
                    cv2.circle(frame, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                    debug_info['Gesture'] = "PINCH (Click)"
                
                # Check Open Palm (Hover/Reset)
                is_open = gesture_engine.is_open_palm(hand_lms)
                if is_open:
                    debug_info['Gesture'] = "OPEN PALM"

            # 4. Render Overlay
            frame = overlay.draw(frame, debug_info)
            
            # 5. Display
            cv2.imshow("Gesture Control MVP", frame)
            
            # 6. Exit / Toggle
            key = cv2.waitKey(1)
            if key == 27: # Esc
                break
                
    except KeyboardInterrupt:
        print("Interrupted by user.")
    finally:
        print("Cleaning up...")
        cam.stop()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
