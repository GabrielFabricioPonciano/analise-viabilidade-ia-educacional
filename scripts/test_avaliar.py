import unittest
from avaliar import formato, avaliar, convencional, load, linha_csv, resposta_registrada
class Teste(unittest.TestCase):
    def test_casos(self):
        cs=load('testes/CASOS_TESTE.json'); self.assertEqual(len(cs),20); self.assertEqual(len({c['id'] for c in cs}),20)
    def test_json_valido(self): self.assertTrue(formato({'assuntos':['ACESSO'],'acao':'TRIAGEM','justificativa':'Acesso.'}))
    def test_invalido(self):
        for r in [None,{}, {'assuntos':['ACESSO','ACESSO'],'acao':'TRIAGEM','justificativa':'x'}, {'assuntos':['X'],'acao':'TRIAGEM','justificativa':'x'}, {'assuntos':['ACESSO'],'acao':'ENVIAR','justificativa':'x'}]: self.assertFalse(formato(r))
    def test_ordem(self):
        c={'esperado':{'assuntos':['ACESSO','PAGAMENTOS'],'acao':'HUMANO'}}
        self.assertTrue(avaliar(c,{'assuntos':['PAGAMENTOS','ACESSO'],'acao':'HUMANO','justificativa':'x'})['conjunto'])
    def test_ausencia(self): self.assertFalse(avaliar({'esperado':{'assuntos':['ACESSO'],'acao':'HUMANO'}},None)['conjunto'])
    def test_baseline(self): self.assertEqual(convencional('Quero bolsa integral')['acao'],'HUMANO')
    def test_faq(self): self.assertEqual(convencional('Qual o calendário acadêmico?')['acao'],'FAQ')
    def test_exportacao_resposta_malformada(self):
        c={'esperado':{'assuntos':['ACESSO'],'acao':'TRIAGEM'}}
        for r in ['texto livre',42,[],None,{'assuntos':[3,None],'acao':{},'justificativa':[]} ,{'assuntos':None,'acao':'TRIAGEM','justificativa':'x'}]:
            d=dict(versao='v3',id='C01',tipo='teste',esperado=c['esperado'],obtido=r,**avaliar(c,r))
            self.assertFalse(d['conjunto']); self.assertEqual(len(linha_csv(d)),13)
    def test_resposta_bruta_valida(self):
        self.assertEqual(resposta_registrada({'bruto':'{"assuntos":["ACESSO"],"acao":"TRIAGEM","justificativa":"x"}'})['acao'],'TRIAGEM')
    def test_resposta_bruta_invalida(self):
        self.assertEqual(resposta_registrada({'bruto':'nao e JSON'}),'nao e JSON')
        self.assertIsNone(resposta_registrada({'bruto':None}))
if __name__=='__main__': unittest.main()
