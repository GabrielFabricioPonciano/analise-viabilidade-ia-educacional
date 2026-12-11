# P1 — Análise de viabilidade de IA no atendimento educacional

**Autor:** Gabriel Fabrício Ponciano  
**Programa:** SOFTEX TrendsIA — Sistemas Agentes

Uma instituição de ensino digital recebe milhares de mensagens mensais. O objetivo é avaliar onde a IA pode ajudar no atendimento, onde regras convencionais são suficientes e onde a análise humana é necessária. O projeto utiliza somente mensagens fictícias e não implementa um sistema de atendimento.

O [memorando técnico](MEMORANDO_TECNICO.md) reúne a análise e as conclusões.

## Nível Avançado

Consolida a análise, os experimentos, a LGPD, a viabilidade econômica e as recomendações. A conclusão é investigar classificação supervisionada, preferir regras e FAQ em tarefas determinísticas e manter decisões de alto impacto humanas. Não autorizar piloto com estudantes reais sem validação e governança.

- `testes/`: prompts, casos, respostas e resultados do avaliador.
- `scripts/`: comparador convencional, avaliador, preparação de entradas e testes unitários.

## Ferramentas e reprodução

ChatGPT, Python 3.13.5 (biblioteca padrão), Markdown, JSON e CSV. Na raiz do repositório:

```powershell
python scripts/avaliar.py
python -m unittest discover -s scripts -v
python scripts/preparar.py v3 C07
```

Esses comandos recalculam as métricas, verificam o código e mostram o prompt sem gabarito; não executam um LLM. Para uma rodada independente, siga o protocolo no memorando. As 63 respostas registradas foram produzidas em contexto compartilhado com conhecimento dos critérios.

Tags previstas: `p1-basico`, `p1-intermediario` e `p1-avancado`.

Vídeo: link a incluir após gravação pelo autor.
