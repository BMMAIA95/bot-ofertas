import json
import urllib.error
import urllib.parse
import urllib.request

termo = urllib.parse.quote("fone bluetooth")
url = f"https://api.mercadolibre.com/sites/MLB/search?q={termo}&limit=5"
pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

try:
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        dados = json.loads(resposta.read().decode())
        itens = dados.get("results", [])
        print("FUNCIONOU. Produtos encontrados:", len(itens))
        for item in itens:
            print("-", item.get("title"), "| R$", item.get("price"))
except urllib.error.HTTPError as erro:
    print("BLOQUEADO. Codigo:", erro.code)
    print(erro.read().decode()[:300])
    raise SystemExit(1)
