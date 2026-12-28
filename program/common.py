# =====================================================================
# INDICE DO PROGRAMA PARA IAS (Paulo, 2026-12-27 09:31 America/Sao_Paulo)
# Programa: program/common.py | TOP 2 base comum | Auditor confere pelo TOP
# Resumo: constantes, padrao, menu, codigo e funcoes comuns de todos.
# Partes e funcoes, linha exata:
#   norm linha 0196
#   word_count linha 0200
#   parse_published_at linha 0206
#   published_iso linha 0219
#   published_long linha 0223
#   published_citation_date linha 0229
#   minify_html linha 0235
#   minify_js linha 0250
#   slugify linha 0257
#   sentences linha 0260
#   shingles linha 0263
#   sim linha 0266
#   cited_numbers linha 0269
#   expected_sections linha 0278
#   recognized_source linha 0286
#   bare_code linha 0301
#   display_code linha 0307
#   validate_code linha 0322
#   mint_code linha 0326
#   mint_codes linha 0333
#   bind_code linha 0340
#   resolve_code linha 0349
#   site_nav linha 0360
# Entrada: configuracao do repo.
# Saida: funcoes importadas pelos outros programas.
# Quem chama: manual ou importado por outro programa, conferir antes de apagar.
# Erro que pega ou evita: ver resumo e Auditor do TOP, erro volta com prova, nunca em silencio.
# Teste: compilar, teste do programa quando houver e rodada real do Auditor do TOP.
# Dependencia: GitHub e arquivo pronto; sem prova vira quarentena no Auditor.
# Cloudflare: proibido chamar vazio, de teste ou codigo por codigo, cota de 100 mil intacta.
# Volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar.
# =====================================================================
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 49 | dragonfly/program/common.py | base TOP 2 | estado: usado, base de todos
# Resumo: constantes, padrao, menu, codigo e funcoes comuns
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly/program/common.py#P01-norm | parte norm | linha 0196
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P02-word-count | parte word_count | linha 0200
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P03-parse-published-at | parte parse_published_at | linha 0206
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P04-published-iso | parte published_iso | linha 0219
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P05-published-long | parte published_long | linha 0223
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P06-published-citation-date | parte published_citation_date | linha 0229
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P07-minify-html | parte minify_html | linha 0235
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P08-minify-js | parte minify_js | linha 0250
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P09-slugify | parte slugify | linha 0257
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P10-sentences | parte sentences | linha 0260
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P11-shingles | parte shingles | linha 0263
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P12-sim | parte sim | linha 0266
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P13-cited-numbers | parte cited_numbers | linha 0269
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P14-expected-sections | parte expected_sections | linha 0278
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P15-recognized-source | parte recognized_source | linha 0286
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P16-bare-code | parte bare_code | linha 0301
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P17-display-code | parte display_code | linha 0307
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P18-validate-code | parte validate_code | linha 0322
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P19-mint-code | parte mint_code | linha 0326
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P20-mint-codes | parte mint_codes | linha 0333
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P21-bind-code | parte bind_code | linha 0340
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P22-resolve-code | parte resolve_code | linha 0349
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly/program/common.py#P23-site-nav | parte site_nav | linha 0360
#   entrada: paper JSON | saida: valores padrao | quem chama: generate_article, showcase, fila, github_api
#   erro que pega: divergencia desta parte contra o esperado do base TOP 2, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
import json,pathlib,re,unicodedata,datetime,os,secrets,string
# SINGLE PATTERN (Paulo 2026-12-20): the pattern (program, standard, sources)
# lives ONLY in the central repository. PATTERN = where this program lives.
# R = data root being published (central itself, or one thin discipline repo
# via DRAGONFLY_ROOT). Disciplines carry no program copies anymore.
PATTERN=pathlib.Path(__file__).resolve().parent.parent
R=pathlib.Path(os.environ.get('DRAGONFLY_ROOT') or PATTERN).resolve()
CFG=json.loads((PATTERN/"config.json").read_text(encoding="utf-8"))
if R!=PATTERN and (R/"config.json").exists():
    # thin discipline: only its identity overrides the single central pattern
    _own=json.loads((R/"config.json").read_text(encoding="utf-8"))
    for _k in ("project","discipline","disciplines","discipline_code","volume","site_base"):
        if _k in _own: CFG[_k]=_own[_k]
    CFG.pop("projects",None)
# INDICE-MARCA dragonfly/program/common.py#P01-norm
def norm(s):
    s=unicodedata.normalize("NFKD",str(s).lower()); s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]"," ",s).split()
# INDICE-MARCA dragonfly/program/common.py#P02-word-count
def word_count(a):
    t=a.get("abstract","")+" "+" ".join(s.get("title","")+" "+s.get("text","") for s in a.get("sections",[]))
    return len(t.split())

MONTHS=["January","February","March","April","May","June","July","August","September","October","November","December"]
# INDICE-MARCA dragonfly/program/common.py#P03-parse-published-at
def parse_published_at(a):
    """Required publication timestamp, UTC/GMT only: 2026-12-20T22:05:00Z.
    Returns aware UTC datetime or None if missing/invalid/not UTC."""
    v=a.get("published_at") if isinstance(a,dict) else None
    if not isinstance(v,str): return None
    m=re.fullmatch(r"(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}(?::\d{2})?)(Z|\+00:00)",v.strip())
    if not m: return None
    try:
        dt=datetime.datetime.fromisoformat(m.group(1)+"T"+m.group(2)+"+00:00")
    except ValueError:
        return None
    return dt.astimezone(datetime.timezone.utc)
# INDICE-MARCA dragonfly/program/common.py#P04-published-iso
def published_iso(a):
    dt=parse_published_at(a)
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ") if dt else ""
# INDICE-MARCA dragonfly/program/common.py#P05-published-long
def published_long(a):
    """Visible full date + Greenwich time: 20 December 2026, 22:05 UTC (GMT)."""
    dt=parse_published_at(a)
    if not dt: return ""
    return f"{dt.day} {MONTHS[dt.month-1]} {dt.year}, {dt:%H:%M} UTC (GMT)"
# INDICE-MARCA dragonfly/program/common.py#P06-published-citation-date
def published_citation_date(a):
    dt=parse_published_at(a)
    return dt.strftime("%Y/%m/%d") if dt else ""

# --- Shared helpers (single source; pre-test, quality, generators reuse) ---
# INDICE-MARCA dragonfly/program/common.py#P07-minify-html
def minify_html(s):
    """Safe HTML minification for every generated page (Paulo 2026-12-20):
    delivery is already Brotli (Cloudflare) / gzip (GitHub Pages); this
    shrinks the source too. script/style/pre/textarea bodies untouched."""
    parts=re.split(r"(<(?:script|style|pre|textarea)\b.*?</(?:script|style|pre|textarea)>)",str(s),flags=re.S|re.I)
    out=[]
    for part in parts:
        if re.match(r"<(?:script|style|pre|textarea)\b",part,re.I): out.append(part);continue
        part=re.sub(r"<!--(?!\[if).*?-->","",part,flags=re.S)
        part=re.sub(r">\s+<","><",part)
        part=re.sub(r"[ \t]+\n","\n",part);part=re.sub(r"\n[ \t]+","\n",part)
        part=re.sub(r"\n{2,}","\n",part)
        out.append(part)
    return "".join(out).strip()+"\n"
# INDICE-MARCA dragonfly/program/common.py#P08-minify-js
def minify_js(s):
    """Conservative JS shrink (Paulo 2026-12-20): drop full-line comments,
    blank lines and indentation only; line breaks kept (ASI-safe), strings
    and template literals untouched."""
    return "\n".join(l.strip() for l in str(s).splitlines()
                      if l.strip() and not l.strip().startswith("//"))+"\n"
# INDICE-MARCA dragonfly/program/common.py#P09-slugify
def slugify(s):
    return re.sub(r"[^a-z0-9]+","-",str(s).lower()).strip("-")
# INDICE-MARCA dragonfly/program/common.py#P10-sentences
def sentences(t):
    return [s.strip() for s in re.split(r"[.!?]+",str(t)) if len(s.split())>=4]
# INDICE-MARCA dragonfly/program/common.py#P11-shingles
def shingles(words,n=8):
    return {" ".join(words[i:i+n]) for i in range(max(0,len(words)-n+1))}
# INDICE-MARCA dragonfly/program/common.py#P12-sim
def sim(a,b):
    return len(a&b)/max(1,min(len(a),len(b))) if a and b else 0
# INDICE-MARCA dragonfly/program/common.py#P13-cited-numbers
def cited_numbers(body):
    out=[]
    for grp in re.findall(r"\[([0-9]+(?:\s*,\s*[0-9]+)*)\]",str(body)):
        out+=[int(x) for x in grp.split(",")]
    return out
MIDDLE_SECTIONS={"research":("Method","Results and Discussion"),
                 "case-study":("Method","Results and Discussion"),
                 "game-design":("Method","Development and Discussion")}
# INDICE-MARCA dragonfly/program/common.py#P14-expected-sections
def expected_sections(t):
    m,r=MIDDLE_SECTIONS.get(t,("Approach","Development and Discussion"))
    return ["Introduction","Theoretical Background",m,r,"Conclusion"]
try:
    THEORETICAL_SOURCES=json.loads((PATTERN/"theoretical-base-sources.json").read_text(encoding="utf-8"))["sources"]
except Exception:
    THEORETICAL_SOURCES=[]
# INDICE-MARCA dragonfly/program/common.py#P15-recognized-source
def recognized_source(r):
    """Match a reference against the recognized scientific-source registry
    (theoretical-base-sources.json) by source name/alias or URL domain.
    BNCC/MEC deliberately does not count: curricular alignment only."""
    if not isinstance(r,dict): return None
    src=" ".join(norm(r.get("source","")))+" "+" ".join(norm(r.get("database","")))
    urls=" ".join(str(r.get(k,"")).lower() for k in ("url","source_site"))
    for s in THEORETICAL_SOURCES:
        if any(d in urls for d in s["domains"]): return s
        if any((" "+a+" ") in (" "+src+" ") for a in s["aliases"]): return s
    return None

CODE_ALPHABET=string.ascii_letters+string.digits  # 62 symbols (Paulo 2026-12-21)
CODE_PREFIX="Dragonfly-"  # fixed part (Paulo 2026-12-21); changing part: 12 chars
# INDICE-MARCA dragonfly/program/common.py#P16-bare-code
def bare_code(v):
    """Internal form: only the 12 changing chars.
    Accepts Dragonfly-<12> or bare <12> (legacy bare <10> also passes through)."""
    s=str(v or "").strip()
    return s[len(CODE_PREFIX):] if s.lower().startswith(CODE_PREFIX.lower()) else s
# INDICE-MARCA dragonfly/program/common.py#P17-display-code
def display_code(v):
    """Shown form everywhere: Dragonfly-<12>, e.g. Dragonfly-SzPM65PEGhQE."""
    b=bare_code(v)
    return CODE_PREFIX+b if b else ""
# NOID-inspired minter/binder/resolver (Paulo 2026-12-21): adapted own
# implementation of the ideas in NOID (Nice Opaque Identifier, John A. Kunze /
# California Digital Library, CPAN Noid-0.424, 132062-byte tarball, BSD-type
# licence, Copyright 2002-2006 UC Regents): mint opaque identifiers without
# replacement, bind each code to its article in a registry, resolve code ->
# article. No NOID code copied: the original is Perl + BerkeleyDB and does not
# fit Cloudflare/GitHub Pages; this is the same model in Python/JS, secure
# randomness (secrets / crypto.getRandomValues), registry = code-registry.json
# + resolve-map.json. A resolver cannot find a code hidden in a private,
# hidden or login-only place; unregistered codes fall back to exact web search.
# INDICE-MARCA dragonfly/program/common.py#P18-validate-code
def validate_code(v):
    """True for Dragonfly-<12> or bare <12> (62-symbol alphabet)."""
    return bool(re.fullmatch(r"[A-Za-z0-9]{12}", bare_code(v)))
# INDICE-MARCA dragonfly/program/common.py#P19-mint-code
def mint_code(taken=()):
    """Mint one opaque 12-char code without replacement vs taken registry."""
    taken={bare_code(c) for c in taken if c}
    while True:
        c="".join(secrets.choice(CODE_ALPHABET) for _ in range(12))
        if c not in taken: return c
# INDICE-MARCA dragonfly/program/common.py#P20-mint-codes
def mint_codes(n,taken=()):
    """Mint n codes, none repeated within the batch or vs taken."""
    taken={bare_code(c) for c in taken if c}; out=[]
    for _ in range(n):
        c=mint_code(taken); taken.add(c); out.append(c)
    return out
# INDICE-MARCA dragonfly/program/common.py#P21-bind-code
def bind_code(bindings,code,article):
    """Bind code -> article (NOID binder); refuse rebinding to another slug."""
    b=bare_code(code)
    if not validate_code(b): raise ValueError(f"invalid Dragonfly code {code!r}")
    old=bindings.get(b)
    if old and old.get("slug")!=article.get("slug"):
        raise ValueError(f"Dragonfly code {b} already bound to {old.get('slug')}")
    bindings[b]=article; return bindings
# INDICE-MARCA dragonfly/program/common.py#P22-resolve-code
def resolve_code(bindings,code):
    """Resolve Dragonfly-<12>/bare <12> -> bound article dict or None."""
    return bindings.get(bare_code(code))

# Site menu (Paulo 2026-12-21): whole site, two rows of five.
# Row 1: Home, Start here, Sources, Statistics, Policies.
# Row 2: Organization chart, Atom feed, OAI-PMH, Sitemap, Identifier resolver.
SITE_NAV_CSS=("nav.sitenav{display:grid;grid-template-columns:repeat(5,1fr);gap:6px 14px;margin:16px 0}"
 "nav.sitenav a{margin:0}nav.sitenav .home{white-space:nowrap}"
 "@media(max-width:680px){nav.sitenav{display:flex;flex-wrap:wrap;gap:6px 14px}}")
# INDICE-MARCA dragonfly/program/common.py#P23-site-nav
def site_nav(prefix="",trophy=False):
    home=prefix or "./"
    cup=f'<a class="trophy"  href="{prefix}scoreboard.html" aria-label="Scoreboard" title="Scoreboard">\U0001f3c6</a>' if trophy else ''
    return ('<nav class="sitenav" aria-label="Site">'
      f'<span class="home"><a href="{home}">Home</a> '
      f'{cup}</span>'
      f'<a href="{prefix}start-here.html">Start here</a>'
      f'<a href="{prefix}sources.html">Sources</a>'
      f'<a href="{prefix}stats.html">Statistics</a>'
      f'<a href="{prefix}policies.html">Policies</a>'
      f'<a href="{prefix}organograma.html">Organization chart</a>'
      f'<a href="{prefix}feed.xml">Atom feed</a>'
      f'<a href="{prefix}oai.xml">OAI-PMH</a>'
      f'<a href="{prefix}sitemap.xml">Sitemap</a>'
      f'<a href="{prefix}resolver.html">Identifier resolver</a></nav>')
