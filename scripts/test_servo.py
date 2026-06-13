import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pyfirmata import Arduino, SERVO
import pyfirmata
import time
import argparse
import config

PORT = config.ARDUINO_PORT

# Mapeamento baseado em controle-manual.py
DEDOS = {
    1: 10,  # Polegar
    2: 9,   # Indicador
    3: 8,   # Médio
    4: 7,   # Anelar
    5: 6    # Mínimo
}

def test_pin(board, pin, delay=1.0):
    board.digital[pin].mode = SERVO
    for ang in (0, 90, 180, 90):
        print(f"Enviando {ang}° para pino {pin}")
        board.digital[pin].write(ang)
        time.sleep(delay)

def main():
    parser = argparse.ArgumentParser(description='Testa um servo no pino especificado ou por índice de dedo (1-5).')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--pin', type=int, help='Número do pino digital (ex: 8)')
    group.add_argument('--dedo', type=int, choices=range(1,6), help='Índice do dedo (1-5)')
    parser.add_argument('--delay', type=float, default=1.0, help='Delay entre movimentos em segundos')
    args = parser.parse_args()

    try:
        print(f"Conectando ao Arduino em {PORT}...")
        board = Arduino(PORT)
    except Exception as e:
        print(f"Erro ao conectar: {e}")
        return

    if args.dedo:
        pin = DEDOS[args.dedo]
    else:
        pin = args.pin

    try:
        test_pin(board, pin, delay=args.delay)
    finally:
        board.exit()

if __name__ == '__main__':
    main()
