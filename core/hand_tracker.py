import cv2
import mediapipe as mp
import math

class HandTracker:
    def __init__(self, max_hands=1, detection_con=0.7, track_con=0.5):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=detection_con,
            min_tracking_confidence=track_con
        )
        self.mp_draw = mp.solutions.drawing_utils

    def find_hands(self, img, draw=True):
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(img_rgb)
        
        if self.results.multi_hand_landmarks and draw:
            for hand_lms in self.results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(img, hand_lms, self.mp_hands.HAND_CONNECTIONS)
        return img

    def get_landmarks(self, img, hand_idx=0):
        lms = []
        h, w, _ = img.shape
        if self.results.multi_hand_landmarks:
            my_hand = self.results.multi_hand_landmarks[hand_idx]
            for id, lm in enumerate(my_hand.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lms.append((cx, cy))
        return lms

    def get_handedness(self, hand_idx=0):
        if self.results.multi_handedness:
            return self.results.multi_handedness[hand_idx].classification[0].label
        return "Unknown"

    def get_angle(self, p1, p2, p3):
        """Calcula o ângulo em p2 dado os pontos p1, p2, p3."""
        try:
            a = math.hypot(p2[0]-p3[0], p2[1]-p3[1])
            b = math.hypot(p1[0]-p3[0], p1[1]-p3[1])
            c = math.hypot(p1[0]-p2[0], p1[1]-p2[1])
            # Lei dos Cossenos: b^2 = a^2 + c^2 - 2ac * cos(B)
            # cos(B) = (a^2 + c^2 - b^2) / (2ac)
            angle = math.acos((a**2 + c**2 - b**2) / (2 * a * c))
            return math.degrees(angle)
        except:
            return 180.0

    def get_fingers_flexion(self, lms):
        """Retorna a flexão de cada dedo calculada por ângulos reais de junta."""
        if not lms:
            return None

        # Ângulos das juntas principais (PIP) - (Knuckle, Middle, Tip)
        def calc_finger_angle(base_idx, mid_idx, tip_idx):
            return self.get_angle(lms[base_idx], lms[mid_idx], lms[tip_idx])

        # Polegar (Angulo entre o 'pote' do polegar e a base do indicador)
        # Pontos: 2 (base), 3 (junta), 4 (ponta). Vamos usar a abertura em relação ao ponto 5.
        angP = self.get_angle(lms[5], lms[2], lms[4])

        return {
            'polegar':   angP, 
            'indicador': calc_finger_angle(5, 6, 8),
            'medio':     calc_finger_angle(9, 10, 12),
            'anelar':    calc_finger_angle(13, 14, 16),
            'minimo':    calc_finger_angle(17, 18, 20)
        }
