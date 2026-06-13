import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pyfirmata
from pyfirmata import Arduino, SERVO
import time
import config

PORT = config.ARDUINO_PORT

# Pinos dos servos (baseado no testar-dedos.py)
PINOS = [10, 9, 8, 7, 6]

def main():
    try:
        print(f"Conectando ao Arduino em {PORT}...")
        board = Arduino(PORT)
        
        print("Posicionando todos os dedos em 180 graus (Mão Fechada)...")
        
        for pino in PINOS:
            board.digital[pino].mode = SERVO
            # Se for o pino 10 (Polegar), enviar 0 para fechar (já que 180 é aberto agora)
            angulo_comando = 0 if pino == 10 else 180
            board.digital[pino].write(angulo_comando)
            print(f"Pino {pino} movido para {angulo_comando}.")
            
        print("\nPronto! Todos os servos estão travados em 180 graus.")
        print("Você pode ajustar a mecânica dos dedos agora.")
        input("\nPressione ENTER para encerrar o script e liberar os motores...")
        
        board.exit()
        print("Encerrado.")
        
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    main()
