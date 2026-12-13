import subprocess
import platform
from datetime import datetime

# Lista de alvos para monitorar (IPs locais ou domínios/DNS)
DISPOSITIVOS = [
    {"nome": "Gateway / Roteador Principal", "ip": "192.168.15.1"},
    {"nome": "DNS Google (Teste Internet)", "ip": "8.8.8.8"},
    {"nome": "DNS Cloudflare (Backup)", "ip": "1.1.1.1"},
    {"nome": "Câmera IP Entrada (Exemplo)", "ip": "192.168.1.5150"},
]


def verificar_ping(ip: str) -> bool:
    """Envia 1 pacote ICMP (ping) para verificar se o host responde."""
    parametro = "-n" if platform.system().lower() == "windows" else "-c"
    comando = ["ping", parametro, "1", ip]

    resultado = subprocess.run(
        comando,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return resultado.returncode == 0


def executar_monitoramento():
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linhas_log = [f"=== Relatório de Disponibilidade ({agora}) ===\n"]

    print(linhas_log[0].strip())

    for item in DISPOSITIVOS:
        online = verificar_ping(item["ip"])
        status = "ONLINE " if online else "OFFLINE (ALERTA)"
        linha = f"[{status}] {item['nome']} ({item['ip']})"

        print(linha)
        linhas_log.append(linha + "\n")

    # Salva o histórico em um arquivo de log
    with open("historico_rede.log", "a", encoding="utf-8") as arquivo:
        arquivo.writelines(linhas_log)
        arquivo.write("-" * 45 + "\n")


if __name__ == "__main__":
    executar_monitoramento()