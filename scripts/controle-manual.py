import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pyfirmata import Arduino, SERVO
import time
import config

# Porta serial do Arduino
PORT = config.ARDUINO_PORT
 
# Mapeamento de dedos e pinos (baseado no testar-dedos.py)
DEDOS = {
    1: 10,  # Polegar (ajuste conforme necessário)
    2: 9,   # Indicador
    3: 8,   # Médio
    4: 7,   # Anelar
    5: 6    # Mínimo
}

def setup_board():
    try:
        print(f"Conectando ao Arduino em {PORT}...")
        board = Arduino(PORT)
        
        # Configurar cada pino como SERVO
        for finger_num, pin_num in DEDOS.items():
            board.digital[pin_num].mode = SERVO
            print(f"Dedo {finger_num} configurado no pino {pin_num}.")
            
        return board
    except Exception as e:
        print(f"Erro ao conectar ao Arduino: {e}")
        return None

def main():
    board = setup_board()
    if not board:
        return

    print("\n--- Controle Manual da Mão Robótica ---")
    print("Comandos:")
    print("  Digite o número do dedo (1-5) e o ângulo (0-180)")
    print("  Exemplo: 1 90 (Dedo 1 para 90 graus)")
    print("  Digite 'sair' para encerrar.\n")

    while True:
        try:
            user_input = input("Comando (dedo ângulo): ").strip().lower()
            
            if user_input == 'sair':
                print("Encerrando...")
                break
                
            parts = user_input.split()
            if len(parts) != 2:
                print("Formato inválido! Use: dedo ângulo (ex: 1 90)")
                continue
                
            dedo_idx = int(parts[0])
            angulo = int(parts[1])
            
            if dedo_idx in DEDOS:
                pino = DEDOS[dedo_idx]
                if 0 <= angulo <= 180:
                    # Inverter lógica apenas para o Dedo 1 (Polegar)
                    angulo_final = 180 - angulo if dedo_idx == 1 else angulo
                    
                    print(f"Movendo Dedo {dedo_idx} (Pino {pino}) para {angulo} graus (Enviado: {angulo_final})...")
                    board.digital[pino].write(angulo_final)
                else:
                    print("Ângulo inválido! Use entre 0 e 180.")
            else:
                print("Dedo inválido! Escolha entre 1 e 5.")
                
        except ValueError:
            print("Entrada inválida! Digite números inteiros.")
        except KeyboardInterrupt:
            break

    board.exit()

if __name__ == "__main__":
    main()
