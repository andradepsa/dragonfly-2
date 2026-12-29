#!/usr/bin/env python3
# Vigia estatisticas + HD (Paulo, 2026-12-29 09:47 America/Sao_Paulo)
# andradepsageral2@gmail.com. So leitura + disparo da correcao certa.
# Nao mexe na tabelinha HD nem na interface das paginas.
# Confere de verdade: stats total x listagens das 14 disciplinas, indice
# fresco, hoje, latest; HD medindo ao vivo x tamanho das pastas, Biologia
# virada so em 1 GB. Erro real novo: dispara sync na pasta ativa uma vez
# (sem duplicar) e falha a rodada com prova; mesmo erro nao repete alerta
# (assinatura guardada em vigia-stats-hd-estado.json).
import concurrent.futures, json, os, sys, urllib.request
from datetime import datetime, timezone

DISC = ["mathematics","portuguese","english","chemistry","physics","history",
        "geography","biology","philosophy","sociology","literature",
        "general-knowledge","computer-science","game"]
TESTE_ERRO = "--teste-erro" in sys.argv

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dragonfly-vigia-stats-hd",
        "Accept": "application/vnd.github+json"})
    t = os.environ.get("GH_TOKEN", "")
    if t and "api.github.com" in url:
        req.add_header("Authorization", "Bearer " + t)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read().decode("utf-8", "replace")

def getj(url):
    return json.loads(get(url)[1])

def main():
    agora = datetime.now(timezone.utc)
    erros, avisos, prova = [], [], {}
    vol = getj("https://raw.githubusercontent.com/andradepsa/dragonfly/main/volumes.json")
    central = vol.get("central") or {}
    pastas, ativa = central.get("volumes") or ["dragonfly"], central.get("active", "")
    indices = []
    for p in pastas:
        try:
            i = getj(f"https://raw.githubusercontent.com/andradepsa/{p}/main/articles-index.json")
            if isinstance(i, dict) and i.get("total"):
                indices.append((p, i))
        except Exception:
            pass  # pasta futura sem indice
    pasta_indice, indice = max(indices, key=lambda x: x[1]["total"])
    total = indice["total"] - (1000 if TESTE_ERRO else 0)
    latest = (indice.get("latest") or [{}])[0]
    indexed_at = latest.get("indexed_at", "")
    idade_min = None
    try:
        idade_min = (agora - datetime.fromisoformat(indexed_at.replace("Z", "+00:00"))).total_seconds() / 60
    except Exception:
        erros.append(f"latest sem indexed_at valido: {indexed_at!r}")
    hoje = agora.strftime("%Y-%m-%d")
    prova.update(pasta_indice=pasta_indice, ativa=ativa, total_indice=total,
                 hoje=(indice.get("by_day") or {}).get(hoje, 0),
                 latest=latest.get("slug", ""), indexed_at=indexed_at,
                 idade_indice_min=round(idade_min, 1) if idade_min is not None else None)
    # Listagens reais das 14 disciplinas
    def listing(slug):
        return slug, len(getj(f"https://raw.githubusercontent.com/andradepsa/dragonfly-{slug}/main/articles.json"))
    with concurrent.futures.ThreadPoolExecutor(14) as ex:
        listagens = dict(ex.map(listing, DISC))
    soma = sum(listagens.values())
    prova["soma_listagens"] = soma
    prova["diferenca"] = soma - total
    if soma - total > 20:
        erros.append(f"estatisticas atrasadas: indice {total} x listagens {soma}, diferenca {soma-total}")
    if idade_min is not None and idade_min > 30 and soma > total:
        erros.append(f"indice velho: latest ha {idade_min:.0f} min com paper novo nas disciplinas")
    # Paginas ao vivo e fonte de dados certa (sem mexer na interface)
    for nome, url, marca in [("stats", "https://andradepsa.github.io/fly/stats.html", "articles-index.json"),
                             ("hd", "https://andradepsa.github.io/fly/hd.html", "api.github.com/users/andradepsa/repos")]:
        try:
            status, html = get(url)
            prova[nome + "_http"] = status
            if status != 200 or marca not in html:
                erros.append(f"{nome}.html http={status} marca_dados={'sim' if marca in html else 'nao'}")
        except Exception as e:
            erros.append(f"{nome}.html nao abriu: {e}")
    # HD: tamanho real das pastas x regra de virada
    repos, page = {}, 1
    while True:
        lote = getj(f"https://api.github.com/users/andradepsa/repos?per_page=100&page={page}")
        if not lote:
            break
        repos.update({r["name"]: r["size"] for r in lote})  # KB
        page += 1
    bio = (vol.get("disciplines") or {}).get("Biology") or {}
    bio_ativa, bio_kb = bio.get("active", ""), repos.get(bio.get("active", ""), 0)
    prova.update(biology_ativa=bio_ativa, biology_mb=round(bio_kb / 1000, 1),
                 central_ativa_mb=round(repos.get(ativa, 0) / 1000, 1))
    if bio_kb >= 1000000:
        erros.append(f"Biologia {bio_kb/1000:.0f} MB passou de 1 GB e ativa continua {bio_ativa}, virada nao aconteceu")
    elif bio_kb >= 950000:
        avisos.append(f"Biologia {bio_kb/1000:.0f} MB, perto de 1 GB, preparar virada")
    # Diagnostico batendo com o indice
    try:
        diag = getj("https://raw.githubusercontent.com/andradepsa/fly/main/diagnostico.json")
        prova["diagnostico_publicado"] = (diag.get("totals") or {}).get("publicado")
        if abs((prova["diagnostico_publicado"] or 0) - indice["total"]) > 20:
            avisos.append(f"diagnostico publicado {prova['diagnostico_publicado']} x indice {indice['total']}")
    except Exception as e:
        avisos.append(f"diagnostico nao lido: {e}")
    # Correcao certa sem duplicar: sync na pasta ativa se estatistica atrasou
    correcao = ""
    if any("estatisticas atrasadas" in e or "indice velho" in e for e in erros) and not TESTE_ERRO:
        token = os.environ.get("GH_TOKEN", "")
        if token and ativa:
            try:
                runs = getj(f"https://api.github.com/repos/andradepsa/{ativa}/actions/workflows/sync-central.yml/runs?per_page=1")
                ultima = (runs.get("workflow_runs") or [{}])[0]
                recente = ultima.get("status") in ("queued", "in_progress")
                if not recente:
                    req = urllib.request.Request(
                        f"https://api.github.com/repos/andradepsa/{ativa}/actions/workflows/sync-central.yml/dispatches",
                        data=json.dumps({"ref": "main"}).encode(), method="POST",
                        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
                                 "User-Agent": "dragonfly-vigia-stats-hd"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        correcao = f"sync-central disparado na ativa {ativa}, http {r.status}"
                else:
                    correcao = f"sync ja rodando na ativa {ativa}, sem duplicar"
            except Exception as e:
                correcao = f"falha ao disparar sync na ativa {ativa}: {e}"
    assinatura = "|".join(sorted(erros))
    estado_path = os.environ.get("VIGIA_ESTADO", "vigia-stats-hd-estado.json")
    anterior = ""
    try:
        anterior = json.load(open(estado_path)).get("assinatura", "")
    except Exception:
        pass
    novo = bool(erros) and assinatura != anterior
    if not TESTE_ERRO:
        with open(estado_path, "w", encoding="utf-8") as f:
            json.dump({"assinatura": assinatura, "erros": erros, "prova": prova,
                       "correcao": correcao, "em": agora.strftime("%Y-%m-%dT%H:%M:%SZ")},
                      f, ensure_ascii=False, indent=1)
    print(json.dumps({"prova": prova, "erros": erros, "avisos": avisos,
                      "correcao": correcao, "erro_novo": novo, "teste_erro": TESTE_ERRO},
                     ensure_ascii=False, indent=1))
    if TESTE_ERRO:
        # Prova nos dois sentidos: erro simulado tem que ser pego.
        print("TESTE-ERRO PEGOU" if erros else "TESTE-ERRO FALHOU: nao pegou")
        return 0 if erros else 1
    if erros and novo:
        print("ERRO REAL NOVO (alerta uma vez):", "; ".join(erros))
        return 1
    if erros:
        print("erro ja conhecido, sem repetir alerta:", "; ".join(erros))
    else:
        print("OK estatisticas e HD conferidos")
    return 0

if __name__ == "__main__":
    sys.exit(main())
