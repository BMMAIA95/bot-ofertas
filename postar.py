import os
import urllib.error
import urllib.parse
import urllib.request

TOKEN = os.environ["TELEGRAM_TOKEN"].strip()
CANAL = os.environ["TELEGRAM_CANAL"].strip()


def enviar(texto):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    dados = urllib.parse.urlencode(
        {"chat_id": CANAL, "text": texto, "parse_mode": "HTML"}
    ).encode()
    try:
        with urllib.request.urlopen(url, dados) as resposta:
            print(resposta.read().decode())
    except urllib.error.HTTPError as erro:
        print("ERRO:", erro.read().decode())
        raise


enviar("✅ Teste: o bot do Código da Oferta está funcionando!")
