# 🛡️ GuardAI

> Seu mentor inteligente em cibersegurança defensiva.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-5%20passed-brightgreen)
![Security](https://img.shields.io/badge/Security-Defensive-blue)
![Based on](https://img.shields.io/badge/Based%20on-DIO%20Agent-purple)

O **GuardAI** é um agente de inteligência artificial especializado em cibersegurança defensiva, desenvolvido a partir do [DIO Agent](https://github.com/digitalinnovationone/dio-agent).

Seu objetivo é auxiliar estudantes e desenvolvedores na identificação, compreensão e mitigação de vulnerabilidades, promovendo o desenvolvimento seguro de software e o aprendizado responsável.

---

## 🎯 Objetivos

- Identificar vulnerabilidades em código-fonte e explicar seus impactos.
- Propor correções e boas práticas de desenvolvimento seguro.
- Auxiliar na avaliação defensiva de infraestrutura.
- Contextualizar riscos com referências a frameworks de segurança, quando aplicáveis.
- Incentivar o raciocínio crítico e a autonomia do estudante.

---

## 🧠 Como funciona

O GuardAI utiliza instruções declarativas, uma persona especializada, uma base de conhecimento e skills executadas por um harness de IA.

```mermaid
flowchart TD
    A[Solicitação do usuário] --> B[Harness de IA]
    B --> C[AGENTS.md e persona]
    C --> D[Conhecimento e skills]
    D --> E[Análise defensiva]
    E --> F[Recomendações e mitigação]
    F --> G[Validação humana e testes]
```

- **Agente:** interpreta a solicitação e conduz a análise.
- **Harness:** ambiente responsável pela execução do agente.
- **Skill:** conjunto de instruções especializadas para determinada tarefa.

Consulte também o [Glossário](docs/glossary.md).

---

## 🚀 Como utilizar

### 1️⃣ Escolha um harness

O ambiente utilizado na validação deste projeto foi o **Google Antigravity**.

Outros harnesses são alternativas herdadas do projeto original, mas não foram validados nesta demonstração.

| Harness | Documentação oficial |
|---|---|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe e abra o GuardAI

Baixe este repositório da maneira que preferir:

- **Com Git:** utilize a URL de clonagem disponibilizada pelo GitHub.
- **Sem Git:** clique no botão verde **Code**, depois em **Download ZIP** e extraia a pasta.

Depois, abra no harness a pasta do projeto que contém o arquivo `AGENTS.md`.

### 3️⃣ Converse com o GuardAI

Solicite uma análise defensiva, fornecendo o código ou o contexto técnico necessário.

Utilize apenas sistemas próprios ou ambientes para os quais possui autorização.

---

## 🧩 Skills do agente

A especialização **Vulnerability Analysis** orienta a identificação de vulnerabilidades, a avaliação de impactos, a proposição de correções e a análise de riscos residuais.

O projeto também preserva as habilidades educacionais do DIO Agent:

| Skill | Finalidade |
|---|---|
| [Vulnerability Analysis](skills/vulnerability-analysis/SKILL.md) | Identificar vulnerabilidades, avaliar riscos e propor mitigações |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organizar o aprendizado |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Orientar a resolução de desafios |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explicar conceitos técnicos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Consultar informações e fontes |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avaliar projetos e portfólio |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orientar a jornada de aprendizado em IA |

A disponibilidade da pesquisa na web depende do harness utilizado.

Consulte o [guia de integração com You.com](docs/youcom-mcp.md).

---

## 📝 Modelos de prompt

### 🔍 Análise de vulnerabilidades

```text
Analise este código sob a perspectiva de segurança defensiva.

Identifique vulnerabilidades, explique os impactos e proponha correções.

Diferencie problemas confirmados de riscos que precisam de validação.
```

### 🛡️ Revisão de segurança

```text
Revise os controles de segurança deste código após as correções.

Identifique riscos residuais e sugira testes de regressão.
```

### 🖥️ Análise de infraestrutura

```text
Avalie defensivamente a arquitetura deste ambiente autorizado.

Identifique controles existentes, lacunas e prioridades de mitigação.
```

### 📚 Conhecimento em cibersegurança

```text
Explique as diferenças entre OWASP, CWE, CVE e MITRE ATT&CK,
com exemplos de aplicação em segurança defensiva.
```

---

## 🔬 Demonstrações práticas

O GuardAI foi submetido a diferentes cenários de demonstração, com o objetivo de validar sua identidade, conhecimento técnico e capacidade de análise defensiva.

As 20 evidências estão organizadas em cinco categorias no diretório [`docs/screenshots`](docs/screenshots/).

| Categoria | Evidências |
|---|---:|
| Identidade do agente | 2 |
| Segurança de aplicações (AppSec) | 11 |
| Análise de infraestrutura | 4 |
| Conhecimento em cibersegurança | 2 |
| Testes automatizados | 1 |
| **Total** | **20** |

### 1. Identidade do agente

Configuração e validação da identidade especializada do GuardAI.

![Validação da identidade](docs/screenshots/01-agent-identity/02-agent-identity-validation.png)

**Evidências:**

- [Configuração do agente](docs/screenshots/01-agent-identity/01-agent-configuration.png)
- [Validação da identidade](docs/screenshots/01-agent-identity/02-agent-identity-validation.png)

### 2. Segurança de aplicações (AppSec)

O cenário prático utiliza uma aplicação Python com autenticação e SQLite.

A versão corrigida emprega consultas parametrizadas, derivação de senha com PBKDF2-HMAC-SHA256, salt e comparação de hashes em tempo constante.

A demonstração abrange:

- Identificação de vulnerabilidades.
- Avaliação de impactos.
- Contextualização com frameworks de segurança.
- Revisão de código.
- Proposição de correções.
- Avaliação dos controles existentes.
- Análise de riscos residuais.

#### Identificação de vulnerabilidades

![Identificação de vulnerabilidades](docs/screenshots/02-appsec-analysis/01-vulnerability-identification.png)

#### Correção do código

![Correções de código](docs/screenshots/02-appsec-analysis/06-code-remediation-diff.png)

<details>
<summary>📂 Ver todas as evidências de AppSec</summary>

| Etapa | Evidência |
|---|---|
| 01 | [Identificação de vulnerabilidades](docs/screenshots/02-appsec-analysis/01-vulnerability-identification.png) |
| 02 | [Impacto e contextualização MITRE](docs/screenshots/02-appsec-analysis/02-vulnerability-impact-and-mitre.png) |
| 03 | [Proposta de código seguro](docs/screenshots/02-appsec-analysis/03-secure-code-proposal.png) |
| 04 | [Solicitação de revisão de código](docs/screenshots/02-appsec-analysis/04-code-review-request.png) |
| 05 | [Revisão da segurança de senhas](docs/screenshots/02-appsec-analysis/05-password-security-review.png) |
| 06 | [Diferenças entre versões do código](docs/screenshots/02-appsec-analysis/06-code-remediation-diff.png) |
| 07 | [Código corrigido](docs/screenshots/02-appsec-analysis/07-remediated-code.png) |
| 08 | [Escopo da análise estática](docs/screenshots/02-appsec-analysis/08-static-analysis-scope.png) |
| 09 | [Controles de segurança existentes](docs/screenshots/02-appsec-analysis/09-existing-security-controls.png) |
| 10 | [Análise de riscos residuais](docs/screenshots/02-appsec-analysis/10-residual-risk-analysis.png) |
| 11 | [Matriz de riscos residuais](docs/screenshots/02-appsec-analysis/11-residual-risk-matrix.png) |

</details>

### 3. Análise defensiva de infraestrutura

Demonstração da capacidade do GuardAI de avaliar o contexto de infraestrutura, identificar controles existentes, orientar verificações defensivas e priorizar recomendações de segurança.

![Priorização de segurança](docs/screenshots/03-infrastructure-analysis/04-security-assessment-prioritization.png)

<details>
<summary>📂 Ver todas as evidências de infraestrutura</summary>

| Etapa | Evidência |
|---|---|
| 01 | [Validação do contexto](docs/screenshots/03-infrastructure-analysis/01-infrastructure-context-validation.png) |
| 02 | [Análise do contexto](docs/screenshots/03-infrastructure-analysis/02-infrastructure-context-analysis.png) |
| 03 | [Verificações defensivas](docs/screenshots/03-infrastructure-analysis/03-defensive-security-checks.png) |
| 04 | [Priorização das recomendações](docs/screenshots/03-infrastructure-analysis/04-security-assessment-prioritization.png) |

</details>

### 4. Conhecimento em cibersegurança

Demonstração da capacidade educacional do agente em fundamentos e frameworks de segurança.

**Evidências:**

- [Validação do conhecimento](docs/screenshots/04-security-knowledge/01-security-knowledge-validation.png)
- [Fundamentos e frameworks](docs/screenshots/04-security-knowledge/02-security-fundamentals-and-frameworks.png)

### 5. Testes automatizados

A aplicação de demonstração foi validada por meio de testes automatizados utilizando Python 3.11.9 e pytest 8.4.2.

| Teste | Descrição | Resultado |
|---|---|---|
| `test_valid_login` | Autenticação com credenciais válidas | ✅ PASSED |
| `test_invalid_password` | Rejeição de senha incorreta | ✅ PASSED |
| `test_nonexistent_user` | Rejeição de usuário inexistente | ✅ PASSED |
| `test_sql_injection` | Validação contra SQL Injection no cenário testado | ✅ PASSED |
| `test_password_hash` | Verificação de hash de senha | ✅ PASSED |

**Resultado: 5 testes aprovados em 0,67 segundo.**

![Resultado dos testes](docs/screenshots/05-automated-tests/01-pytest-results.png)

#### Executando os testes

Na raiz do projeto, preferencialmente em um ambiente virtual Python, instale as dependências de desenvolvimento:

```bash
python -m pip install -r requirements-dev.txt
```

Execute os testes:

```bash
python -m pytest -v
```

Resultado da execução registrada:

```text
========================= test session starts =========================

tests/test_app.py::test_valid_login PASSED
tests/test_app.py::test_invalid_password PASSED
tests/test_app.py::test_nonexistent_user PASSED
tests/test_app.py::test_sql_injection PASSED
tests/test_app.py::test_password_hash PASSED

========================= 5 passed in 0.67s ==========================
```

Os testes validam os cenários implementados na aplicação de exemplo. Não representam uma certificação de segurança nem uma avaliação automatizada completa do agente de IA.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Google Antigravity | Harness de execução do agente |
| Python 3.11 | Aplicação de demonstração |
| SQLite | Banco de dados da aplicação |
| Pytest | Testes automatizados |
| PBKDF2-HMAC-SHA256 | Derivação de hash de senhas |
| Markdown | Configuração e documentação |
| Mermaid | Diagramas de funcionamento |
| Git e GitHub | Versionamento e publicação |

---

## 🗂️ Estrutura do repositório

```text
guardai-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── .gitignore
├── requirements-dev.txt
├── agent/
│   ├── app.py
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── vulnerability-analysis/
│   │   ├── README.md
│   │   └── SKILL.md
│   └── web-search/
├── tests/
│   ├── __init__.py
│   └── test_app.py
└── docs/
    ├── glossary.md
    ├── youcom-mcp.md
    └── screenshots/
        ├── 01-agent-identity/
        ├── 02-appsec-analysis/
        ├── 03-infrastructure-analysis/
        ├── 04-security-knowledge/
        └── 05-automated-tests/
```

| Diretório ou arquivo | Responsabilidade |
|---|---|
| `AGENTS.md` | Definição e instruções principais do agente |
| `CLAUDE.md` | Compatibilidade com Claude Code |
| `agent/` | Persona e base de conhecimento |
| `skills/` | Habilidades especializadas do agente |
| `tests/` | Testes automatizados da aplicação |
| `docs/` | Documentação complementar |
| `docs/screenshots/` | Evidências das demonstrações práticas |
| `requirements-dev.txt` | Dependências de desenvolvimento |

---

## 🔐 Ética, segurança e limitações

O GuardAI foi concebido para fins educacionais e defensivos.

Seus princípios incluem:

- Uso responsável da inteligência artificial.
- Respeito à privacidade e à proteção de dados.
- Análise exclusiva de ambientes próprios ou autorizados.
- Priorização de medidas defensivas.
- Validação humana das recomendações.
- Desenvolvimento seguro de software.

Não compartilhe credenciais, tokens ou dados sensíveis com o agente.

As análises produzidas por inteligência artificial podem conter erros, omissões e falsos positivos.

Uma revisão estática não comprova a segurança de um sistema em produção. Recomendações devem ser verificadas e complementadas por testes adequados.

A aplicação de autenticação é uma demonstração educacional, não uma solução pronta para produção.

---

## 🛣️ Roadmap

### Funcionalidades implementadas

- [x] Identidade especializada em cibersegurança defensiva.
- [x] Configuração declarativa do agente.
- [x] Base de conhecimento especializada.
- [x] Skill de análise de vulnerabilidades.
- [x] Demonstração de análise de segurança de aplicações.
- [x] Demonstração de análise de infraestrutura.
- [x] Análise de riscos residuais.
- [x] Validação de conhecimento em segurança.
- [x] Testes automatizados da aplicação.
- [x] Documentação das evidências práticas.

### Evoluções futuras

- [ ] Ampliar os cenários de testes automatizados.
- [ ] Integrar ferramentas de análise estática (SAST).
- [ ] Integrar ferramentas de verificação de dependências (SCA).
- [ ] Padronizar relatórios de vulnerabilidades e riscos residuais.
- [ ] Validar o comportamento do agente em diferentes harnesses.
- [ ] Expandir a base de conhecimento defensivo.
- [ ] Implementar avaliações automatizadas do comportamento do agente.

---

## 🤝 Contribuições

Sugestões de melhorias, novas skills, correções de documentação e testes são bem-vindas.

Consulte o [guia de criação de skills](skills/README.md) do projeto original.

---

## 💙 Créditos

O GuardAI é um projeto derivado do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), desenvolvido pela Digital Innovation One (DIO).

A estrutura original de agentes, skills e documentação serviu como base para a especialização em cibersegurança defensiva apresentada neste projeto.

O GuardAI representa uma aplicação prática dos conhecimentos de inteligência artificial, segurança da informação e desenvolvimento seguro de software.

---

<div align="center">

### 🛡️ GuardAI

**Aprender, proteger e evoluir.**

Desenvolvido com foco em inteligência artificial e cibersegurança defensiva.

</div>