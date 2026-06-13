import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
import config
from core.robot_hand import RobotHand

def main():
    mao = RobotHand(config.ARDUINO_PORT, config.FINGER_MAPPINGS)
    print("🔢 Iniciando animação de Contagem (1 a 5)...")
    print("Pressione Ctrl+C para encerrar.")
    
    # Ordem da contagem
    dedos = ['indicador', 'medio', 'anelar', 'minimo', 'polegar']
    
    try:
        while True:
            # 1. Fecha a mão toda (flexão = 1.0)
            flexoes = {nome: 1.0 for nome in config.FINGER_MAPPINGS}
            mao.update_fingers(flexoes, alpha=1.0, deadband=0)
            time.sleep(1.5) # Espera 1.5s com a mão fechada
            
            # 2. Abre um dedo por vez (flexão = 0.0)
            for dedo in dedos:
                flexoes[dedo] = 0.0
                mao.update_fingers(flexoes, alpha=1.0, deadband=0)
                time.sleep(0.8) # Tempo entre cada dedo levantar
            
            # 3. Mantém a mão aberta por 2 segundos antes de reiniciar
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\nAnimação interrompida.")
    finally:
        mao.close()
        print("Motores liberados.")

if __name__ == "__main__":
    main()
