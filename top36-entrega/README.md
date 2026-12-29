# TOP 36 entrega de barrados para corrigir

2026-12-29 America/Sao_Paulo, central andradepsageral2@gmail.com. Decisao Paulo: separado, TOP 36, nao dentro do TOP 20.

Cada IA pega so a sua pasta: top36-entrega/<ia>/pedaco-001.json em ordem, fila-<ia>.json diz ordem/total/sha. Corrige mesmo slug e mesmo codigo, confirma pedaco por pedaco em ordem (prefixo), republica pela fila de republicacao mesmo token.

Entrega real: program/top36_distribuidor_barrados.py --auditar36 --entregar-github sobe pedacos+fila+resumo aqui (idempotente, sem segredo, usa gh logado). Vigia: program/top36_vigia_mmc.py.

Estado 2026-12-29: codigo corrigido e provado dois sentidos (100 sintetico, 20x5, auditor OK; duplicado barrado). Pedacos reais 1510 (302x5) dependem do arquivo erro-real.json + corrigidos que so estao na maquina da andradepsageral; sem esse dado a central nao inventa distribuicao. Assim que o dado chegar, rodar com --entregar-github e os 80 pedacos aparecem aqui.
