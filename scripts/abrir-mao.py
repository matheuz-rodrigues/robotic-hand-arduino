import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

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
        
        print("Posicionando todos os dedos em 0 graus (Mão Aberta)...")
        
        for pino in PINOS:
            board.digital[pino].mode = SERVO
            # Se for o pino 10 (Polegar), enviar 180 para abrir (já que 0 é fechado agora)
            angulo_comando = 180 if pino == 10 else 0
            board.digital[pino].write(angulo_comando)
            print(f"Pino {pino} movido para {angulo_comando}.")
            
        print("\nPronto! Todos os servos estão travados em 0 graus.")
        print("Você pode ajustar a mecânica dos dedos agora.")
        input("\nPressione ENTER para encerrar o script e liberar os motores...")
        
        board.exit()
        print("Encerrado.")
        
    except Exception as e:
        print("\nERRO DE CONEXÃO!")
        print(f"Detalhe: {e}")
        print("\n--- DICA ---")
        print("O erro 'Acesso Negado' ou 'PermissionError' significa que OUTRO script")
        print("ainda está usando o Arduino. Feche todos os outros terminais do Python")
        print("e pare qualquer script que esteja rodando antes de tentar novamente.")

if __name__ == "__main__":
    main()
