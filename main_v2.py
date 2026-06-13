import cv2
import time
import numpy as np
from collections import deque
import config
from core.hand_tracker import HandTracker
from core.robot_hand import RobotHand

def main():
    # Inicializar Câmera
    cap = cv2.VideoCapture(config.CAMERA_INDEX, cv2.CAP_DSHOW)
    cap.set(3, config.FRAME_WIDTH)
    cap.set(4, config.FRAME_HEIGHT)

    # Inicializar Rastreador e Robô
    detector = HandTracker()
    mao_robotica = RobotHand(config.ARDUINO_PORT, config.FINGER_MAPPINGS)

    # Memória para Filtro de Mediana
    buffer_janela = {nome: deque(maxlen=config.MEDIAN_FILTER_SIZE) for nome in config.FINGER_MAPPINGS}
    
    prev_time = 0
    win_name = "Mao Robotica PRO V2"
    cv2.namedWindow(win_name, cv2.WINDOW_NORMAL)

    print("\nSistema PRO Iniciado!")
    print("Controles: [F] Fullscreen, [Q] Sair")

    try:
        while cap.isOpened():
            success, img = cap.read()
            if not success: break

            img = cv2.flip(img, 1) # Espelho
            h, w, _ = img.shape

            # 1. Rastreamento e Ângulos de Junta
            img = detector.find_hands(img)
            lm_list = detector.get_landmarks(img)

            if lm_list:
                # 2. Obter Ângulos Reais (Joint Angles)
                angulos_junta = detector.get_fingers_flexion(lm_list)
                mao_lado = detector.get_handedness()
                
                # 3. Processar Mapeamento e Filtros
                flexoes_normalizadas = {}
                
                for nome, ang in angulos_junta.items():
                    # Adicionar ao buffer de mediana para remover jitter de outliers
                    buffer_janela[nome].append(ang)
                    ang_estavel = np.median(buffer_janela[nome])
                    
                    # Mapear Ângulo -> Porcentagem de Flexão (0.0 a 1.0)
                    if nome == 'polegar':
                        # Polegar: aberto (40+) -> 0, fechado (<20) -> 1
                        val = (ang_estavel - config.THUMB_ANGLE_OPEN) / (config.THUMB_ANGLE_CLOSED - config.THUMB_ANGLE_OPEN)
                    else:
                        # Outros dedos: aberto (175+) -> 0, fechado (<90) -> 1
                        val = (ang_estavel - config.HAND_ANGLE_OPEN) / (config.HAND_ANGLE_CLOSED - config.HAND_ANGLE_OPEN)
                    
                    flexoes_normalizadas[nome] = max(0.0, min(1.0, val))

                # 4. Atualizar Robô (EMA + Deadband já estão dentro de update_fingers)
                mao_robotica.update_fingers(
                    flexoes_normalizadas, 
                    alpha=config.SMOOTHING_FACTOR, 
                    deadband=config.DEADBAND_DEGREES
                )

                # --- Feedback Visual Profissional ---
                def write_text(txt, pos, size=0.8, color=(255, 255, 0), thick=2):
                    cv2.putText(img, txt, pos, cv2.FONT_HERSHEY_SIMPLEX, size, (0, 0, 0), thick + 2)
                    cv2.putText(img, txt, pos, cv2.FONT_HERSHEY_SIMPLEX, size, color, thick)

                write_text(f"MODO PRO V2 | {mao_lado}", (10, 30), size=0.7, color=(0, 255, 255), thick=2)
                
                for i, (nome, flex) in enumerate(flexoes_normalizadas.items()):
                    y_pos = 65 + i*30
                    cor = (int(255*flex), int(255*(1-flex)), 0) # Gradiente Cor
                    write_text(f"{nome.upper()}: {int(flex*100)}%", (10, y_pos), size=0.45, color=(255, 255, 255), thick=1)
                    # Barra
                    cv2.rectangle(img, (140, y_pos - 12), (240, y_pos + 3), (40, 40, 40), -1)
                    cv2.rectangle(img, (140, y_pos - 12), (140 + int(flex*100), y_pos + 3), cor, cv2.FILLED)

            # Calculo e Exibição de FPS
            curr_time = time.time()
            fps = 1 / (curr_time - prev_time)
            prev_time = curr_time
            cv2.putText(img, f"FPS: {int(fps)}", (w - 100, 30), cv2.FONT_HERSHEY_DUPLEX, 0.6, (0, 255, 0), 1)

            # Mostrar Imagem
            cv2.imshow(win_name, img)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('f'):
                is_full = cv2.getWindowProperty(win_name, cv2.WND_PROP_FULLSCREEN)
                cv2.setWindowProperty(win_name, cv2.WND_PROP_FULLSCREEN, 
                                     cv2.WINDOW_NORMAL if is_full == cv2.WINDOW_FULLSCREEN else cv2.WINDOW_FULLSCREEN)

    except KeyboardInterrupt:
        print("\nInterrompido pelo usuário.")
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
        mao_robotica.close()
        print("Recursos liberados. Até logo!")

if __name__ == "__main__":
    main()
