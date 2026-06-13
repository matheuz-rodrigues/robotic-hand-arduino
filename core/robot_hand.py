from pyfirmata import Arduino, SERVO
import time
import config

class RobotHand:
    def __init__(self, port, finger_mapping):
        self.port = port
        self.mapping = finger_mapping
        self.board = None
        self.last_angles = {name: 0 for name in finger_mapping}
        self.last_sent = {name: 0 for name in finger_mapping}
        self._connect()

    def _connect(self):
        try:
            print(f"Conectando ao Robô na porta {self.port}...")
            self.board = Arduino(self.port)
            for name, pin in self.mapping.items():
                self.board.digital[pin].mode = SERVO
                print(f"Servo '{name}' pronto no pino {pin}.")
        except Exception as e:
            print(f"ERRO DE CONEXÃO ARDUINO: {e}")

    def update_fingers(self, flexions, alpha=0.5, deadband=5):
        """Atualiza a posição dos dedos com base na flexão (0.0 a 1.0)."""
        if not self.board or not flexions:
            return

        for name, flex_val in flexions.items():
            if name not in self.mapping: continue
            
            pin = self.mapping[name]
            
            # 1. Converter flexão (0-1) para ângulo alvo (0-150)
            target_angle = int(flex_val * config.SERVO_MAX_ANGLE)
            
            # 2. Suavização (Low Pass Filter / EMA)
            smooth_angle = int(alpha * target_angle + (1 - alpha) * self.last_angles[name])
            self.last_angles[name] = smooth_angle

            # 3. Lógica de Inversão do Polegar
            final_angle = smooth_angle
            if name == 'polegar' and config.POLEGAR_INVERTIDO:
                final_angle = 180 - smooth_angle

            # 4. Zona de Folga (Deadband)
            if abs(smooth_angle - self.last_sent[name]) >= deadband:
                self._send_raw(pin, final_angle)
                self.last_sent[name] = smooth_angle

    def _send_raw(self, pin, angle):
        # Proteção física
        angle = max(0, min(180, angle))
        self.board.digital[pin].write(angle)
        time.sleep(0.005)

    def close(self):
        if self.board:
            self.board.exit()
