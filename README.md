Network Sentinel 📡
English | Português

A lightweight, cross-platform Python CLI tool for real-time network monitoring. It continuously checks the connectivity status of defined targets (like your local router, Google DNS, and Cloudflare) and displays a color-coded status dashboard in your terminal.

🚀 Features
Cross-Platform: Automatically detects if you are running Windows, Linux, or macOS and adjusts ping commands accordingly.

Real-Time Monitoring: Refreshes connection status every 5 seconds.

Visual Feedback: Uses ANSI color codes (Green for Online, Red for Offline) for quick status assessment.

Zero Dependencies: Uses only Python standard libraries—no pip install required.

📋 Prerequisites
Python 3.x installed.

Terminal or Command Prompt access.

🛠️ Usage
Save the script as network_sentinel.py.

Open your terminal.

Run the script:

Bash

python network_sentinel.py
To stop the monitoring, press Ctrl + C.

⚙️ Configuration
You can easily add or remove devices to monitor by editing the TARGETS list inside the script:

Python

TARGETS = [
    {"name": "Local Router", "ip": "your local IP"},
    {"name": "Google DNS", "ip": "8.8.8.8"},
    {"name": "Internal Server", "ip": "10.0.0.5"} # Add your own devices here
]
Network Sentinel 📡 (Português)
Uma ferramenta leve de linha de comando (CLI) em Python para monitoramento de rede em tempo real. O script verifica continuamente o status de conectividade de alvos definidos (como seu roteador local, DNS do Google e Cloudflare) e exibe um painel de status colorido no terminal.

🚀 Funcionalidades
Multi-Plataforma: Detecta automaticamente se você está usando Windows, Linux ou macOS e ajusta os comandos de ping adequadamente.

Monitoramento em Tempo Real: Atualiza o status da conexão a cada 5 segundos.

Feedback Visual: Usa códigos de cor ANSI (Verde para Online, Vermelho para Offline) para visualização rápida.

Sem Dependências Externas: Utiliza apenas as bibliotecas padrão do Python—não é necessário usar pip install.

📋 Pré-requisitos
Python 3.x instalado.

Acesso ao Terminal ou Prompt de Comando.

🛠️ Como Usar
Salve o script como network_sentinel.py.

Abra seu terminal.

Execute o script:

Bash

python network_sentinel.py
Para parar o monitoramento, pressione Ctrl + C.

⚙️ Configuração
Você pode adicionar ou remover dispositivos para monitorar editando a lista TARGETS dentro do código:

Python

TARGETS = [
    {"name": "Roteador Local", "ip": "seu IP local"},
    {"name": "Google DNS", "ip": "8.8.8.8"},
    {"name": "Servidor Interno", "ip": "10.0.0.5"} # Adicione seus dispositivos aqui
]
