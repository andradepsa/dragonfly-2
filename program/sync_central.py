#!/usr/bin/env python3
# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/sync_central.py | TOP 5 e 14 indexador e sincronizador | Auditor confere pelo TOP
# Resumo: indexa papers novos e sincroniza codigos na central.
# Partes e funcoes, linha exata:
#   load linha 0088
#   write linha 0092
#   fetch linha 0096
#   listing linha 0101
#   light linha 0110
#   article linha 0143
#   fix_links linha 0256
# Entrada: repos disciplinas.
# Saida: articles-index e mapas.
# Quem chama: sync-central.yml, check-central.yml.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 80 | dragonfly/program/sync_central.py | TOP 5 e 14 | estado: usado
# Resumo: indexa papers novos e sincroniza codigos
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/sync_central.py#P01-load | parte load | linha 0088
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P02-write | parte write | linha 0092
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P03-fetch | parte fetch | linha 0096
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P04-listing | parte listing | linha 0101
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P05-light | parte light | linha 0110
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P06-article | parte article | linha 0143
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/sync_central.py#P07-fix-links | parte fix_links | linha 0256
#   entrada: papers disciplinas | saida: indice e mapas centrais | quem chama: sync-central.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 5 e 14, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Lean central sync (Paulo 2026-12-22): only what is NOT indexed yet.

Old way: regenerate everything (all data files, hundreds of listing
pages, fixed pages, maps, feed, sitemap) every 10 minutes.
This way: read the 14 discipline listings, compare slugs with the
central index, and touch ONLY the new papers. Done is done: no
history kept, nothing already indexed is rechecked or rewritten.
"""
import relogio  # relogio unico pasta central, nenhum relogio proprio
import concurrent.futures, datetime, hashlib, html, json, math, os, pathlib, re, time, urllib.request
from common import R, CFG, slugify, bare_code, display_code, mint_code, CODE_ALPHABET

# Endereco central vigente: pagina no GitHub (decisao Paulo 2026-12-24).
# d-fly.pages.dev e o endereco antigo Cloudflare, nao gravar mais.
BASE = "https://andradepsa.github.io/fly/"
# Scoreboard day = indexing day (Paulo 2026-12-22), not the paper date.
NOW = relogio.agora_dt().strftime("%Y-%m-%dT%H:%M:%SZ"); START = time.monotonic(); CHANGED = []; log = lambda msg: print(f"[sync {relogio.agora_dt().strftime('%Y-%m-%dT%H:%M:%SZ')}] {msg}", flush=True); finish = lambda summary: (log(f"FIM UTC={relogio.agora_dt().strftime('%Y-%m-%dT%H:%M:%SZ')} duracao={time.monotonic() - START:.1f}s"), log(f"RESUMO: {summary}")); pname = lambda p: p.get("name") or p.get("discipline") or p.get("repository") or "?"; log(f"INICIO UTC={NOW} etapa=carregar-indice-central disciplinas_configuradas={len(CFG.get('projects', []))}")
# INDICE-MARCA dragonfly/program/sync_central.py#P01-load
def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e: log(f'ERRO etapa=ler-arquivo-local arquivo={p} erro={type(e).__name__}: {e}'); return d
# INDICE-MARCA dragonfly/program/sync_central.py#P02-write
def write(p, text):
    if p.exists() and p.read_text(encoding="utf-8") == text: log(f'arquivo-sem-mudanca {p}'); return False
    p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text, encoding="utf-8"); CHANGED.append(str(p)); log(f'arquivo-alterado {p} bytes={len(text.encode())}'); return True
# INDICE-MARCA dragonfly/program/sync_central.py#P03-fetch
def fetch(url):
    log(f'fetch INICIO url={url}'); req = urllib.request.Request(url, headers={"User-Agent": "Dragonfly-sync/2.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode("utf-8")); log(f'fetch OK url={url} tipo={type(data).__name__}'); return data
# INDICE-MARCA dragonfly/program/sync_central.py#P04-listing
def listing(p):
    raw = f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles.json"
    for url in (raw, p["articles_json"]):
        try:
            rows = fetch(url)
            if isinstance(rows, list): log(f'disciplina={pname(p)} etapa=ler-listagem OK url={url} artigos={len(rows)}'); return p, rows
        except Exception as e: log(f'ERRO etapa=fetch url={url} erro={type(e).__name__}: {e}'); continue
    log(f'::error::ERRO etapa=ler-listagem disciplina={pname(p)} url={p["articles_json"]} central-nao-tocado'); finish(f'ERRO etapa=ler-listagem disciplina={pname(p)}'); raise SystemExit(1)
# INDICE-MARCA dragonfly/program/sync_central.py#P05-light
def light(a, code, legacy=""):
    return {"slug": a["slug"], "title": a.get("title", ""), "discipline": a.get("discipline", ""),
            "published_at": a.get("published_at", ""), "indexed_at": NOW, "published_long": a.get("published_long", ""),
            "article_type": a.get("article_type", ""), "code": code, "legacy_code": legacy,
            "author": a.get("author", ""), "base": a.get("_base", BASE)}

# Virada 1 GB (Paulo 2026-12-28): gravar so na pasta ativa de volumes.json.
# Pasta antiga e so leitura e continua chamada: semeia indice, codigos e
# mapas dela para a ativa gravar so paper novo, sem reindexar tudo.
_vol = load(R / "volumes.json", {})
_central = _vol.get("central", _vol)
ACTIVE_REPO = _central.get("active", "")
VOLUMES = _central.get("volumes", [])
_repo = os.environ.get("GITHUB_REPOSITORY", "")
if ACTIVE_REPO and _repo and _repo != f"andradepsa/{ACTIVE_REPO}":
    log(f"VIRADA: repo {_repo} nao e a ativa andradepsa/{ACTIVE_REPO}; antiga so leitura, nada gravado aqui")
    finish("VIRADA antiga so leitura, 0 gravado")
    raise SystemExit(0)
def _seed(repo, name, default):
    try:
        return fetch(f"https://raw.githubusercontent.com/andradepsa/{repo}/main/{name}")
    except Exception as e:
        log(f"ERRO etapa=semear-antiga repo={repo} arquivo={name} erro={type(e).__name__}: {e}")
        return default
SEED_ENTRIES, SEED_REGISTRY, SEED_LEGACY, SEED_RMAP, SEED_AMAP, SEED_MANIFEST = [], {}, {}, {}, {}, {}
if ACTIVE_REPO and ACTIVE_REPO in VOLUMES:
    for _old in VOLUMES[:VOLUMES.index(ACTIVE_REPO)]:
        _m = _seed(_old, "articles-index.json", {}); SEED_MANIFEST = _m
        for _shard in _m.get("shards", []):
            SEED_ENTRIES += _seed(_old, _shard, [])
        SEED_REGISTRY.update(_seed(_old, "code-registry.json", {}))
        SEED_LEGACY.update(_seed(_old, "code-legacy.json", {}))
        SEED_RMAP.update(_seed(_old, "resolver-map.json", {}))
        SEED_AMAP.update(_seed(_old, "resolve-map.json", {}))
        log(f"VIRADA semeou antiga={_old} entries={len(SEED_ENTRIES)} registry={len(SEED_REGISTRY)} mapas={len(SEED_RMAP)}")

# 1. What is already indexed (central index shards = the done list).
manifest = load(R / "articles-index.json", {}); manifest = manifest if isinstance(manifest, dict) else {}
entries = []
for shard in manifest.get("shards", []):
    entries += load(R / shard, [])
_local = {e["slug"] for e in entries
         if (R / "data" / f"{e['slug']}.json").exists()
         and (R / "data" / f"{e['slug']}.json").stat().st_size > 2}
entries = [e for e in entries if e["slug"] in _local]
_seen = {e["slug"] for e in entries}
entries += [e for e in SEED_ENTRIES if e.get("slug") and e["slug"] not in _seen]
registry = {**SEED_REGISTRY, **load(R / "code-registry.json", {})}
legacy = {**SEED_LEGACY, **load(R / "code-legacy.json", {})}
known = {e["slug"] for e in entries} | set(registry)
TOTAL_ANTES = len(entries); log(f'etapa=indice-central ativa={ACTIVE_REPO} total_antes={TOTAL_ANTES} manifest_total={manifest.get("total")} shards={manifest.get("shards")} slugs_conhecidos={len(known)} registry={len(registry)} legacy={len(legacy)}')

# 2. What arrived in the disciplines (14 listings, in parallel).
with concurrent.futures.ThreadPoolExecutor(max_workers=14) as ex:
    found = list(ex.map(listing, CFG["projects"]))
new = []
for p, rows in found:
    for a in rows:
        if isinstance(a, dict) and a.get("slug") and a["slug"] not in known:
            new.append((p, a)); known.add(a["slug"]); log(f"disciplina={pname(p)} NOVO slug={a['slug']} published_at={a.get('published_at') or 'AUSENTE/VAZIA'} discipline={a.get('discipline')}")
new.sort(key=lambda pa: str(pa[1].get("published_at", "")), reverse=True); log(f'etapa=comparacao novos_total={len(new)} slugs_novos={[a["slug"] for p, a in new]}'); [log(f'disciplina={pname(p)} artigos_recebidos={len(rows)} novos={sum(1 for q, x in new if q is p)} pulados_ja_indexados_ou_repetidos={sum(1 for a in rows if isinstance(a, dict) and a.get("slug") and a["slug"] not in [x["slug"] for q, x in new if q is p])} pulados_sem_slug={sum(1 for a in rows if not isinstance(a, dict) or not a.get("slug"))} sem_data={sum(1 for a in rows if isinstance(a, dict) and not a.get("published_at"))} mais_recentes_na_listagem={[(a.get("slug"), a.get("published_at")) for a in rows[:3] if isinstance(a, dict)]}') for p, rows in found]
if not new:
    if manifest.get("total") != len(entries):
        # Primeira gravacao na ativa: indice e mapas semeados da antiga.
        entries.sort(key=lambda e: str(e.get("indexed_at") or e.get("published_at", "")), reverse=True)
        shards = []
        for i in range(0, len(entries), 1000):
            fn = f"articles-index/{i // 1000 + 1:04d}.json"; shards.append(fn)
            write(R / fn, json.dumps(entries[i:i + 1000], ensure_ascii=False, separators=(",", ":")))
        by_day, by_disc = {}, {}
        for e in entries:
            d = str(e.get("indexed_at") or e.get("published_at", ""))[:10]
            if d: by_day[d] = by_day.get(d, 0) + 1
            by_disc[e.get("discipline", "")] = by_disc.get(e.get("discipline", ""), 0) + 1
        write(R / "articles-index.json", json.dumps({"total": len(entries), "page_size": 10, "shard_size": 1000, "pages": max(1, math.ceil(len(entries) / 10)), "shards": shards, "by_day": by_day, "by_discipline": by_disc, "discipline_shards": SEED_MANIFEST.get("discipline_shards", {}), "latest": entries[:12]}, ensure_ascii=False, separators=(",", ":")))
        write(R / "code-registry.json", json.dumps(registry, ensure_ascii=False, indent=1, sort_keys=True))
        write(R / "code-legacy.json", json.dumps(legacy, ensure_ascii=False, indent=1, sort_keys=True))
        write(R / "resolver-map.json", json.dumps(SEED_RMAP, ensure_ascii=False, separators=(",", ":")))
        write(R / "resolve-map.json", json.dumps(SEED_AMAP, ensure_ascii=False, separators=(",", ":")))
        log(f"VIRADA primeira gravacao na ativa arquivos={len(CHANGED)} total={len(entries)}")
    log(f'NOVOS 0: nenhuma listagem trouxe slug fora do indice; total_antes={TOTAL_ANTES} total_depois={TOTAL_ANTES}'); finish(f'INDEXOU 0 / NOVOS 0 / total {TOTAL_ANTES}->{TOTAL_ANTES}'); raise SystemExit(0)

# 3. Only the new papers: fetch article.json, write data/<slug>.json,
#    register the code. A paper without article.json waits for next sync.
# INDICE-MARCA dragonfly/program/sync_central.py#P06-article
def article(pa):
    p, a = pa; slug = a["slug"]
    for url in (f"https://raw.githubusercontent.com/andradepsa/{p['repository']}/main/articles/{slug}/article.json",
                f"{p['url']}articles/{slug}/article.json"):
        try: return pa, fetch(url)
        except Exception as e: log(f'ERRO etapa=fetch url={url} erro={type(e).__name__}: {e}'); continue
    return pa, None
with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
    fetched = list(ex.map(article, new))
taken = {bare_code(c) for c in registry.values()} | {bare_code(c) for c in legacy.values()}
rmap = {**SEED_RMAP, **load(R / "resolver-map.json", {})}; amap = {**SEED_AMAP, **load(R / "resolve-map.json", {})}
done, waiting = [], []
for (p, a), obj in fetched:
    slug = a["slug"]
    if not isinstance(obj, dict):
        waiting.append(slug); log(f'::error::ERRO etapa=buscar-article.json disciplina={pname(p)} slug={slug} resultado={type(obj).__name__} (fetch falhou nas URLs acima ou JSON nao-objeto)'); continue
    log(f'disciplina={pname(p)} slug={slug} article.json OK campos={sorted(obj)}'); code = bare_code(registry.get(slug) or a.get("code") or obj.get("code"))
    leg = ""
    if code and len(code) == 10:
        leg = code; legacy[slug] = code
        h = hashlib.sha256(f"{slug}:{code}".encode()).digest()
        code = code + CODE_ALPHABET[h[0] % 62] + CODE_ALPHABET[h[1] % 62]
    if not code:
        code = mint_code(taken)
    taken.add(code); registry[slug] = code; log(f'slug={slug} codigo-registrado={code} legacy={leg or "-"}')
    obj["code"] = display_code(code)
    obj["canonical"] = f"{p['url'].rstrip('/')}/articles/{slug}/"
    fb = p["url"].rstrip("/")
    obj["pdf_url"] = f"{fb}/articles/{slug}/article.pdf"
    obj["tex_url"] = f"{fb}/articles/{slug}/article.tex"
    gravou = write(R / "data" / f"{slug}.json", json.dumps(obj, ensure_ascii=False, separators=(",", ":"))); log(f'slug={slug} data-gravada={gravou} arquivo=data/{slug}.json')
    url = f"{fb}/articles/{slug}/"
    for k in (code, leg):
        if k:
            rmap[k] = url
            amap[k] = {"code": code, "title": a.get("title", ""), "discipline": a.get("discipline", ""), "url": url}
    a["_base"]=fb+"/"; entries.append(light(a, code, leg)); done.append((p, a, code)); log(f'INDEXADO disciplina={pname(p)} slug={slug} codigo={code} indexados_ate_agora={len(done)} total_parcial={len(entries)}')
if not done:
    log(f'::error::ERRO etapa=buscar-article.json novos={len(new)} indexados=0 aguardando={waiting} total_antes={TOTAL_ANTES} total_depois={TOTAL_ANTES} arquivos_alterados={CHANGED}'); finish(f'INDEXOU 0 / NOVOS {len(new)} / ERRO etapa=buscar-article.json aguardando={waiting} total {TOTAL_ANTES}->{TOTAL_ANTES}')
    raise SystemExit(1)

# 4. Index/manifest/maps: rewrite only files whose content changed.
entries.sort(key=lambda e: str(e.get("indexed_at") or e.get("published_at", "")), reverse=True)
shards = []
for i in range(0, len(entries), 1000):
    fn = f"articles-index/{i // 1000 + 1:04d}.json"; shards.append(fn)
    write(R / fn, json.dumps(entries[i:i + 1000], ensure_ascii=False, separators=(",", ":")))
disc_shards = dict(manifest.get("discipline_shards") or SEED_MANIFEST.get("discipline_shards", {}))
for disc in {a.get("discipline", "") for _, a, _ in done}:
    mine = [e for e in entries if e.get("discipline") == disc]; files = []
    for i in range(0, max(1, len(mine)), 1000):
        fn = f"articles-index/by-discipline/{slugify(disc)}-{i // 1000 + 1:04d}.json"; files.append(fn)
        write(R / fn, json.dumps(mine[i:i + 1000], ensure_ascii=False, separators=(",", ":")))
    disc_shards[disc] = files
by_day, by_disc = {}, {}
for e in entries:
    d = str(e.get("indexed_at") or e.get("published_at", ""))[:10]
    if d: by_day[d] = by_day.get(d, 0) + 1
    by_disc[e.get("discipline", "")] = by_disc.get(e.get("discipline", ""), 0) + 1
write(R / "articles-index.json", json.dumps({
    "total": len(entries), "page_size": 10, "shard_size": 1000,
    "pages": max(1, math.ceil(len(entries) / 10)), "shards": shards,
    "by_day": by_day, "by_discipline": by_disc, "discipline_shards": disc_shards,
    "latest": entries[:12]}, ensure_ascii=False, separators=(",", ":")))
write(R / "code-registry.json", json.dumps(registry, ensure_ascii=False, indent=1, sort_keys=True))
write(R / "code-legacy.json", json.dumps(legacy, ensure_ascii=False, indent=1, sort_keys=True))
# Lacuna 1 (2026-12-27): codigo so no resolver-map nao resolve, pois o
# resolvedor le so resolve-map.json. Copia os faltantes, sem apagar nada.
for _k, _url in rmap.items():
    if _k not in amap:
        _titulo = _url.rstrip("/").split("/")[-1].replace("-", " ").replace(".html", "") or _url
        _disc = "Central de Estudos" if "matematico10.com.br" in _url else "Projeto"
        amap[_k] = {"code": _k, "title": _titulo, "discipline": _disc, "url": _url}
write(R / "resolver-map.json", json.dumps(rmap, ensure_ascii=False, separators=(",", ":")))
write(R / "resolve-map.json", json.dumps(amap, ensure_ascii=False, separators=(",", ":")))

# 5. Sitemap + feed: append only the new URLs/entries.
sm = sorted(R.glob("sitemap-articles-*.xml"))
if sm:
    t = sm[-1].read_text(encoding="utf-8")
    add = "".join(f"<url><loc>{p['url'].rstrip('/')}/articles/{a['slug']}/</loc>"
                  f"<lastmod>{a.get('published_at','')}</lastmod></url>\n" for p, a, _ in done)
    write(sm[-1], t.replace("</urlset>", add + "</urlset>"))
feed = R / "feed.xml"
if feed.exists():
    t = feed.read_text(encoding="utf-8")
    add = "".join(
        f"<entry><title>{html.escape(a.get('title',''))}</title>"
        f"<link href=\"{p['url'].rstrip('/')}/articles/{a['slug']}/\"/>"
        f"<id>{p['url'].rstrip('/')}/articles/{a['slug']}/</id>"
        f"<updated>{a.get('published_at','')}</updated>"
        f"<summary>{html.escape(str(a.get('abstract',''))[:500])}</summary></entry>"
        for p, a, _ in done)
    t = re.sub(r"<updated>[^<]*</updated>", f"<updated>{done[0][1].get('published_at','')}</updated>", t, count=1)
    write(feed, t.replace("<rights>CC BY 4.0</rights>", "<rights>CC BY 4.0</rights>" + add, 1))

# 6. Verify ONLY the new codes (registered, exact URL, data file present).
errors = []
for p, a, code in done:
    slug = a["slug"]; url = f"{p['url'].rstrip('/')}/articles/{slug}/"
    if rmap.get(code) != url: errors.append(f"{slug}: code not registered to {url}")
    if (amap.get(code) or {}).get("url") != url: errors.append(f"{slug}: resolve-map entry wrong")
    if not (R / "data" / f"{slug}.json").exists(): errors.append(f"{slug}: data file missing")
    if not re.fullmatch(r"[A-Za-z0-9]{12}", code): errors.append(f"{slug}: invalid code {code}")
log(f'etapa=verificacao erros={errors} total_antes={TOTAL_ANTES} total_depois={len(entries)} indexados={len(done)} aguardando={waiting} arquivos_alterados={len(CHANGED)} {CHANGED}'); log('commit/push: etapa seguinte do workflow (git commit/push); arquivos_alterados=0 significa nada mudou'); finish(f'INDEXOU {len(done)} / NOVOS {len(new)} / AGUARDANDO {len(waiting)} / total {TOTAL_ANTES}->{len(entries)}' + (' / ERRO etapa=verificacao ' + str(errors) if errors else '') + (' / ERRO etapa=buscar-article.json (parcial)' if waiting else '')); print(f"sync: {len(done)} new paper(s) indexed, total {len(entries)}"
      + (f", {len(waiting)} waiting article.json: {', '.join(waiting)}" if waiting else ""))
for _, a, code in done:
    print(f"  + {a.get('discipline','')} {a['slug']} Dragonfly-{code}")
if errors:
    print("SYNC FAILED:\n" + "\n".join(errors)); raise SystemExit(1)

# 7. Programinha a parte (sem alterar o indexador): PDF, LaTeX e codigo.
# INDICE-MARCA dragonfly/program/sync_central.py#P07-fix-links
def fix_links():
    rules = [
        "/api/submit-article https://d-fly-teste-envio.netlify.app/api/submit-article 200",
        "/api/resolve/* /resolve-map.json 200",
        "/r/* /resolver 200",
        "/urn/* /resolver 200",
        "/download /resolver 200",
    ]
    write(R / "_redirects", "\n".join(rules) + "\n")
    log("etapa=fix_links regras=5")
fix_links()
