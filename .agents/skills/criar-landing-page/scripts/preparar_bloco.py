"""Confere e prepara um bloco de HTML para colar na Bagy.

Uso:
  python preparar_bloco.py <arquivo.html> [--teste saida.js]

O que faz:
  1. Troca acentos e simbolos por codigo ASCII (&#233; no HTML, \\u00e9 no
     script). A Bagy ja estragou acentos colados; ASCII puro nao quebra.
     O arquivo e regravado no lugar.
  2. Confere: um so <div id="...-root"> por fora, <style> e <script> dentro
     dele, script com trava contra rodar duas vezes (data-on), nada de
     position:fixed sem aviso, tamanho do bloco.
  3. Com --teste, grava um .js para colar no navegador (javascript_tool) e
     ver o bloco no site de verdade, sem mexer na loja.
"""
import json
import re
import sys
from pathlib import Path


def para_ascii(texto):
    partes = re.split(r"(<script\b[^>]*>.*?</script>)", texto, flags=re.S | re.I)
    out = []
    for p in partes:
        if p.lower().startswith("<script"):
            out.append("".join(c if ord(c) < 128 else "\\u%04x" % ord(c) for c in p))
        else:
            out.append("".join(c if ord(c) < 128 else "&#%d;" % ord(c) for c in p))
    return "".join(out)


def conferir(texto):
    avisos = []
    sem_coment = re.sub(r"<!--.*?-->", "", texto, flags=re.S).strip()
    m = re.match(r'<div id="([a-z0-9-]+-root)"', sem_coment)
    if not m:
        avisos.append('O bloco deve comecar com <div id="<prefixo>-root"> (depois do comentario).')
    else:
        raiz = m.group(1)
        if not sem_coment.endswith("</div>"):
            avisos.append("O bloco deve terminar com o </div> da raiz %s." % raiz)
        if 'getAttribute("data-on")' not in texto and "getAttribute('data-on')" not in texto:
            avisos.append("Falta a trava data-on no script (a Bagy pode rodar o bloco duas vezes).")
    if "<!--" not in texto[:200]:
        avisos.append("Falta o comentario no topo: o que faz, pagina, de que depende, como desligar, versao.")
    if "position:fixed" in texto.replace(" ", "") :
        avisos.append("Tem position:fixed: conferir no celular se nao cobre o WhatsApp/selo do Google.")
    if re.search(r"\$\{|`", texto):
        avisos.append("Tem crase ou ${ }: atrapalha o teste com String.raw (troque por aspas).")
    return avisos


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    arq = Path(sys.argv[1])
    texto = arq.read_text(encoding="utf-8")
    novo = para_ascii(texto)
    if novo != texto:
        arq.write_text(novo, encoding="utf-8")
        print("Acentos convertidos para ASCII em", arq)
    for a in conferir(novo):
        print("AVISO:", a)
    print("Tamanho: %.1f KB" % (len(novo.encode()) / 1024))

    if "--teste" in sys.argv:
        saida = Path(sys.argv[sys.argv.index("--teste") + 1])
        js = (
            "(function(){var h=%s;var m=document.querySelector('main')||document.body;"
            "m.innerHTML=h;m.querySelectorAll('script').forEach(function(o){var n=document.createElement('script');"
            "n.textContent=o.textContent;o.replaceWith(n)});window.scrollTo(0,0);return 'ok'})()"
        ) % json.dumps(novo)
        saida.write_text(js, encoding="utf-8")
        print("Script de teste salvo em", saida)


if __name__ == "__main__":
    main()
