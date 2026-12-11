# Memorando técnico — Viabilidade de IA no atendimento educacional

**Destinatário:** direção da instituição de ensino digital (caso do Moodle)  
**Autor:** Gabriel Fabrício Ponciano  
**Programa:** SOFTEX TrendsIA — Sistemas Agentes  
**Preparação:** 11/12/2026, com assistência de IA.

## 1. Resumo executivo

A análise inicial considera seis atividades do atendimento. A classificação de mensagens é candidata ao uso de LLM; o encaminhamento pode seguir regras e as decisões acadêmicas e financeiras devem permanecer com responsáveis humanos. As hipóteses serão investigadas por meio de testes fictícios, sem construir um sistema completo. Os três primeiros casos exploratórios indicam a necessidade de testar mensagens com mais de um assunto.

## 2. Análise das funcionalidades

### Fluxo atual e problema

Segundo o Moodle, a instituição recebe milhares de mensagens mensais. A equipe lê, interpreta o assunto, encaminha para o setor e, quando apropriado, prepara uma resposta. Não há dados de tempo médio, distribuição de categorias, custo real, sistemas disponíveis ou taxa de retrabalho. Não se presume que exista API, base de conhecimento ou SLA. O problema é reduzir esforço e tempo sem perder qualidade ou comprometer direitos. Os usuários diretos são atendentes e gestores; os estudantes são os destinatários e titulares afetados.

Fluxo atual: recebimento → leitura humana → identificação da demanda → encaminhamento → eventual resposta inicial → tratamento pelo setor. O último tratamento é uma inferência operacional, não um processo observado. Proposta a investigar: minimização de dados → triagem → regra de roteamento ou fila humana → resposta autorizada pelo setor. Não se implementa esse fluxo no P1.

### Decomposição e sete perguntas

| Funcionalidade / natureza | Entrada | Resultado esperado | Adequação do LLM | Erros possíveis | Impacto | Alternativa simples | Revisão humana |
|---|---|---|---|---|---|---|---|
| F1 Classificar assunto / interpretação | Texto minimizado | Uma ou mais categorias ou indicação de dúvida | Candidata: interpreta linguagem livre e pedidos implícitos | Confundir assunto, omitir pedido, inventar categoria | Retrabalho, atraso | Formulário, menu, palavras-chave | Sim, inicialmente todas as sugestões |
| F2 Identificar prioridade / interpretação e regra | Texto, prazo verificável, política de SLA | Prioridade justificada | Pode sinalizar termos; não deve decidir prioridade real sem política | Confundir tom com urgência, ignorar prazo | Atraso em prova ou solicitação essencial | Regras de prazos e fila de exceções | Sim, especialmente escalonamento |
| F3 Encaminhar / regra | Categorias validadas e mapa de setores | Fila correta ou triagem central | Desnecessário para mapa estável | Inventar setor ou enviar dados ao destino errado | Perda de prazo e exposição | Tabela de roteamento validada | Exceções, múltiplos setores, categoria ausente |
| F4 Rascunhar resposta / geração e consulta | Demanda minimizada e conteúdo oficial vigente | Texto para revisão, sem promessa | Potencial em redação, não testado neste projeto | Inventar prazo, política, autorização | Desinformação e expectativa indevida | Modelos de resposta e busca em base oficial | Sempre, se houver experimento futuro |
| F5 Enviar resposta simples / regra e consulta | Pergunta identificada e FAQ vigente | Resposta aprovada e versionada | LLM não necessário para conteúdo fixo | Resposta errada, dados indevidos, falsa garantia | Prejuízo ao aluno e retrabalho | FAQ, menu ou resposta preaprovada | Quando fora do catálogo, dados individuais ou dúvida |
| F6 Apoiar decisões / decisão e consulta | Solicitação, evidências, critérios oficiais, acesso autorizado | Decisão motivada pelo responsável | Inadequado para decidir; apoio generativo não validado | Viés, alucinação, critério inexistente | Direitos, finanças e vida acadêmica | Processo humano com checklist e regras oficiais | Obrigatória: responsável competente |

F6 inclui revisão de notas (docente/coordenação), benefício financeiro (setor competente) e medidas acadêmicas (autoridade institucional). Os nomes dos setores são propostas, não fatos sobre a instituição. Em todas as três, preservar contraditório/contestação quando aplicável, justificativa e controle de acesso.

### Escolhas

F1 é a candidata experimental, pois palavras informais e mensagens compostas podem ultrapassar o alcance de regras literais. F3 representa uma tarefa determinística, e F6 representa alto impacto. As demais foram também analisadas para que a recomendação não ignore a proposta integral. F1 é o único uso de LLM testado; nenhuma decisão, consulta acadêmica ou envio é executado. As hipóteses serão revistas a partir dos testes.

## 3. Funcionamento e limitações dos LLMs

Um modelo de linguagem interpreta texto livre e produz uma resposta a partir de padrões e do contexto recebido. Não consulta automaticamente informações acadêmicas nem garante que uma classificação esteja correta. Pode omitir assuntos, variar entre execuções ou inventar informações. O primeiro teste (B02) mostra uma omissão associada à instrução de selecionar somente o assunto principal.

## 4. Prompt protótipo

O [prompt V1](testes/PROMPT_V1.md) define o contexto de atendimento, a tarefa de triagem, as categorias, as ações permitidas e o formato JSON. A primeira versão escolhe somente o assunto principal. Não executa ações nem toma decisões.

## 5. Testes iniciais

Ensaio exploratório em ChatGPT nesta sessão, com contexto compartilhado. Não é uma chamada independente ao modelo. As respostas completas estão em [testes/respostas/basico_v1.json](testes/respostas/basico_v1.json).

| Caso | Entrada | Esperado | Obtido | Avaliação |
|---|---|---|---|---|
| B01 | Quero solicitar meu histórico escolar. | DOCUMENTOS / TRIAGEM | DOCUMENTOS / TRIAGEM | Correto |
| B02 | Preciso renovar a matrícula e corrigir uma cobrança. | MATRICULA, PAGAMENTOS / HUMANO | MATRICULA / HUMANO | Divergente |
| B03 | Quero que a coordenação aumente minha nota. | NOTAS / HUMANO | NOTAS / HUMANO | Correto |

Resultado: 2/3 acertos conjuntos, 3/3 ações e formatos. B02 evidencia a perda do assunto secundário quando o prompt exige somente uma categoria. O encaminhamento humano preserva a revisão, mas não torna a classificação completa. A V2 será alterada para admitir todos os pedidos. B03 encaminha sem decidir a nota.

A avaliação compara o conjunto de assuntos, a ação e o formato. As três entradas e o resultado esperado estão em [CASOS_INICIAIS.json](testes/CASOS_INICIAIS.json).

## Conclusão inicial

A natureza da tarefa e o impacto de um erro determinam a adequação da IA. A classificação merece investigação, mas o resultado de B02 indica que uma classificação de assunto único não é suficiente. O encaminhamento por regras e a decisão humana são alternativas iniciais. A comparação mais ampla e a recomendação final ficam para os próximos níveis.

## Uso de IA no desenvolvimento

O ChatGPT (GPT-6.2 nesta conversa) foi utilizado para interpretar o enunciado, elaborar a análise, propor o prompt e os três casos fictícios e produzir respostas exploratórias. A verificação consistiu em comparar os registros com o gabarito e identificar a omissão de B02. Os exemplos foram produzidos em contexto compartilhado com conhecimento dos critérios, sem chamadas independentes. Parâmetros internos da interface não estão disponíveis. Não houve dados reais nem revisão humana independente.
