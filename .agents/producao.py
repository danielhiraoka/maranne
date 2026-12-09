"""Chama a API de produção legada do Admin Emori (corte e costura).

A chave vem do .env (EMORI_PRODUCAO_API_KEY), nunca do código. Guia: guias/api-producao-emori.md

Consulta (GET), parâmetros como chave=valor:
    python3 .agents/producao.py recurso=resumo
    python3 .agents/producao.py recurso=pecas referencia=2605084
Escrita (POST) — só com OK do usuário; JSON num arquivo:
    python3 .agents/producao.py --post caminho/do/corpo.json
Windows: py .agents/producao.py ...
"""
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://admin.emori.com.br/controller/api_legado.php"
RAIZ = Path(__file__).resolve().parent.parent


def chave():
    env = RAIZ / ".env"
    if env.exists():
        for linha in env.read_text(encoding="utf-8").splitlines():
            if linha.startswith("EMORI_PRODUCAO_API_KEY="):
                return linha.split("=", 1)[1].strip()
    sys.exit("Falta EMORI_PRODUCAO_API_KEY no .env (peça a chave ao Daniel).")


def main(args):
    # User-Agent próprio: o ModSecurity do servidor recusa (406) o padrão do Python
    headers = {"X-API-Key": chave(), "Accept": "application/json", "User-Agent": "maranne-wiki/1.0"}
    if args and args[0] == "--post":
        corpo = Path(args[1]).read_bytes()
        json.loads(corpo)  # confere que é JSON válido antes de enviar
        headers["Content-Type"] = "application/json"
        req = urllib.request.Request(BASE, data=corpo, headers=headers, method="POST")
    else:
        params = dict(a.split("=", 1) for a in args)
        url = BASE + ("?" + urllib.parse.urlencode(params) if params else "")
        req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            texto = r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        texto = e.read().decode("utf-8")
        print(f"HTTP {e.code}", file=sys.stderr)
    try:
        print(json.dumps(json.loads(texto), ensure_ascii=False, indent=2))
    except ValueError:
        print(texto)


if __name__ == "__main__":
    main(sys.argv[1:])
