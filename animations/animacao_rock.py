import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
import config
from core.robot_hand import RobotHand

def main():
    mao = RobotHand(config.ARDUINO_PORT, config.FINGER_MAPPINGS)
    print("🤘 Iniciando animação Rock 'n' Roll!")
    print("Pressione Ctrl+C para encerrar.")
    
    try:
        while True:
            # Estado Rock: Indicador e Minimo levantados (0.0)
            # Medio, Anelar e Polegar fechados (1.0)
            rock = {
                'indicador': 0.0, 
                'minimo': 0.0, 
                'medio': 1.0, 
                'anelar': 1.0, 
                'polegar': 1.0
            }
            
            # Mão completamente fechada
            fechada = {nome: 1.0 for nome in config.FINGER_MAPPINGS}
            
            # Faz a pose do Rock
            mao.update_fingers(rock, alpha=0.5, deadband=1) # Alpha 0.5 para movimento suave
            time.sleep(1.5)
            
            # Fecha a mão
            mao.update_fingers(fechada, alpha=0.5, deadband=1)
            time.sleep(1.5)
            
    except KeyboardInterrupt:
        print("\nAnimação interrompida.")
    finally:
        mao.close()
        print("Motores liberados.")

if __name__ == "__main__":
    main()
