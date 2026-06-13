# Configurações do Projeto Mão Robótica
import serial.tools.list_ports

def auto_detect_arduino_port():
    ports = list(serial.tools.list_ports.comports())
    for p in ports:
        desc = p.description.lower()
        if 'arduino' in desc or 'ch340' in desc or 'serial' in desc or 'usb' in desc:
            return p.device
    
    if ports:
        return ports[0].device
    return 'COM3' # Fallback

# --- Hardware ---
ARDUINO_PORT = auto_detect_arduino_port()
print(f"[*] Porta do Arduino selecionada: {ARDUINO_PORT}")

# Mapeamento de Dedos -> Pinos do Arduino
FINGER_MAPPINGS = {
    'polegar': 10,
    'indicador': 9,
    'medio': 8,
    'anelar': 7,
    'minimo': 6
}

# --- Controle de Servos ---
SERVO_MIN_ANGLE = 0
SERVO_MAX_ANGLE = 170 
POLEGAR_INVERTIDO = True 

# --- Filtros e Estabilidade ---
SMOOTHING_FACTOR = 0.5 
DEADBAND_DEGREES = 3  
MEDIAN_FILTER_SIZE = 5 # Janela para o filtro de mediana (Ímpar)

# --- Visão Computacional (Configurações) ---
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# --- Visão Computacional (Ângulos de Junta) ---
# Intervalo de ângulos da mão em graus (Aproximado)
HAND_ANGLE_OPEN = 175   # Dedo reto
HAND_ANGLE_CLOSED = 80  # Dedo dobrado
THUMB_ANGLE_OPEN = 40   # Polegar longe da mão
THUMB_ANGLE_CLOSED = 15 # Polegar encostado
