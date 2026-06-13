import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
import math
import config
from core.robot_hand import RobotHand

def main():
    # Inicializar Robô usando a estrutura modular
    mao = RobotHand(config.ARDUINO_PORT, config.FINGER_MAPPINGS)
    
    print("🌊 Iniciando animação de onda ('Tchau')...")
    print("Pressione Ctrl+C para encerrar.")
    
    t = 0
    # Ordem dos dedos para a onda
    nomes_dedos = ['polegar', 'indicador', 'medio', 'anelar', 'minimo']
    
    try:
        while True:
            flexoes = {}
            for i, nome in enumerate(nomes_dedos):
                # A função Seno cria um movimento suave de vai e vem
                # i * 0.8 cria o atraso (delay) entre um dedo e outro (o efeito de onda)
                onda = (math.sin(t - i * 0.8) + 1) / 2
                flexoes[nome] = onda
            
            # Enviar para o robô
            # Alpha alto (0.8) para o movimento ser bem responsivo
            # Deadband baixo (1) para a onda ser bem fluida e milimétrica
            mao.update_fingers(flexoes, alpha=0.8, deadband=1)
            
            # Velocidade da animação
            t += 0.15 
            time.sleep(0.03)
            
    except KeyboardInterrupt:
        print("\nAnimação interrompida.")
    finally:
        # Fechar conexão com segurança
        mao.close()
        print("Motores liberados. Até logo!")

if __name__ == "__main__":
    main()
