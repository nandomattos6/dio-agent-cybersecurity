# 🛡️ DIO Agent — Especialização em Cibersegurança & AppSec

> Mentor de tecnologia com Inteligência Artificial especializado em **Cibersegurança e Segurança de Aplicações (AppSec)**, construído sobre a arquitetura aberta do [DIO Agent](https://dio.me).

Este repositório documenta a especialização do **DIO Agent** para atuar como um mentor analítico, investigativo e educativo em segurança da informação. Em vez de entregar respostas prontas ou correções genéricas sem contexto, o agente investiga o ambiente, classifica riscos com base na **Tríade CIA** e gera planos de mitigação priorizados.

---

## 1. Visão Geral

O **DIO Agent** original acompanha estudantes da [DIO](https://dio.me) em trilhas de programação, IA e desenvolvimento. Nesta especialização, o agente foi estendido para o domínio de **Cibersegurança / AppSec**, mantendo seu princípio central de ensino:

- **Investigação antes da solução:** coleta contexto sobre ambiente, exposição, dados envolvidos e controles atuais antes de sugerir comandos ou correções.
- **Avaliação estruturada de risco:** classifica explicitamente **Impacto**, **Probabilidade** e **Severidade** (Baixa, Média, Alta ou Crítica) junto aos pilares da **Tríade CIA**.
- **Mapeamento de ameaças:** conecta falhas de código e infraestrutura a referências padrão de mercado (**OWASP Top 10**, **MITRE ATT&CK** e **CWE**).
- **Mitigação guiada:** orienta a correção passo a passo, com foco em aprendizado e autonomia.

---

## 2. Arquitetura da Especialização

A tabela abaixo detalha o papel de cada arquivo criado ou alterado nesta especialização:

| Arquivo | Status | Papel na arquitetura |
|---------|--------|----------------------|
| [`AGENTS.md`](AGENTS.md) | Alterado | Ponto de entrada lido pelo harness. Referencia a base de conhecimento de segurança e registra a skill `vulnerability-analysis`. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Define a postura de mentor de cibersegurança: tom analítico, investigativo e educativo, exigindo análise de contexto e risco antes de propor correções. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento técnico cobrindo Vulnerabilidade vs. Ameaça vs. Risco, Tríade CIA, matriz de classificação de risco, princípios de defesa, OWASP Top 10 e MITRE ATT&CK. |
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Skill com o fluxo obrigatório de análise de vulnerabilidades e o **Formato de Saída Padronizado (Relatório de Avaliação de Risco)**. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação voltada para humanos explicando o propósito da skill, gatilhos de uso, exemplos de prompts e estrutura do relatório. |
| [`app.py`](app.py) | Criado | Laboratório prático em Python + SQLite utilizado para demonstrar uma falha de SQL Injection (CWE-89) e validar sua mitigação com consultas parametrizadas. A técnica MITRE ATT&CK T1190 é aplicável quando a exploração envolve uma aplicação exposta publicamente para obtenção de acesso inicial. |
---

## 3. Melhoria Implementada: Diagnóstico Padronizado Baseado em Risco e Tríade CIA

Para garantir consistência e qualidade técnica nas análises, a skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md) implementa um **Formato de Saída Padronizado (Relatório de Avaliação de Risco)**.

Sempre que o estudante fornece o contexto investigado, o agente estrutura o diagnóstico em quatro blocos fixos:

1. **Resumo do Cenário:** consolida ambiente, exposição, ativos/dados envolvidos e controles atuais.
2. **Matriz de Risco:** identifica os pilares afetados da **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade) e classifica **Impacto**, **Probabilidade** e **Severidade** resultante.
3. **Mapeamento de Ameaça:** relaciona a falha às categorias do **OWASP Top 10**, táticas/técnicas do **MITRE ATT&CK** e **CWE** correspondente.
4. **Plano de Mitigação Priorizado:** organiza as ações em **Curto Prazo** (contenção imediata), **Médio Prazo** (endurecimento de controles) e **Longo Prazo** (monitoramento e arquitetura).

---

## 4. Como Executar e Testar

### Executando o agente em um harness compatível

O projeto segue o padrão aberto `AGENTS.md` e pode ser executado no **Google Antigravity** (recomendado) ou em outros harnesses compatíveis (Claude Code, Codex, OpenCode, Hermes):

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/nandomattos6/dio-agent-cybersecurity.git
   cd dio-agent-cybersecurity
   ```
2. Abra a pasta raiz do projeto (onde está o arquivo [`AGENTS.md`](AGENTS.md)) no seu harness.
3. O agente seguirá as instruções do AGENTS.md, consultando a persona, a base de conhecimento e as skills conforme a necessidade.

### Testando o laboratório local (`app.py`)

Para executar a demonstração de login em Python + SQLite com consulta parametrizada:

```bash
python app.py
```

Saída esperada após a mitigação:

```text
Login normal (válido): True
Login normal (inválido): False
Exploração (SQLi): False
```
> **Aviso de segurança:** O arquivo `app.py` possui finalidade
> exclusivamente educacional, utiliza dados fictícios e um banco
> SQLite em memória. Não representa um sistema de autenticação
> preparado para produção. Em ambientes reais, devem ser adotados
> mecanismos seguros de armazenamento de senhas e controles
> adicionais de autenticação.

### Exemplos de prompts para testar a skill

- *"Analise a função de login do arquivo `app.py` e me diga se há alguma vulnerabilidade."*
- *"Tenho uma API em produção na nuvem sem autenticação em um endpoint de relatórios. Qual é a severidade disso?"*
- *"Encontrei um formulário que aceita tags HTML e executa scripts no navegador. Como classifico isso no OWASP Top 10 e no MITRE ATT&CK?"*

---

## 5. Evidências (Antes vs. Depois)

Abaixo estão os registros da evolução do projeto, desde o laboratório vulnerável inicial até a atuação completa do agente com a skill `vulnerability-analysis`:

### Etapa 1 — Antes: Código Vulnerável & Exploração (`01`)
Demonstração da função `login` em `app.py` utilizando concatenação direta de string (*f-string*). O payload `"admin' -- "` fecha a string SQL e comenta a verificação de senha, retornando `Exploração (SQLi): True`.

![Baseline vulnerável com SQL Injection retornando True](docs/images/01-baseline-vulneravel.png)

### Etapa 2 — Depois: Código Mitigado & Validação (`02`)
Após a reescrita com consulta parametrizada (`cursor.execute(query, (usuario, senha))`), o driver do SQLite trata a entrada apenas como dado literal. A tentativa de exploração passa a retornar `Exploração (SQLi): False`.

![Baseline corrigido com consulta parametrizada retornando False para SQLi](docs/images/02-baseline-corrigido.png)

### Etapa 3 — Agente Investigativo: Perguntas de Contexto (`03`)
Com a skill `vulnerability-analysis` e a postura de mentor de cibersegurança ativas, o agente não entrega correções prematuras: ele faz primeiro perguntas objetivas sobre ambiente, exposição, dados envolvidos e controles atuais.

![Agente fazendo perguntas investigativas de contexto antes de propor correções](docs/images/03-agente-perguntas-contexto.png)

### Etapa 4 — Diagnóstico Padronizado: Risco, Tríade CIA e MITRE ATT&CK (`04`)
Com o contexto respondido, o agente gera a análise estruturada avaliando os pilares da **Tríade CIA**, classificando **Impacto**, **Probabilidade** e **Severidade**, além de mapear a falha no **OWASP Top 10**, **MITRE ATT&CK** e **CWE**.

![Diagnóstico de risco com Tríade CIA, OWASP Top 10 e MITRE ATT&CK](docs/images/04-diagnostico-risco-cia-mitre.png)

### Etapa 5 — Plano de Mitigação Priorizado como Mentor (`05`)
Encerrando o fluxo padronizado, o agente entrega o **Plano de Mitigação Priorizado** (Curto, Médio e Longo Prazo) explicando o porquê de cada controle e orientando o estudante passo a passo.

![Plano de mitigação priorizado em curto, médio e longo prazo](docs/images/05-plano-mitigacao-mentor.png)
