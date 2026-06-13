# Braço Robótico Controlado por Visão Computacional (Mão Robótica com MediaPipe e Arduino)

Este projeto utiliza **Visão Computacional** e **Arduino** para controlar uma mão robótica impressa em 3D. Através da webcam, o sistema identifica os movimentos da sua mão e replica os mesmos movimentos na mão robótica em tempo real!

## 🚀 Funcionalidades

*   **Rastreamento de Mão em Tempo Real:** Utiliza a biblioteca **MediaPipe** da Google para mapear 21 pontos da mão com alta precisão e baixa latência.
*   **Controle Proporcional dos Dedos:** O sistema calcula a angulação de cada dedo da sua mão e converte para ângulos precisos nos servomotores, permitindo movimentos parciais e fluidos.
*   **Comunicação com Arduino (PyFirmata):** Não é necessário enviar código C++ complexo para o Arduino. A biblioteca PyFirmata permite controlar os servos diretamente pelo código Python.
*   **Filtros de Suavização:** Implementação de filtros (EMA e Mediana) para evitar "tremedeiras" (*jitter*) nos servomotores, garantindo um movimento mais natural.
*   **Fácil Configuração:** Todas as configurações de hardware (Porta do Arduino, Pinos, Limites de Ângulo) estão centralizadas no arquivo `config.py`.

## 🛠️ Hardware Necessário

*   1x Placa Arduino (Uno, Nano, Mega, etc.)
*   5x Servomotores (ex: SG90, MG90S, etc.) para os 5 dedos.
*   1x Mão robótica impressa em 3D (ex: projeto InMoov ou similar).
*   1x Webcam.
*   Fonte de alimentação externa para os servomotores (Não alimente os 5 motores diretamente pelo 5V do Arduino!).

## ⚙️ Esquema de Ligação Padrão

Por padrão, o projeto mapeia os dedos para os seguintes pinos digitais do Arduino (que devem suportar PWM):

| Dedo | Pino |
|---|---|
| Polegar | 10 |
| Indicador | 9 |
| Médio | 8 |
| Anelar | 7 |
| Mínimo | 6 |

*(Você pode alterar este mapeamento no arquivo `config.py`)*

## 📂 Estrutura do Projeto

```
mao-robotica-mediapipe/
├── main_v2.py          # Aplicação principal (interface com câmera e visão computacional)
├── config.py           # Configurações centralizadas (pinos, portas, filtros, ângulos)
├── requirements.txt    # Dependências Python
├── core/                # Módulos principais
│   ├── hand_tracker.py    # Rastreamento da mão e cálculo de ângulos com MediaPipe
│   └── robot_hand.py       # Controle dos servomotores via PyFirmata
├── animations/          # Animações pré-programadas para demonstração
│   ├── onda.py
│   ├── animacao_rock.py
│   ├── animacao_contagem.py
│   └── animacao_teclado.py
└── scripts/             # Scripts utilitários para testes e calibração
    ├── abrir-mao.py
    ├── fechar-mao.py
    ├── controle-manual.py
    ├── test_servo.py
    └── testar-dedos.py
```

## 💻 Instalação e Configuração

### 1. Preparando o Arduino
Para que o Python consiga controlar o Arduino, você precisa gravar o firmware *StandardFirmata*:
1. Abra a **Arduino IDE**.
2. Vá em `Arquivo` -> `Exemplos` -> `Firmata` -> `StandardFirmata`.
3. Selecione a placa e a porta correta em `Ferramentas`.
4. Clique em **Carregar** (Upload).
5. Após o carregamento, você pode fechar a Arduino IDE.

> 💡 O firmware fica salvo permanentemente na memória do Arduino. **Esse passo só precisa ser feito uma vez** — nas próximas vezes, basta conectar o Arduino via USB e executar o script Python normalmente.

### 2. Configurando o Ambiente Python
É recomendado usar **Python 3.9** ou superior.
Recomenda-se criar um ambiente virtual (venv) para instalar as dependências.

Abra o terminal/cmd na pasta do projeto e instale as bibliotecas necessárias:
```bash
pip install -r requirements.txt
```

### 3. Ajustando a Configuração
Boa notícia: **Você não precisa configurar a porta manualmente!**
O sistema foi atualizado para detectar automaticamente a porta USB onde o seu Arduino está conectado (seja `'COM3'`, `'COM4'`, ou no Linux/Mac).

*Caso você tenha vários dispositivos conectados e ele escolha o errado, ou queira fixar sempre o mesmo Arduino, edite a linha `ARDUINO_PORT = auto_detect_arduino_port()` no arquivo `config.py` e substitua por uma porta fixa, ex: `ARDUINO_PORT = 'COM3'`.*

## ▶️ Como Executar

A forma principal de execução é através do `main_v2.py`, que contém a lógica mais atualizada, organizada em classes e com interface gráfica aprimorada.

### Passo a passo

1. **Conecte o Arduino** ao computador via USB (com o firmware *StandardFirmata* já gravado, conforme a seção de instalação).
2. **Ligue a alimentação externa** dos servomotores (não dependa do 5V do Arduino).
3. **Ative o ambiente virtual** (se estiver usando um):
   ```bash
   # Windows
   venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```
4. **Abra um terminal na raiz do projeto** (pasta onde está o `main_v2.py`) e execute:
   ```bash
   python main_v2.py
   ```
5. Aguarde a mensagem `[*] Porta do Arduino selecionada: COMx` no terminal e a abertura da janela `Mao Robotica PRO V2` com a imagem da webcam.
6. **Posicione sua mão** na frente da câmera. Os pontos da mão (landmarks) e a porcentagem de flexão de cada dedo aparecerão na tela, e a mão robótica deve replicar o movimento em tempo real.

### Controles da janela
| Tecla | Ação |
|---|---|
| `Q` | Fecha a aplicação e libera a câmera/servos |
| `F` | Alterna entre janela normal e tela cheia |

### Solução de problemas comuns
*   **`ERRO DE CONEXÃO ARDUINO`**: verifique se o Arduino está conectado, se o firmware *StandardFirmata* foi gravado corretamente e se nenhuma outra aplicação (incluindo a Arduino IDE ou outro script Python) está usando a porta serial.
*   **Porta serial incorreta**: se houver vários dispositivos USB conectados, defina manualmente `ARDUINO_PORT` em `config.py` (ex: `ARDUINO_PORT = 'COM5'`).
*   **Câmera não abre / janela preta**: troque o valor de `CAMERA_INDEX` em `config.py` (ex: de `0` para `1`) caso você tenha mais de uma webcam.
*   **Dedos tremendo (jitter)**: ajuste `SMOOTHING_FACTOR`, `DEADBAND_DEGREES` e `MEDIAN_FILTER_SIZE` em `config.py` para suavizar mais o movimento.

### Animações (`animations/`)
Animações pré-programadas para demonstração. Execute a partir da raiz do projeto:
```bash
python animations/onda.py             # Aceno de "tchau"
python animations/animacao_rock.py    # Pose de "rock 'n' roll"
python animations/animacao_contagem.py  # Contagem de 1 a 5 com os dedos
python animations/animacao_teclado.py   # Simula dedos digitando
```

### Scripts utilitários (`scripts/`)
Usados para testes, calibração e controle manual. Execute a partir da raiz do projeto:
*   `scripts/test_servo.py` / `scripts/testar-dedos.py`: Testa os servos individualmente ou em sequência para verificar as ligações.
*   `scripts/abrir-mao.py` / `scripts/fechar-mao.py`: Força a abertura ou o fechamento total da mão (útil para calibração mecânica).
*   `scripts/controle-manual.py`: Permite digitar no terminal qual dedo mover e para qual ângulo.

## 🤝 Como Contribuir
Contribuições são bem-vindas! Sinta-se à vontade para abrir uma *Issue* se encontrar problemas ou um *Pull Request* para melhorias (ex: suporte a controle de 2 mãos simultaneamente, adição de novos gestos, etc.).

## 📝 Licença
Este projeto é de uso livre. Aproveite e modifique como desejar!
