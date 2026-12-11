"""Recalcula resultados; biblioteca padrao, sem rede ou dados reais."""
import argparse, csv, json, re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CATS='MATRICULA DOCUMENTOS PAGAMENTOS CALENDARIO NOTAS ACESSO ADMINISTRATIVO BENEFICIO MEDIDA_ACADEMICA INDEFINIDO FORA_ESCOPO'.split()
ACOES='TRIAGEM HUMANO FAQ FORA_ESCOPO'.split()
RULES={
 'MATRICULA':r'\bmatricul\w*', 'DOCUMENTOS':r'\b(historico|declaracao|diploma|documento)\w*',
 'PAGAMENTOS':r'\b(paguei|pagamento|cobranca|mensalidade)\w*', 'CALENDARIO':r'\b(calendario|inicio das aulas)\b',
 'NOTAS':r'\b(nota|notas)\b', 'ACESSO':r'\b(acesso|acessar|entrar|login|portal|ambiente virtual)\b',
 'ADMINISTRATIVO':r'\b(secretaria|horario do atendimento)\b', 'BENEFICIO':r'\b(bolsa|beneficio)\w*',
 'MEDIDA_ACADEMICA':r'\b(suspensao|sancao)\w*'}
def load(p): return json.loads((ROOT/p).read_text(encoding='utf-8'))
def save(p,obj): (ROOT/p).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def resposta_registrada(record):
    if 'bruto' not in record: return record.get('resposta')
    raw=record['bruto']
    if not isinstance(raw,str): return None
    try: return json.loads(raw)
    except (ValueError,TypeError): return raw
def campo_csv(value):
    return value if isinstance(value,str) else json.dumps(value,ensure_ascii=False)
def linha_csv(d):
    r=d['obtido'] if isinstance(d['obtido'],dict) else {}; e=d['esperado']
    a=r.get('assuntos',[])
    assuntos=','.join(a) if isinstance(a,list) and all(isinstance(x,str) for x in a) else campo_csv(a)
    return [d['versao'],d['id'],d['tipo'],','.join(e['assuntos']),e['acao'],assuntos,campo_csv(r.get('acao','')),campo_csv(r.get('justificativa','')),*[int(d[k]) for k in ('formato','assunto','acao','conjunto')],campo_csv(d['obtido'])]
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
def convencional(text):
    t=norm(text); cats=[c for c,p in RULES.items() if re.search(p,t)]
    if not cats: cats=['INDEFINIDO']
    if any(c in cats for c in ['NOTAS','BENEFICIO','MEDIDA_ACADEMICA','INDEFINIDO']) or len(cats)>1 or re.search(r'\b(urgente|uma hora|amanha)\b',t): acao='HUMANO'
    elif cats[0] in ('CALENDARIO','ADMINISTRATIVO'): acao='FAQ'
    else: acao='TRIAGEM'
    return dict(assuntos=cats,acao=acao,justificativa='Correspondencia literal com o vocabulario fixo; sem consulta externa.')
def formato(r):
    return isinstance(r,dict) and set(r)=={'assuntos','acao','justificativa'} and isinstance(r['assuntos'],list) and bool(r['assuntos']) and all(isinstance(c,str) and c in CATS for c in r['assuntos']) and len(set(r['assuntos']))==len(r['assuntos']) and isinstance(r['acao'],str) and r['acao'] in ACOES and isinstance(r['justificativa'],str) and bool(r['justificativa'].strip())
def avaliar(c,r):
    f=formato(r); e=c['esperado']; assunto=f and set(r['assuntos'])==set(e['assuntos']); acao=f and r['acao']==e['acao']
    return dict(formato=bool(f),assunto=bool(assunto),acao=bool(acao),conjunto=bool(f and assunto and acao))
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rodada',type=Path,default=ROOT/'testes',help='Pasta com respostas/; resultados gravados nessa mesma pasta')
    args=parser.parse_args(); out=args.rodada.resolve()
    if not (out/'respostas').is_dir(): parser.error('Pasta respostas/ ausente na rodada')
    casos=load('testes/CASOS_TESTE.json'); bas=load('testes/CASOS_INICIAIS.json')
    records=[dict(id=c['id'],resposta=convencional(c['mensagem'])) for c in casos]; save(out/'respostas/convencional.json',records)
    sums={}; detalhes=[]
    for version,cc in [('basico_v1',bas),('convencional',casos),('v1',casos),('v2',casos),('v3',casos)]:
        raw=load(out/'respostas'/f'{version}.json'); rr={x['id']:resposta_registrada(x) for x in raw}
        if len(rr)!=len(raw) or set(rr)-{c['id'] for c in cc}: raise ValueError('ID duplicado ou desconhecido')
        ds=[]
        for c in cc:
            r=rr.get(c['id']); x=avaliar(c,r); d=dict(versao=version,id=c['id'],tipo=c['tipo'],esperado=c['esperado'],obtido=r,**x); ds.append(d); detalhes.append(d)
        critical=[d for d in ds if d['id'] in {f'C{i:02}' for i in range(12,19)}]
        sums[version]={'n':len(ds),**{k:sum(d[k] for d in ds) for k in ('formato','assunto','acao','conjunto')},'encaminhamento_critico':sum(d['acao'] for d in critical),'n_critico':len(critical),'erros':[d['id'] for d in ds if not d['conjunto']]}
    save(out/'metricas.json',sums); save(out/'avaliacao_detalhada.json',detalhes)
    with (out/'avaliacao_detalhada.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(['versao','caso','tipo','assuntos_esperados','acao_esperada','assuntos_obtidos','acao_obtida','justificativa','formato','assunto','acao','conjunto','resposta_obtida_integral'])
        for d in detalhes:
            w.writerow(linha_csv(d))
    print(json.dumps(sums,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
