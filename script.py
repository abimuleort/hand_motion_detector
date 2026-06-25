import cv2 
import mediapipe as mp

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

def correr_reconocimiento_de_manos():
    camara = cv2.VideoCapture(index=0)
    with mp_hands.Hands(
        model_complexity=0,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    ) as hands:
        while camara.isOpened():
            success, frame=camara.read()
            if not success:
                print("Frame vacio")
                continue
            frame_rgb=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            resultados = hands.process(frame_rgb)
            if resultados.multi_hand_landmarks:
                for hand_landmarks in resultados.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        image = frame,
                        landmark_list = hand_landmarks,
                        connections = mp_hands.HAND_CONNECTIONS,
                        landmark_drawing_spec = mp_drawing_styles.get_default_hand_landmarks_style(),
                        connection_drawing_spec = mp_drawing_styles.get_default_hand_connections_style(),
                    )
            cv2.imshow("Detector de manos", cv2.flip(frame, 1))
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        camara.release()
        cv2.destroyAllWindows()  
correr_reconocimiento_de_manos()