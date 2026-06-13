import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
import random
import config
from core.robot_hand import RobotHand

def main():
    mao = RobotHand(config.ARDUINO_PORT, config.FINGER_MAPPINGS)
    print("⌨️ Iniciando animação 'Digitando no Teclado'...")
    print("Pressione Ctrl+C para encerrar.")
    
    try:
        while True:
            # Gera níveis aleatórios de flexão (de 0.3 a 0.8) para simular dedos batendo em teclas
            flexoes = {nome: random.uniform(0.3, 0.8) for nome in config.FINGER_MAPPINGS}
            
            # Atualiza bem rápido e sem suavização para simular cliques (alpha = 1.0)
            mao.update_fingers(flexoes, alpha=1.0, deadband=1)
            
            # Espera um tempo muito curto e aleatório entre "tecladas"
            time.sleep(random.uniform(0.05, 0.15))
            
    except KeyboardInterrupt:
        print("\nAnimação interrompida.")
    finally:
        mao.close()
        print("Motores liberados.")

if __name__ == "__main__":
    main()
