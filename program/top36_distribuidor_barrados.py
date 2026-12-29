#!/usr/bin/env python3
"""INDICE-MARCA: TOP 36 distribuidor de barrados com entrega MMC (separado, decisão Paulo 2026-12-29)
TOP 36 separado, NÃO dentro do TOP 20. Auditor 36 confere
(--auditar36: totais iguais ±1, sem duplicar, mesmo slug/código, aprovado fora,
sha256 do resumo batendo). Índice único/README: seção TOP 36.
Distribuidor automático de barrados Dragonfly.
Exclui já corrigidos/aprovados (slug presente em corrigidos*), deduplica
(disciplina,slug,codigo), distribui igualmente (round-robin estratificado
por disciplina) entre IAs ativas nomeadas. Mesmo slug/código preservados.
Uso: distribuidor_barrados.py --ias a,b,c --saida DIR [--erro-real F] [--base DIR]
MMC TOP 36 pedaços pequenos: cada parte é reordenada por MMC proporcional
(disciplina menor espalhada, sem ficar para o fim) e fatiada em pedaços de
--pedaco (padrão 20): pedacos/<ia>/pedaco-NNN.json + fila-<ia>.json com
confirmação pendente por pedaço (total do pedaço, acumulado, sha256).
"""
import argparse, base64, collections, hashlib, json, os, pathlib, shutil, subprocess, sys
from datetime import datetime
from zoneinfo import ZoneInfo

def load(p): return json.loads(pathlib.Path(p).read_text())
def sha(b): return hashlib.sha256(b).hexdigest()

def mmc_ordem(v):
    """MMC proporcional: cada disciplina espalhada pela parte inteira
    (chave = posição/total da disciplina); menor não fica para o fim."""
    grupos=collections.defaultdict(list)
    for x in sorted(v,key=lambda x:(x['disciplina'],x['slug'],x.get('codigo') or '')):
        grupos[x['disciplina']].append(x)
    marcados=[]
    for disc,lista in grupos.items():
        for i,x in enumerate(lista):
            marcados.append(((i+0.5)/len(lista),disc,x['slug'],x))
    marcados.sort(key=lambda t:(t[0],t[1],t[2]))
    return [x for *_,x in marcados]

def entregar_github(out, repo, ias):
    """Entrega real TOP 36: cada pedaco/fila/resumo vira arquivo publico no GitHub.
    Idempotente: mesmo conteudo nao gera commit novo. Sem segredo no codigo (usa gh logado)."""
    if os.environ.get('GITHUB_ACTIONS') and pathlib.Path('.git').exists():
        # Rodando sozinho no GitHub Actions (Paulo 2026-12-29): copia para
        # top36-entrega/<ia>/ no checkout e faz UM commit; sem mudanca, sem commit.
        destino_base=pathlib.Path('top36-entrega')
        pares=[(out/'resumo.json', destino_base/'resumo.json')]
        for ia in ias:
            pares += [(out/f'fila-{ia}.json', destino_base/f'fila-{ia}.json'),
                      (out/f'recebimento-{ia}.json', destino_base/f'recebimento-{ia}.json')]
            pares += [(f, destino_base/ia/f.name) for f in sorted((out/'pedacos'/ia).glob('pedaco-*.json'))]
        mudados=iguais=0
        for origem,destino in pares:
            if not origem.exists(): continue
            destino.parent.mkdir(parents=True,exist_ok=True)
            if destino.exists() and destino.read_bytes()==origem.read_bytes(): iguais+=1; continue
            shutil.copyfile(origem,destino); mudados+=1
        subprocess.run(['git','add','top36-entrega'],check=True)
        if subprocess.run(['git','diff','--cached','--quiet']).returncode==0:
            print(f"TOP36 ENTREGA GITHUB repo={repo} enviados=0 iguais_sem_commit={iguais} pasta=top36-entrega/ idempotente=1")
            return 0
        subprocess.run(['git','config','user.name','dragonfly-bot'],check=True)
        subprocess.run(['git','config','user.email','actions@github.com'],check=True)
        subprocess.run(['git','commit','-m','TOP36 entrega automatica: distribuicao igual nas pastas das IAs [CI Skip]'],check=True)
        subprocess.run(['git','pull','--rebase','origin','main'],check=True)
        subprocess.run(['git','push'],check=True)
        print(f"TOP36 ENTREGA GITHUB repo={repo} enviados={mudados} iguais_sem_commit={iguais} pasta=top36-entrega/ commit_unico=1")
        return mudados
    enviados=iguais=0
    arquivos=[out/'resumo.json']
    for ia in ias:
        arquivos += [out/f'fila-{ia}.json', out/f'recebimento-{ia}.json']
        arquivos += sorted((out/'pedacos'/ia).glob('pedaco-*.json'))
    for f in arquivos:
        if not f.exists(): continue
        rel=f.relative_to(out)
        if rel.parts[0]=='pedacos': destino=f"top36-entrega/{rel.parts[1]}/{rel.parts[2]}"
        elif rel.name=='resumo.json': destino="top36-entrega/resumo.json"
        else: destino=f"top36-entrega/{rel.name}"
        blob=f.read_bytes()
        atual=subprocess.run(['gh','api',f'repos/{repo}/contents/{destino}','--jq','.sha'],capture_output=True,text=True)
        sha_atual=atual.stdout.strip() if atual.returncode==0 else ''
        # confere conteudo atual para idempotencia
        if sha_atual:
            cur=subprocess.run(['gh','api',f'repos/{repo}/contents/{destino}','--jq','.content'],capture_output=True,text=True)
            try:
                if base64.b64decode(cur.stdout)==blob:
                    iguais+=1; continue
            except Exception: pass
        payload={'message':f'TOP36 entrega {destino} (central andradepsageral2)','content':base64.b64encode(blob).decode()}
        if sha_atual: payload['sha']=sha_atual
        r=subprocess.run(['gh','api','-X','PUT',f'repos/{repo}/contents/{destino}','--input','-'],input=json.dumps(payload),capture_output=True,text=True)
        assert r.returncode==0, f'entrega falhou {destino}: {r.stderr[:300]}'
        enviados+=1
    print(f"TOP36 ENTREGA GITHUB repo={repo} enviados={enviados} iguais_sem_commit={iguais} pasta=top36-entrega/")
    return enviados

def main():
    ap=argparse.ArgumentParser()
    home=pathlib.Path.home()
    ap.add_argument('--ias',default='andradepsageral,ccbuirapuru,revistazen10,10matematico10,a78247431')
    ap.add_argument('--base',default=str(home/'workspace/dragonfly/barrados-15168-20261227'))
    ap.add_argument('--erro-real',default=None)
    ap.add_argument('--auditar36',action='store_true',help='Auditor 36 confere a distribuição gerada')
    ap.add_argument('--pedaco',type=int,default=20,help='tamanho máximo do pedaço pequeno por IA (padrão 20)')
    ap.add_argument('--saida',default=str(home/'workspace/dragonfly/barrados-distribuicao-auto'))
    ap.add_argument('--entregar-github',action='store_true',help='TOP36: sobe pedacos+fila+resumo para dragonfly-2 top36-entrega/<ia>/ (entrega real, IAs pegam pelo GitHub)')
    ap.add_argument('--repo-entrega',default='andradepsa/dragonfly-2')
    a=ap.parse_args()
    ias=[x.strip() for x in a.ias.split(',') if x.strip()]
    assert ias and len(ias)==len(set(ias)), 'IAs vazias/duplicadas'
    assert a.pedaco>=1, 'pedaco deve ser >=1'
    base=pathlib.Path(a.base); erro=pathlib.Path(a.erro_real or base/'erro-real.json')
    bruto=load(erro)
    if isinstance(bruto,dict): itens=bruto.get('itens') or bruto.get('items') or []; fonte_gerado=bruto.get('gerado')
    else: itens=bruto; fonte_gerado=None
    assert itens, 'lista vazia/sem itens'
    aprovados={p.stem for d in base.glob('corrigidos*') if d.is_dir() for p in d.glob('*.json')}
    vistos=set(); restantes=[]; excl_aprov=excl_dup=0
    for x in itens:
        chave=(x['disciplina'],x['slug'],x.get('codigo'))
        if x['slug'] in aprovados: excl_aprov+=1; continue
        if chave in vistos: excl_dup+=1; continue
        vistos.add(chave); restantes.append(x)
    # estratificado: ordena disciplina,slug; round-robin contínuo = partes iguais ±1
    restantes.sort(key=lambda x:(x['disciplina'],x['slug'],x.get('codigo') or ''))
    partes={ia:[] for ia in ias}
    for i,x in enumerate(restantes): partes[ias[i%len(ias)]].append(x)
    # prova: sem duplicar entre partes, união = restantes
    todas=[(x['disciplina'],x['slug'],x.get('codigo')) for v in partes.values() for x in v]
    assert len(todas)==len(set(todas))==len(restantes), 'duplicação/perda na distribuição'
    assert not any(x['slug'] in aprovados for v in partes.values() for x in v), 'aprovado vazou'
    out=pathlib.Path(a.saida); out.mkdir(parents=True,exist_ok=True)
    agora=fonte_gerado or datetime.now(ZoneInfo('America/Sao_Paulo')).isoformat(timespec='seconds')
    resumo={'gerado_em':agora,'assinatura':'andradepsageral2@gmail.com (central, TOP 36)','ias_ativas':ias,
      'total_erro_real':len(itens),'excluidos_ja_corrigidos_aprovados':excl_aprov,
      'excluidos_duplicados':excl_dup,'total_restante':len(restantes),'partes':{}}
    for ia,v in partes.items():
        blob=(json.dumps(v,ensure_ascii=False,indent=1)+'\n').encode()
        f=out/f'parte-{ia}.json'; f.write_bytes(blob)
        rec={'ia':ia,'total':len(v),'arquivo':str(f),'sha256':sha(blob),
             'recebimento':'pendente_confirmacao_da_ia',
             'itens':[{'disciplina':x['disciplina'],'slug':x['slug'],'codigo':x.get('codigo')} for x in v]}
        (out/f'recebimento-{ia}.json').write_text(json.dumps(rec,ensure_ascii=False,indent=1)+'\n')
        # MMC TOP 36: pedaços pequenos + fila da IA, confirmação por pedaço
        ordenada=mmc_ordem(v)
        assert sorted((x['disciplina'],x['slug'],x.get('codigo')) for x in ordenada)== \
          sorted((x['disciplina'],x['slug'],x.get('codigo')) for x in v), 'MMC perdeu/duplicou'
        pdir=out/'pedacos'/ia; pdir.mkdir(parents=True,exist_ok=True)
        pedacos=[]; acumulado=0
        for n in range(0,len(ordenada),a.pedaco):
            ped=ordenada[n:n+a.pedaco]; acumulado+=len(ped)
            pblob=(json.dumps(ped,ensure_ascii=False,indent=1)+'\n').encode()
            pf=pdir/f'pedaco-{len(pedacos)+1:03d}.json'; pf.write_bytes(pblob)
            pedacos.append({'ordem':len(pedacos)+1,'arquivo':str(pf),'total':len(ped),
              'acumulado':acumulado,'sha256':sha(pblob),
              'confirmacao':'pendente_confirmacao_da_ia',
              'disciplinas':dict(sorted(collections.Counter(x['disciplina'] for x in ped).items())),
              'itens':[{'disciplina':x['disciplina'],'slug':x['slug'],'codigo':x.get('codigo')} for x in ped]})
        assert acumulado==len(v) and all(p['total']<=a.pedaco for p in pedacos)
        fila={'ia':ia,'total':len(v),'tamanho_pedaco':a.pedaco,'total_pedacos':len(pedacos),
              'assinatura':'andradepsageral2@gmail.com (central, TOP 36)','pedacos':pedacos}
        (out/f'fila-{ia}.json').write_text(json.dumps(fila,ensure_ascii=False,indent=1)+'\n')
        resumo['partes'][ia]={'total':len(v),'arquivo':str(f),'sha256':sha(blob),
          'recebimento':f'recebimento-{ia}.json (pendente_confirmacao_da_ia)',
          'fila':f'fila-{ia}.json','tamanho_pedaco':a.pedaco,'total_pedacos':len(pedacos),
          'pedacos_totais':[p['total'] for p in pedacos],
          'disciplinas':dict(sorted(collections.Counter(x['disciplina'] for x in v).items()))}
    (out/'resumo.json').write_text(json.dumps(resumo,ensure_ascii=False,indent=1)+'\n')
    print(json.dumps({k:resumo[k] for k in ('total_erro_real','excluidos_ja_corrigidos_aprovados','excluidos_duplicados','total_restante')},ensure_ascii=False))
    print({ia:len(v) for ia,v in partes.items()})
    if a.auditar36:
        totais=[len(v) for v in partes.values()]
        assert max(totais)-min(totais)<=1, 'Auditor36: partes desiguais'
        total_pedacos=0; chaves_pedacos=[]
        for ia,v in partes.items():
            blob=(out/f'parte-{ia}.json').read_bytes()
            assert sha(blob)==resumo['partes'][ia]['sha256'], f'Auditor36: sha {ia}'
            assert len(load(out/f'parte-{ia}.json'))==len(v)
            fila=load(out/f'fila-{ia}.json')
            assert fila['total']==len(v) and fila['total_pedacos']==len(fila['pedacos'])
            assert sum(p['total'] for p in fila['pedacos'])==len(v), f'Auditor36: soma pedacos {ia}'
            assert fila['pedacos'][-1]['acumulado']==len(v) if fila['pedacos'] else len(v)==0
            for p in fila['pedacos']:
                total_pedacos+=1
                assert 1<=p['total']<=a.pedaco and p['confirmacao']=='pendente_confirmacao_da_ia'
                pblob=pathlib.Path(p['arquivo']).read_bytes()
                assert sha(pblob)==p['sha256'] and len(json.loads(pblob))==p['total']
                chaves_pedacos += [(i['disciplina'],i['slug'],i['codigo']) for i in p['itens']]
        assert len(chaves_pedacos)==len(set(chaves_pedacos))==len(restantes), 'Auditor36: pedacos duplicam/perdem'
        print(f"AUDITOR36 OK total={len(restantes)} partes={totais} pedacos={total_pedacos} tamanho_pedaco={a.pedaco} sem_duplicar=1 mesmo_slug_codigo=1 aprovado_fora=1 confirmacao_por_pedaco=1")
    if a.entregar_github: entregar_github(out, a.repo_entrega, ias)
    return 0
if __name__=='__main__': sys.exit(main())
