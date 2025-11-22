import cv2
import mediapipe as mp
import numpy as np

class HandDetector:
    def __init__(self, max_hands=2, detection_con=0.7, track_con=0.5):
        self.max_hands = max_hands
        self.detection_con = detection_con
        self.track_con = track_con
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=self.max_hands,
            min_detection_confidence=self.detection_con,
            min_tracking_confidence=self.track_con
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.results = None

    def find_hands(self, frame, draw=True):
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks:
            for hand_lms in self.results.multi_hand_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(frame, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return frame

    def find_positions(self, frame, hand_no=0):
        lm_list = []
        if self.results.multi_hand_landmarks:
            if hand_no < len(self.results.multi_hand_landmarks):
                my_hand = self.results.multi_hand_landmarks[hand_no]
                h, w, c = frame.shape
                for id, lm in enumerate(my_hand.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
        return lm_list

class FaceDetector:
    def __init__(self, max_faces=1, refine_landmarks=True, detection_con=0.5, track_con=0.5):
        self.max_faces = max_faces
        self.refine_landmarks = refine_landmarks
        self.detection_con = detection_con
        self.track_con = track_con
        
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=self.max_faces,
            refine_landmarks=self.refine_landmarks,
            min_detection_confidence=self.detection_con,
            min_tracking_confidence=self.track_con
        )
        self.mp_draw = mp.solutions.drawing_utils
        self.draw_spec = self.mp_draw.DrawingSpec(thickness=1, circle_radius=1)
        self.results = None

    def find_face_mesh(self, frame, draw=True):
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        self.results = self.face_mesh.process(img_rgb)
        
        if self.results.multi_face_landmarks:
            for face_lms in self.results.multi_face_landmarks:
                if draw:
                    self.mp_draw.draw_landmarks(
                        frame, 
                        face_lms, 
                        self.mp_face_mesh.FACEMESH_TESSELATION,
                        self.draw_spec, 
                        self.draw_spec
                    )
                    # Draw Iris if refined landmarks are enabled
                    if self.refine_landmarks:
                         self.mp_draw.draw_landmarks(
                            frame, 
                            face_lms, 
                            self.mp_face_mesh.FACEMESH_IRISES,
                            self.draw_spec, 
                            self.draw_spec
                        )
        return frame

    def find_positions(self, frame, face_no=0):
        lm_list = []
        if self.results.multi_face_landmarks:
             if face_no < len(self.results.multi_face_landmarks):
                my_face = self.results.multi_face_landmarks[face_no]
                h, w, c = frame.shape
                for id, lm in enumerate(my_face.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id, cx, cy])
        return lm_list
