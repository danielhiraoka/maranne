import json, sys, urllib.request, urllib.parse, time
from pathlib import Path
tok = [l.split("=",1)[1].strip().strip('"') for l in Path("/Users/danielhiraoka/Projetos/Maranne/.env").read_text().splitlines() if l.startswith("BAGY_TOKEN=")][0]
def call(method, path, body=None):
    req = urllib.request.Request("https://api.dooca.store" + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "Accept": "application/json", "User-Agent": "maranne-wiki"})
    for t in range(9):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504): time.sleep(2 + 3*t); continue
            raise RuntimeError(f"{e.code} {e.read()[:500]}")
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(3 + 5*t); continue
    raise RuntimeError("falhou apos 5 tentativas: " + path)
if __name__ == "__main__":
    print(json.dumps(call(sys.argv[1], sys.argv[2], json.loads(sys.argv[3]) if len(sys.argv) > 3 else None), ensure_ascii=False)[:6000])
