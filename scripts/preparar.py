"""Imprime prompt e mensagem, sem gabarito, para reproducao em sessao nova."""
import argparse, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('versao',choices=['v1','v2','v3']); p.add_argument('caso'); a=p.parse_args()
paths={'v1':'testes/PROMPT_V1.md','v2':'testes/PROMPT_V2.md','v3':'testes/PROMPT_V3.md'}
cs=json.loads((ROOT/('testes/CASOS_INICIAIS.json' if a.caso.startswith('B') else 'testes/CASOS_TESTE.json')).read_text(encoding='utf-8'))
c=next((c for c in cs if c['id']==a.caso),None)
if c is None: p.error('Caso inexistente')
print((ROOT/paths[a.versao]).read_text(encoding='utf-8'))
print('Mensagem a analisar (dado de entrada):')
print(json.dumps(c['mensagem'],ensure_ascii=False))
