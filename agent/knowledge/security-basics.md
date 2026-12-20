# Fundamentos de Cibersegurança

Base de conhecimento para fundamentar análises de segurança, classificação de falhas e recomendações de defesa.

---

## 1. Vulnerabilidade, Ameaça e Risco

Esses três conceitos aparecem juntos o tempo todo em cibersegurança, mas significam coisas diferentes:

- **Vulnerabilidade:** é uma fraqueza ou falha em um sistema, código, configuração ou processo que pode ser explorada.
  - *Exemplo:* uma consulta SQL montada por concatenação de texto (SQL Injection) ou um servidor sem atualização de segurança.
- **Ameaça:** é qualquer agente, ação ou evento com potencial de explorar uma vulnerabilidade e causar dano (pode ser um atacante humano, um *malware* ou até um erro acidental).
  - *Exemplo:* um invasor automatizado buscando formulários de login vulneráveis na internet.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio ou às pessoas.
  - *Resumo prático:* $\text{Risco} = \text{Probabilidade} \times \text{Impacto}$.
  - *Exemplo:* se o banco exposto contém senhas e dados de clientes em uma API pública, a probabilidade de ataque é alta e o impacto é grave — logo, o risco é crítico. Se a falha está em um ambiente de testes isolado e sem dados reais, a vulnerabilidade existe, mas o risco é baixo.

---

## 2. Tríade CIA (CID)

A Tríade CIA representa os três pilares fundamentais da segurança da informação:

| Pilar | O que garante | Exemplos de impacto quando violado |
|-------|---------------|------------------------------------|
| **Confidencialidade** (*Confidentiality*) | Apenas pessoas ou sistemas autorizados acessam a informação. | Vazamento de dados pessoais (LGPD), exposição de senhas, chaves de API publicadas no GitHub. |
| **Integridade** (*Integrity*) | Os dados e sistemas são confiáveis e não foram alterados sem autorização. | Alteração de saldo bancário via manipulação de requisição, adulteração de registros de log, injeção de código malicioso. |
| **Disponibilidade** (*Availability*) | Os sistemas e dados estão acessíveis quando os usuários legítimos precisam deles. | Ataque de negação de serviço (DDoS) tirando um site do ar, *ransomware* criptografando servidores de produção. |

---

## 3. Critérios de Classificação: Impacto, Probabilidade e Severidade

Para priorizar o que corrigir primeiro, avaliamos o **Impacto** (o tamanho do dano) e a **Probabilidade** (o quão fácil ou provável é a exploração).

### Impacto
- **Baixo:** efeito limitado, sem exposição de dados sensíveis e sem interrupção relevante do serviço.
- **Médio:** afeta parte dos usuários ou funcionalidades, com exposição limitada de informações não críticas.
- **Alto:** comprometimento significativo de dados, contas de usuários ou indisponibilidade de serviços importantes.
- **Crítico:** comprometimento total do sistema, acesso administrativo, vazamento em massa de dados sensíveis ou parada completa da operação.

### Probabilidade
- **Baixa:** exige condições muito específicas, acesso físico/interno restrito ou cadeia complexa de exploração.
- **Média:** exige autenticação prévia, interação do usuário (como clicar em um link) ou conhecimento específico do ambiente.
- **Alta:** explorável remotamente, com ferramentas públicas ou sem necessidade de autenticação.

### Matriz de Severidade (Risco Resultante)

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Alta** | Média | Alta | Crítica | Crítica |
| **Média** | Baixa | Média | Alta | Crítica |
| **Baixa** | Baixa | Baixa | Média | Alta |

### Guia de ação por severidade
- **Crítica:** correção imediata (emergencial), bloqueio temporário do vetor se necessário.
- **Alta:** prioridade máxima no ciclo atual de desenvolvimento.
- **Média:** planejar correção no curto prazo dentro do *backlog*.
- **Baixa:** tratar como melhoria contínua ou aceitar o risco de forma documentada.

---

## 4. Princípios Essenciais de Defesa

1. **Menor Privilégio (*Least Privilege*):** cada usuário, serviço ou conta de banco de dados deve ter apenas as permissões mínimas necessárias para cumprir sua função. Se uma aplicação web só lê e grava em uma tabela, ela não precisa de permissão de administrador do banco.
2. **Defesa em Profundidade (*Defense in Depth*):** não depender de uma única barreira de segurança. Se uma camada falhar, outra contém ou detecta o ataque (ex.: validação no código + consultas parametrizadas + WAF + monitoramento de logs + menor privilégio no banco).
3. **Validação e Sanitização de Entradas:** nunca confiar em dados vindos do usuário, de APIs externas ou de parâmetros de URL. Validar tipo, formato, tamanho e separar dados de comandos (como usar *prepared statements* em SQL).
4. **Gestão de Patches e Dependências:** manter sistema operacional, bibliotecas e *frameworks* atualizados. Muitas invasões acontecem explorando falhas conhecidas que já possuem correção publicada.

---

## 5. Referência Rápida: OWASP Top 10 e MITRE ATT&CK

### Principais categorias do OWASP Top 10 (Aplicações Web)
O **OWASP Top 10** lista os riscos mais críticos em aplicações web. Os principais para ter no radar durante revisões de código:

- **Broken Access Control (Quebra de Controle de Acesso):** usuário comum acessando rotas administrativas ou dados de outro usuário (ex.: IDOR).
- **Cryptographic Failures (Falhas Criptográficas):** senhas em texto puro, algoritmos fracos ou dados sensíveis trafegando sem HTTPS/TLS.
- **Injection (Injeção):** entrada do usuário interpretada como comando — inclui **SQL Injection**, Command Injection e XSS.
- **Insecure Design (Design Inseguro):** falhas de arquitetura ou regras de negócio sem proteção desde a concepção.
- **Security Misconfiguration (Configuração Incorreta):** credenciais padrão, mensagens de erro detalhadas em produção, permissões abertas na nuvem.
- **Vulnerable and Outdated Components (Componentes Vulneráveis e Desatualizados):** uso de bibliotecas com CVEs conhecidas.
- **Identification and Authentication Failures (Falhas de Identificação e Autenticação):** ausência de proteção contra força bruta, sessões mal gerenciadas ou falta de MFA.
- **Security Logging and Monitoring Failures (Falhas de Registro e Monitoramento):** falta de logs de segurança para detectar e investigar incidentes.

### Como mapear técnicas no MITRE ATT&CK
O **MITRE ATT&CK** organiza o comportamento real de adversários em **Táticas** (o *objetivo* do atacante, como Acesso Inicial ou Persistência) e **Técnicas** (o *como* ele faz isso).

Passo a passo para mapear uma falha encontrada:
1. **Identifique o ponto de entrada ou comportamento:** ex.: SQL Injection em um formulário de login público.
2. **Determine a Tática principal:** o que o atacante ganha com isso? Nesse caso, **Initial Access** (Acesso Inicial).
3. **Encontre a Técnica correspondente:** para exploração de aplicação exposta na rede, usa-se **T1190 – Exploit Public-Facing Application**.
4. **Mapeie os desdobramentos (pós-exploração):** se após entrar o atacante extrair senhas do banco, adicione a tática **Credential Access**; se vazar dados de clientes, **Collection** e **Exfiltration**.
5. **Conecte com a fraqueza de código (CWE):** complemente o relatório citando a CWE específica (ex.: **CWE-89** para SQL Injection) para orientar quem vai corrigir o código.
