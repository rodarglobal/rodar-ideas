#!/usr/bin/env python3
"""Sonda do site para o `/judge final`: junta o que o jurado virtual do site enxerga.

O jurado V1 da final lê o link ao vivo com a Firecrawl (página renderizada, em markdown), mais
`robots.txt` e `llms.txt`, e mede por fora o tempo de resposta e o peso. Este script faz o mesmo:

- leituras diretas por HTTP: tempo de resposta, tamanho, `robots.txt`, `llms.txt`, `sitemap.xml`,
  peso dos arquivos que o HTML referencia e a análise do HTML sem JavaScript;
- leituras pela Firecrawl (se houver chave): página renderizada no desktop e no celular, sem cache,
  e uma leitura com o cache padrão para saber se a Firecrawl ainda serve uma cópia antiga.

Chave: variável `FIRECRAWL_API_KEY`, ou `.env` (ou `.env.local`) na raiz do repositório, ou o
arquivo `~/.config/firecrawl/api_key`. Sem chave, roda só a parte direta e avisa. A chave nunca é impressa.
Custo: 3 leituras da Firecrawl por execução.

Uso: python3 scripts/sonda-site.py https://rodar-web-beta.vercel.app/home --saida /tmp/sonda
"""
import argparse
import hashlib
import html
import json
import os
import pathlib
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.firecrawl.dev/v2/scrape"
AGENTE = "Mozilla/5.0 (compatible; rodar-judge-sonda/1.0)"
ROBOS_IA = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "anthropic-ai",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Amazonbot",
            "meta-externalagent", "Bytespider", "FirecrawlAgent"]
ESCONDIDO = re.compile(r'<(\w+)[^>]*style="[^"]*(?:width:\s*1px|clip:\s*rect\(0|clip-path:\s*inset\(50%\)|display:\s*none|'
                       r'visibility:\s*hidden|font-size:\s*0|opacity:\s*0[;"])[^"]*"[^>]*>', re.I)


def chave():
    k = os.environ.get("FIRECRAWL_API_KEY", "").strip()
    if k:
        return k
    raiz = pathlib.Path(__file__).resolve().parent.parent
    for arq in (pathlib.Path.home() / ".config/firecrawl/api_key", raiz / ".env.local", raiz / ".env"):
        try:
            texto = arq.read_text().strip()
        except OSError:
            continue
        m = re.search(r"^\s*(?:export\s+)?FIRECRAWL_API_KEY\s*=\s*['\"]?([^'\"\s]+)", texto, re.M)
        if m:
            return m.group(1)
        if arq.name == "api_key" and texto and "\n" not in texto:
            return texto
    return None


def baixa(url, compactado=False, limite=20):
    """GET simples. Devolve status, cabeçalhos, corpo, tempo até o primeiro byte e tempo total."""
    req = urllib.request.Request(url, headers={"User-Agent": AGENTE, "Accept-Encoding": "br, gzip" if compactado else "identity"})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=limite) as r:
            ttfb = time.perf_counter() - t0
            corpo = r.read()
            return {"status": r.status, "cab": {k.lower(): v for k, v in r.headers.items()}, "corpo": corpo,
                    "ttfb_ms": round(ttfb * 1000), "total_ms": round((time.perf_counter() - t0) * 1000)}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "cab": {k.lower(): v for k, v in e.headers.items()}, "corpo": e.read() or b"",
                "ttfb_ms": round((time.perf_counter() - t0) * 1000), "total_ms": round((time.perf_counter() - t0) * 1000)}
    except Exception as e:  # rede, DNS, tempo esgotado
        return {"status": 0, "cab": {}, "corpo": b"", "ttfb_ms": None, "total_ms": None, "erro": str(e)[:160]}


def firecrawl(url, k, **opcoes):
    corpo = json.dumps({"url": url, **opcoes}).encode()
    req = urllib.request.Request(API, data=corpo, method="POST",
                                 headers={"Authorization": "Bearer " + k, "Content-Type": "application/json", "User-Agent": AGENTE})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            d = json.loads(r.read().decode("utf-8", "replace"))
            return {"ok": bool(d.get("success")), "dados": d.get("data") or {}, "ms": round((time.perf_counter() - t0) * 1000)}
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode("utf-8", "replace")).get("error", "")
        except Exception:
            msg = ""
        return {"ok": False, "erro": f"HTTP {e.code} {str(msg)[:160]}", "ms": round((time.perf_counter() - t0) * 1000)}
    except Exception as e:
        return {"ok": False, "erro": str(e)[:160], "ms": round((time.perf_counter() - t0) * 1000)}


def limpa(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


def analisa_html(h):
    """O que um leitor sem JavaScript encontra no HTML."""
    corpo = re.search(r"<body.*</body>", h, re.S | re.I)
    texto = limpa(re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", corpo.group(0), flags=re.S | re.I)) if corpo else ""
    ld, ld_invalidos = [], 0
    for bloco in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S | re.I):
        try:
            d = json.loads(bloco)
            for item in (d.get("@graph", [d]) if isinstance(d, dict) else d):
                t = item.get("@type")
                ld += t if isinstance(t, list) else [t]
        except Exception:
            ld_invalidos += 1
    escondidos = []
    for m in ESCONDIDO.finditer(h):
        dentro = limpa(h[m.end():m.end() + 20000])
        if len(dentro) > 400:  # só interessa bloco escondido que carrega texto
            escondidos.append({"tag": m.group(0)[:160], "id": (re.search(r'id="([^"]+)"', m.group(0)) or [None, None])[1], "texto_chars": len(dentro)})
    meta = lambda nome: (re.search(r'<meta[^>]+name="%s"[^>]+content="([^"]*)"' % nome, h, re.I) or [None, None])[1]
    return {
        "title": limpa((re.search(r"<title[^>]*>(.*?)</title>", h, re.S | re.I) or [None, ""])[1]),
        "description": meta("description"), "lang": (re.search(r'<html[^>]+lang="([^"]+)"', h, re.I) or [None, None])[1],
        "viewport": bool(meta("viewport")), "robots_meta": meta("robots"),
        "canonical": (re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', h, re.I) or [None, None])[1],
        "og": len(re.findall(r'property="og:', h)), "twitter": len(re.findall(r'name="twitter:', h)),
        "og_image": (re.search(r'property="og:image"[^>]+content="([^"]+)"', h) or [None, None])[1],
        "jsonld_tipos": [t for t in ld if t], "jsonld_invalidos": ld_invalidos,
        "marcos": {t: len(re.findall(r"<%s[\s>]" % t, h, re.I)) for t in ("main", "header", "nav", "footer", "article", "section")},
        "h1": [limpa(x)[:140] for x in re.findall(r"<h1[^>]*>(.*?)</h1>", h, re.S | re.I)],
        "h2": [limpa(x)[:90] for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S | re.I)][:20],
        "texto_chars": len(texto), "texto_palavras": len(texto.split()), "texto_inicio": texto[:300],
        "blocos_escondidos_com_texto": escondidos,
        "colados_no_html": [limpa(x)[:60] for x in re.findall(r"[\wÀ-ú]{3,}</(?:a|span|strong|em|b)>[a-zà-ú]{2,}[^<]{0,20}", h)][:6],
        "contato": sorted(set(re.findall(r'href="((?:mailto:|tel:|https://wa\.me/)[^"?]{0,60})', h))),
    }


def analisa_markdown(md):
    titulos = re.findall(r"^(#{1,6})\s+(.+)$", md, re.M)
    links = re.findall(r"\[([^\]]*)\]\((https?://[^)\s]+)\)", md)
    return {"palavras": len(md.split()), "chars": len(md), "h1": [t[:140] for n, t in titulos if n == "#"],
            "titulos": len(titulos), "h2": [t[:90] for n, t in titulos if n == "##"][:20], "links": len(links),
            "dominios_externos": sorted({urllib.parse.urlparse(u).netloc for _, u in links})[:30],
            "colados_apos_link": [md[max(0, m.start() - 30):m.end() + 20].replace("\n", " ") for m in re.finditer(r"\)[A-Za-zÀ-ú]{2,}", md)][:6],
            "inicio": re.sub(r"\s+", " ", md)[:400]}


def colados(md, h):
    """Palavras que só existem no markdown porque duas vizinhas do HTML foram grudadas, e rótulo grudado em número."""
    vistas = {w.lower() for w in re.findall(r"[A-Za-zÀ-ú]+", limpa(re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)))}
    texto = re.sub(r"\]\([^)]*\)|https?://\S+", " ", md)  # endereços não contam
    palavras = []
    for w in dict.fromkeys(re.findall(r"[A-Za-zÀ-ú]{5,}", texto)):
        lw = w.lower()
        if lw not in vistas and any(lw[:i] in vistas and lw[i:] in vistas and max(i, len(lw) - i) >= 3 for i in range(1, len(lw))):
            m = re.search(r".{0,25}" + re.escape(w) + r".{0,25}", texto)
            palavras.append(m.group(0).strip() if m else w)
    numeros = list(dict.fromkeys(m.group(0) for m in re.finditer(r"[A-Za-zÀ-ú ]{0,18}[a-zà-ú]{3,}(?:R\$ ?)?\d[\d:,.]*", texto)))
    return {"palavras": palavras[:10], "rotulo_e_numero": [n.strip() for n in numeros][:10]}


def analisa_robots(txt):
    grupos, atual = {}, []
    for linha in txt.splitlines():
        linha = linha.split("#")[0].strip()
        m = re.match(r"(?i)user-agent:\s*(.+)", linha)
        if m:
            atual = [m.group(1).strip()]
            grupos.setdefault(atual[0], [])
        elif re.match(r"(?i)(allow|disallow):", linha) and atual:
            grupos[atual[0]].append(linha)
    nomes = {a.lower() for a in grupos}
    return {"grupos": grupos, "robos_ia_citados": [r for r in ROBOS_IA if r.lower() in nomes],
            "bloqueia_tudo": any(re.match(r"(?i)disallow:\s*/\s*$", regra) for regra in grupos.get("*", [])),
            "sitemap": re.findall(r"(?im)^sitemap:\s*(\S+)", txt)}


def peso_inicial(url, h):
    """Soma o HTML e os arquivos que ele referencia, do jeito que trafegam (compactados). Não vê o que o JavaScript baixa depois."""
    refs = set(re.findall(r'<script[^>]+src="([^"]+)"', h)) | set(re.findall(r'<link[^>]+rel="(?:stylesheet|modulepreload|preload|icon)"[^>]+href="([^"]+)"', h)) \
        | set(re.findall(r'<link[^>]+href="([^"]+)"[^>]+rel="(?:stylesheet|modulepreload|preload|icon)"', h)) | set(re.findall(r'<img[^>]+src="([^"]+)"', h))
    itens = []
    for ref in sorted(refs)[:40]:
        if ref.startswith("data:"):
            continue
        r = baixa(urllib.parse.urljoin(url, ref), compactado=True)
        itens.append({"arquivo": ref.split("/")[-1][:60], "bytes": len(r["corpo"]), "status": r["status"]})
    return sorted(itens, key=lambda i: -i["bytes"])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("url")
    ap.add_argument("--saida", help="pasta para gravar sonda.json, home.html, robots.txt, llms.txt, sitemap.xml e o markdown da Firecrawl")
    ap.add_argument("--sem-firecrawl", action="store_true", help="roda só as leituras diretas")
    a = ap.parse_args()
    url, base = a.url, "{0.scheme}://{0.netloc}".format(urllib.parse.urlparse(a.url))
    saida = pathlib.Path(a.saida) if a.saida else None
    if saida:
        saida.mkdir(parents=True, exist_ok=True)
    grava = lambda nome, dado: saida and (saida / nome).write_bytes(dado if isinstance(dado, bytes) else dado.encode())

    # 1. leituras diretas
    amostras = [baixa(url) for _ in range(3)]
    casa = amostras[-1]
    if casa["status"] != 200:
        print(f"O link não respondeu 200: status {casa['status']} {casa.get('erro', '')}")
        return 2
    bruto = casa["corpo"].decode("utf-8", "replace")
    compactada = baixa(url, compactado=True)
    r = {"url": url, "quando": time.strftime("%Y-%m-%d %H:%M:%S %z"),
         "resposta": {"ttfb_ms": [x["ttfb_ms"] for x in amostras], "ttfb_mediana_ms": statistics.median(x["ttfb_ms"] for x in amostras),
                      "html_bytes": len(casa["corpo"]), "html_bytes_compactado": len(compactada["corpo"]),
                      "content_encoding": compactada["cab"].get("content-encoding"), "cache_control": casa["cab"].get("cache-control")},
         "html_sem_js": analisa_html(bruto), "arquivos": {}}
    grava("home.html", casa["corpo"])
    grava("headers.txt", "\n".join(f"{k}: {v}" for k, v in casa["cab"].items()))
    for nome in ("robots.txt", "llms.txt", "sitemap.xml"):
        x = baixa(f"{base}/{nome}")
        txt = x["corpo"].decode("utf-8", "replace")
        tipo = x["cab"].get("content-type", "")
        info = {"status": x["status"], "content_type": tipo, "bytes": len(x["corpo"]),
                "e_o_html_do_app": "html" in tipo or txt.lstrip().lower().startswith("<!doctype html") or len(x["corpo"]) == len(casa["corpo"])}
        if nome == "robots.txt" and not info["e_o_html_do_app"]:
            info.update(analisa_robots(txt))
        if nome == "llms.txt" and not info["e_o_html_do_app"]:
            info.update({"h1": re.findall(r"^#\s+(.+)$", txt, re.M)[:1], "palavras": len(txt.split()), "links": len(re.findall(r"\]\(https?://", txt))})
        if nome == "sitemap.xml" and not info["e_o_html_do_app"]:
            info["urls"] = re.findall(r"<loc>([^<]+)</loc>", txt)[:50]
        r["arquivos"][nome] = info
        grava(nome, x["corpo"])
    itens = peso_inicial(url, bruto)
    r["peso_inicial"] = {"total_kb": round((len(compactada["corpo"]) + sum(i["bytes"] for i in itens)) / 1024), "arquivos": len(itens) + 1, "maiores": itens[:6],
                         "aviso": "só o HTML e o que ele referencia; não inclui o que o JavaScript baixa depois (modelos 3D, blocos sob demanda)"}
    grava("timing.txt", f"http={casa['status']} ttfb={r['resposta']['ttfb_mediana_ms']}ms bytes={len(casa['corpo'])}\n" +
          "".join(f"{n} {i['status']} {i['content_type']}\n" for n, i in r["arquivos"].items()))

    # 2. leituras pela Firecrawl
    k = None if a.sem_firecrawl else chave()
    fc = r["firecrawl"] = {"usada": bool(k)}
    if not k:
        fc["aviso"] = "sem chave da Firecrawl (FIRECRAWL_API_KEY): a nota de V1 sai só das leituras diretas, menos próxima da real"
    else:
        try:
            # o jurado pode ler com o cache padrão da Firecrawl (2 dias): lê a cópia guardada antes, porque a leitura fresca renova o cache
            guardada = firecrawl(url, k, formats=["markdown"], onlyMainContent=True)
            fresca = firecrawl(url, k, formats=["markdown", "html", "rawHtml", "links"], onlyMainContent=True, maxAge=0)
            fc["desktop"] = {"ok": fresca["ok"], "ms": fresca["ms"], "erro": fresca.get("erro")}
            if fresca["ok"]:
                d, md = fresca["dados"], fresca["dados"].get("markdown") or ""
                meta = d.get("metadata") or {}
                fc["desktop"].update({"metadata": {c: meta.get(c) for c in ("title", "description", "language", "statusCode", "sourceURL", "url", "contentType") if c in meta},
                                      "markdown": analisa_markdown(md), "links": len(d.get("links") or []),
                                      "colados": colados(md, d.get("rawHtml") or d.get("html") or ""),
                                      "html_renderizado": analisa_html(d.get("rawHtml") or d.get("html") or "")})
                grava("firecrawl-desktop.md", md)
                grava("firecrawl-desktop.html", d.get("rawHtml") or d.get("html") or "")
                movel = firecrawl(url, k, formats=["markdown"], onlyMainContent=True, maxAge=0, mobile=True)
                fc["celular"] = {"ok": movel["ok"], "ms": movel["ms"], "erro": movel.get("erro")}
                if movel["ok"]:
                    mdm = movel["dados"].get("markdown") or ""
                    fc["celular"].update({"palavras": len(mdm.split()), "cobre_o_desktop": round(len(mdm.split()) / max(1, len(md.split())), 2)})
                    grava("firecrawl-celular.md", mdm)
                if guardada["ok"]:
                    mdg = guardada["dados"].get("markdown") or ""
                    igual = hashlib.sha1(mdg.encode()).hexdigest() == hashlib.sha1(md.encode()).hexdigest()
                    fc["cache_padrao"] = {"igual_a_leitura_fresca": igual, "title": (guardada["dados"].get("metadata") or {}).get("title"), "palavras": len(mdg.split())}
        except Exception as e:  # resposta em formato inesperado: a ficha sai mesmo assim, com as leituras diretas
            fc["erro"] = f"não deu para processar a resposta da Firecrawl: {str(e)[:140]}"
    if saida:
        (saida / "sonda.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))

    # 3. ficha para quem lê
    s, rb, ll, sm = r["html_sem_js"], r["arquivos"]["robots.txt"], r["arquivos"]["llms.txt"], r["arquivos"]["sitemap.xml"]
    sim = lambda v: "sim" if v else "NÃO"
    print(f"# Sonda do site · {url} · {r['quando']}\n")
    print(f"## Resposta e peso\n- TTFB: {r['resposta']['ttfb_ms']} ms (mediana {r['resposta']['ttfb_mediana_ms']} ms)")
    print(f"- HTML: {r['resposta']['html_bytes']} bytes ({r['resposta']['html_bytes_compactado']} compactado, {r['resposta']['content_encoding']})")
    print(f"- Peso inicial: {r['peso_inicial']['total_kb']} KB em {r['peso_inicial']['arquivos']} arquivos; maiores: " +
          ", ".join(f"{i['arquivo']} {round(i['bytes'] / 1024)} KB" for i in itens[:4]))
    print(f"\n## HTML sem JavaScript\n- title ({len(s['title'])} letras): {s['title']}\n- description ({len(s['description'] or '')} letras): {s['description']}")
    print(f"- canonical: {s['canonical']} · Open Graph: {s['og']} · Twitter: {s['twitter']} · lang: {s['lang']} · viewport: {sim(s['viewport'])}")
    print(f"- JSON-LD: {', '.join(dict.fromkeys(s['jsonld_tipos'])) or 'nenhum'}" + (f" · {s['jsonld_invalidos']} bloco(s) INVÁLIDO(S)" if s["jsonld_invalidos"] else ""))
    print(f"- marcos: {s['marcos']} · H1: {s['h1']}\n- texto: {s['texto_palavras']} palavras · contato: {s['contato'] or 'NENHUM'}")
    print("- blocos escondidos com texto: " + (json.dumps(s["blocos_escondidos_com_texto"], ensure_ascii=False) if s["blocos_escondidos_com_texto"] else "nenhum"))
    if s["colados_no_html"]:
        print(f"- palavras coladas depois de link ou destaque: {s['colados_no_html']}")
    print(f"\n## Arquivos para robôs\n- robots.txt: {rb['status']} {rb['content_type']} · é o HTML do app: {sim(rb['e_o_html_do_app']).lower()}" +
          (f" · grupos: {list(rb['grupos'])} · robôs de IA citados: {rb['robos_ia_citados'] or 'NENHUM'} · sitemap: {rb['sitemap']}" if "grupos" in rb else ""))
    print(f"- llms.txt: {ll['status']} {ll['content_type']} · é o HTML do app: {sim(ll['e_o_html_do_app']).lower()}" + (f" · {ll['palavras']} palavras · H1: {ll['h1']}" if "palavras" in ll else ""))
    print(f"- sitemap.xml: {sm['status']} {sm['content_type']} · é o HTML do app: {sim(sm['e_o_html_do_app']).lower()}" + (f" · {len(sm['urls'])} URLs" if "urls" in sm else ""))
    print("\n## Firecrawl")
    if not fc["usada"]:
        print(f"- {fc['aviso']}")
    elif fc.get("erro") or not (fc.get("desktop") or {}).get("ok"):
        print(f"- a leitura falhou: {fc.get('erro') or (fc.get('desktop') or {}).get('erro')}")
    else:
        d = fc["desktop"]
        print(f"- desktop ({d['ms']} ms): {d['metadata']}\n- markdown: {d['markdown']['palavras']} palavras, {d['markdown']['titulos']} títulos, {d['markdown']['links']} links · H1: {d['markdown']['h1']}")
        print(f"- começo do que o modelo lê: {d['markdown']['inicio']}")
        if d["colados"]["palavras"] or d["colados"]["rotulo_e_numero"]:
            print(f"- textos grudados no markdown: palavras {d['colados']['palavras']} · rótulo com número {d['colados']['rotulo_e_numero']}")
        print(f"- H1 sem JavaScript x renderizado: {s['h1']} x {d['html_renderizado']['h1']}")
        if "celular" in fc:
            c = fc["celular"]
            print(f"- celular: " + (f"{c['palavras']} palavras, {int(c['cobre_o_desktop'] * 100)}% do desktop" if c["ok"] else f"falhou: {c['erro']}"))
        if "cache_padrao" in fc:
            g = fc["cache_padrao"]
            print("- cópia que a Firecrawl tinha guardada antes desta leitura: " + ("igual à página de agora" if g["igual_a_leitura_fresca"] else f"DIFERENTE da página de agora (title guardado: {g['title']}). Esta leitura renovou a cópia."))
    if saida:
        print(f"\nArquivos em {saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
