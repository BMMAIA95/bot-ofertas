import json
import os
import random
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TOKEN = os.environ["TELEGRAM_TOKEN"].strip()
CANAL = os.environ["TELEGRAM_CANAL"].strip()
MANUAL = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"

FUSO = ZoneInfo("America/Sao_Paulo")
HORA_INICIO = 7     # começa às 7h
HORA_FIM = 17       # não posta a partir das 17h
INTERVALO = timedelta(minutes=80)  # 1h20m entre posts

FRASES = [
    "🔥 Oferta imperdível!",
    "💥 Achado do dia!",
    "⚡ Olha essa oferta!",
    "🛒 Garimpei essa pra você!",
    "🎯 Oferta boa, corre conferir!",
]
RODAPE = "ℹ️ Link de afiliado. Preço e estoque podem mudar."


def carregar_links():
    with open("links.txt", encoding="utf-8") as f:
        linhas = [l.strip() for l in f]
    return [l for l in linhas if l and not l.startswith("#")]


def carregar_estado():
    try:
        with open("estado.json", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"postados": [], "ultimo": None}


def salvar_estado(estado):
    with open("estado.json", "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=2, ensure_ascii=False)


def enviar(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    dados = urllib.parse.urlencode({"chat_id": CANAL, "text": texto}).encode()
    try:
        with urllib.request.urlopen(url, dados, timeout=30) as resposta:
            print("Enviado:", resposta.status)
    except urllib.error.HTTPError as erro:
        print("ERRO:", erro.read().decode())
        raise


def main():
    agora = datetime.now(FUSO)
    estado = carregar_estado()
    pendentes = [l for l in carregar_links() if l not in estado["postados"]]

    if not pendentes:
        print("Fila vazia: adicione links no links.txt.")
        return

    if not MANUAL:
        if not (HORA_INICIO <= agora.hour < HORA_FIM):
            print("Fora do horário (7h às 17h).")
            return
        if estado["ultimo"]:
            passou = agora - datetime.fromisoformat(estado["ultimo"])
            if passou < INTERVALO:
                print("Ainda não deu o intervalo de 1h20m.")
                return

    link = pendentes[0]
    enviar(f"{random.choice(FRASES)}\n\n👉 {link}\n\n{RODAPE}")

    estado["postados"].append(link)
    estado["ultimo"] = agora.isoformat()
    salvar_estado(estado)
    print("Restam na fila:", len(pendentes) - 1)


main()
