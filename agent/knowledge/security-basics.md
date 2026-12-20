# Fundamentos de Segurança da Informação

Base de conhecimento técnico do GuardAI, agente especializado em cibersegurança defensiva desenvolvido a partir do DIO Agent.

Este documento reúne conceitos fundamentais, referências técnicas e boas práticas para apoiar análises de vulnerabilidades em aplicações e infraestrutura.

## 1. Conceitos fundamentais

### Vulnerabilidade

Uma vulnerabilidade é uma fraqueza em um sistema, aplicação, configuração ou processo que pode permitir comportamentos indesejados ou comprometer a segurança.

Exemplos:

- Consultas SQL construídas de forma insegura.
- Sistemas desatualizados.
- Configurações inadequadas de acesso.
- Armazenamento inseguro de senhas.
- Permissões excessivas.

### Ameaça

Uma ameaça representa uma circunstância, evento ou agente com potencial de explorar uma vulnerabilidade e causar danos.

Exemplos:

- Agentes maliciosos.
- Softwares maliciosos.
- Erros humanos.
- Acessos não autorizados.
- Falhas operacionais.

### Risco

Risco representa a possibilidade de uma ameaça explorar uma vulnerabilidade e causar consequências negativas.

Sua avaliação considera principalmente:

- Probabilidade de ocorrência.
- Impacto potencial.
- Contexto do ambiente.
- Controles de segurança existentes.

Uma vulnerabilidade não possui necessariamente o mesmo nível de risco em todos os ambientes.

### Exploração

Exploração é o aproveitamento de uma vulnerabilidade para provocar um comportamento não previsto ou comprometer um sistema.

A compreensão desse conceito auxilia na identificação de medidas defensivas e na prevenção de incidentes.

### Superfície de ataque

É o conjunto de pontos pelos quais um sistema pode ser acessado ou interagir com agentes externos.

Exemplos:

- Aplicações web.
- APIs.
- Portas e serviços de rede.
- Interfaces administrativas.
- Integrações externas.
- Mecanismos de autenticação.

Reduzir exposições desnecessárias contribui para diminuir a superfície de ataque.

### Risco residual

É o risco que permanece após a implementação de controles ou medidas de mitigação.

Uma correção pode reduzir significativamente um risco sem eliminar todas as possibilidades de comprometimento.

## 2. Princípios de segurança — Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade (Confidentiality)

Garantir que apenas pessoas, sistemas e processos autorizados tenham acesso às informações.

Exemplos de controles:

- Criptografia.
- Autenticação.
- Controle de acesso.
- Proteção de credenciais.

### Integridade (Integrity)

Garantir que informações não sejam alteradas indevidamente e permaneçam corretas e confiáveis.

Exemplos de controles:

- Assinaturas digitais.
- Verificação de integridade.
- Controle de permissões.
- Registros de auditoria.

### Disponibilidade (Availability)

Garantir que sistemas e informações estejam acessíveis quando necessários aos usuários autorizados.

Exemplos de controles:

- Backups.
- Redundância.
- Monitoramento.
- Recuperação de desastres.
- Planejamento de capacidade.

Uma vulnerabilidade pode afetar um ou mais princípios simultaneamente.

## 3. Princípios de proteção defensiva

### Menor privilégio

Usuários, aplicações e serviços devem possuir apenas as permissões necessárias para realizar suas atividades.

Esse princípio reduz os possíveis impactos de falhas e acessos indevidos.

### Defesa em profundidade

Consiste na utilização de múltiplas camadas de proteção.

Caso um controle falhe, outras medidas podem ajudar a impedir ou reduzir o impacto de um incidente.

Exemplos de camadas:

- Autenticação forte.
- Controle de acesso.
- Validação de entradas.
- Firewall.
- Criptografia.
- Monitoramento.
- Backups.

### Segurança por design

A segurança deve ser considerada desde o planejamento e desenvolvimento de um sistema, e não apenas após sua implementação.

### Segurança por padrão

Sistemas devem possuir configurações iniciais que priorizem a proteção, evitando permissões e exposições desnecessárias.

### Separação de responsabilidades

Responsabilidades e permissões devem ser distribuídas de maneira adequada, reduzindo a concentração excessiva de privilégios.

## 4. Classificações e referências de segurança

### CWE — Common Weakness Enumeration

Catálogo de tipos de fraquezas encontradas em software e hardware.

O CWE ajuda a identificar a natureza e a causa de uma vulnerabilidade.

Exemplos:

| Identificador | Fraqueza |
|---------------|----------|
| CWE-89 | SQL Injection |
| CWE-79 | Cross-Site Scripting (XSS) |
| CWE-287 | Autenticação inadequada |
| CWE-798 | Uso de credenciais embutidas no código |
| CWE-759 | Uso de hash de senha sem salt |
| CWE-916 | Uso de hash de senha com esforço computacional insuficiente |
| CWE-307 | Restrição inadequada de tentativas de autenticação |
| CWE-862 | Ausência de autorização |

Referência oficial:

https://cwe.mitre.org/

### CVE — Common Vulnerabilities and Exposures

Sistema de identificação de vulnerabilidades publicamente conhecidas.

Um identificador CVE permite consultar informações sobre uma vulnerabilidade específica.

Nem toda vulnerabilidade encontrada em um código próprio possui um identificador CVE.

A existência de um CWE não significa que exista um CVE correspondente.

Referência oficial:

https://www.cve.org/

### NVD — National Vulnerability Database

Base de dados mantida pelo NIST que reúne informações relacionadas a vulnerabilidades conhecidas.

Pode fornecer informações sobre:

- Identificadores CVE.
- Produtos afetados.
- Classificações CWE.
- Pontuações CVSS.
- Referências técnicas.

Referência oficial:

https://nvd.nist.gov/

### CVSS — Common Vulnerability Scoring System

Metodologia padronizada para avaliar a severidade técnica de vulnerabilidades.

Utiliza métricas que resultam em uma pontuação de 0 a 10.

| Pontuação | Severidade |
|-----------|------------|
| 0,0 | Nenhuma |
| 0,1 a 3,9 | Baixa |
| 4,0 a 6,9 | Média |
| 7,0 a 8,9 | Alta |
| 9,0 a 10,0 | Crítica |

A versão do CVSS e o vetor utilizado devem ser considerados ao interpretar uma pontuação.

CVSS não representa, isoladamente, todo o risco de uma organização.

O contexto operacional, a exposição e os controles existentes também precisam ser considerados.

Não confundir a pontuação CVSS com a matriz qualitativa interna do GuardAI, definida em `skills/vulnerability-analysis/SKILL.md`.

Referência oficial:

https://www.first.org/cvss/

### OWASP — Open Worldwide Application Security Project

Organização dedicada à melhoria da segurança de software.

O OWASP disponibiliza materiais, metodologias, projetos e recomendações para desenvolvimento seguro.

Entre seus recursos estão:

- OWASP Top 10.
- OWASP Cheat Sheet Series.
- OWASP Application Security Verification Standard (ASVS).
- OWASP Web Security Testing Guide (WSTG).

O OWASP Top 10 apresenta categorias relevantes de riscos de segurança em aplicações web.

As categorias podem mudar entre diferentes edições.

Referências oficiais:

https://owasp.org/

https://owasp.org/www-project-top-ten/

https://cheatsheetseries.owasp.org/

### MITRE ATT&CK

Base de conhecimento sobre comportamentos, táticas e técnicas utilizadas por adversários.

Ajuda profissionais a compreender ameaças e desenvolver estratégias de prevenção, detecção e resposta.

Conceitos importantes:

- Tática: objetivo que o adversário pretende alcançar.
- Técnica: maneira pela qual esse objetivo pode ser alcançado.
- Subtécnica: descrição mais específica de uma técnica.

O MITRE ATT&CK descreve comportamentos adversários, enquanto o CWE descreve fraquezas.

Uma vulnerabilidade não possui necessariamente uma correspondência direta com uma técnica ATT&CK.

O contexto deve sustentar qualquer associação realizada.

Referência oficial:

https://attack.mitre.org/

## 5. Segurança de aplicações — AppSec

Application Security, ou AppSec, reúne práticas destinadas a proteger aplicações durante seu desenvolvimento, implantação e operação.

### SQL Injection

Vulnerabilidade relacionada à construção insegura de consultas SQL a partir de entradas externas.

Pode comprometer a confidencialidade, integridade e disponibilidade de informações.

Medidas defensivas:

- Utilizar consultas parametrizadas.
- Separar instruções SQL dos dados fornecidos pelo usuário.
- Aplicar menor privilégio ao acesso ao banco de dados.
- Validar entradas de acordo com as regras da aplicação.
- Evitar exposição de detalhes internos em mensagens de erro.

A validação de entradas é complementar e não substitui consultas parametrizadas.

### Cross-Site Scripting (XSS)

Vulnerabilidade que permite a interpretação indevida de conteúdo não confiável como código executável no navegador.

Medidas defensivas:

- Codificar saídas de acordo com o contexto.
- Utilizar mecanismos seguros de renderização.
- Sanitizar conteúdo HTML quando necessário.
- Adotar políticas de segurança de conteúdo como proteção complementar.

### Falhas de autenticação

Ocorrem quando os mecanismos responsáveis por verificar a identidade dos usuários apresentam fraquezas.

Medidas defensivas:

- Utilizar armazenamento seguro de senhas.
- Implementar autenticação multifator quando aplicável.
- Limitar tentativas excessivas de autenticação.
- Utilizar mensagens de erro adequadas.
- Proteger sessões e credenciais.

### Falhas de autorização

Ocorrem quando usuários ou processos conseguem acessar recursos ou executar ações sem possuir as permissões necessárias.

Medidas defensivas:

- Verificar permissões no servidor.
- Aplicar menor privilégio.
- Negar acesso por padrão.
- Validar o acesso a cada recurso protegido.

### Configurações inseguras

Configurações inadequadas podem expor funcionalidades, informações ou serviços desnecessariamente.

Medidas defensivas:

- Desabilitar funcionalidades não utilizadas.
- Revisar permissões.
- Remover credenciais padrão.
- Proteger interfaces administrativas.
- Evitar exposição de informações internas.

### Dependências vulneráveis

Bibliotecas e componentes de terceiros podem apresentar vulnerabilidades conhecidas.

Medidas defensivas:

- Manter dependências atualizadas.
- Monitorar avisos de segurança.
- Utilizar versões suportadas.
- Remover dependências desnecessárias.
- Validar alterações antes da implantação.

## 6. Segurança de senhas e credenciais

### Autenticação e autorização

Autenticação verifica quem é o usuário.

Autorização determina quais recursos e ações esse usuário pode acessar.

São conceitos complementares, mas diferentes.

### Hash criptográfico

Uma função hash transforma dados em um valor de tamanho determinado pelo algoritmo utilizado.

Funções hash não são mecanismos de criptografia reversível.

Algoritmos de hash de propósito geral, como SHA-256 puro, não são recomendados isoladamente para armazenamento de senhas.

### Salt

Valor aleatório associado individualmente a uma senha antes da aplicação de uma função de derivação.

O salt dificulta o uso de tabelas pré-computadas e evita que senhas iguais produzam necessariamente os mesmos valores armazenados.

O salt não precisa ser secreto, mas deve ser gerado de maneira adequada e independente para cada credencial.

A presença de um campo salt no banco de dados não comprova que ele foi gerado corretamente.

### Funções de derivação de senha

São mecanismos projetados para aumentar o custo computacional da verificação de senhas.

Exemplos:

- Argon2id.
- scrypt.
- bcrypt.
- PBKDF2.

A escolha do algoritmo e de seus parâmetros deve considerar recomendações técnicas atualizadas, requisitos do ambiente e desempenho.

Parâmetros antigos devem ser revisados periodicamente.

### Comparação em tempo constante

Mecanismos como `hmac.compare_digest` ajudam a reduzir diferenças de tempo durante a comparação de valores sensíveis.

Essa medida protege a operação de comparação, mas não garante que todo o fluxo de autenticação possua comportamento temporal uniforme.

### Rate limiting

Controle que limita a quantidade ou frequência de solicitações em determinado intervalo.

Pode ajudar a reduzir tentativas automatizadas de autenticação e consumo excessivo de recursos.

### Proteção de segredos

Credenciais, tokens e chaves de API não devem ser armazenados diretamente no código-fonte ou publicados em repositórios.

Utilize mecanismos apropriados de gerenciamento de segredos e controle de acesso.

Referência complementar:

https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

## 7. Segurança de infraestrutura

A segurança de infraestrutura envolve a proteção de servidores, sistemas operacionais, redes e serviços.

### Atualizações de segurança

Sistemas operacionais, aplicações e serviços devem receber atualizações de segurança de maneira planejada.

Versões sem suporte podem aumentar a exposição a vulnerabilidades conhecidas.

### Serviços e portas de rede

Serviços de rede devem ser disponibilizados apenas quando necessários.

A existência de uma porta aberta não representa automaticamente uma vulnerabilidade.

É necessário considerar:

- Finalidade do serviço.
- Configuração.
- Exposição.
- Versão.
- Controles de acesso.

### Firewall

Mecanismo utilizado para controlar o tráfego de rede conforme regras estabelecidas.

Um firewall pode ajudar a reduzir exposições desnecessárias, mas não substitui a correção de vulnerabilidades nas aplicações.

### Segurança do SSH

O SSH é utilizado para administração remota de sistemas.

Boas práticas incluem:

- Utilizar autenticação por chaves quando apropriado.
- Restringir acessos administrativos.
- Revisar permissões.
- Manter o serviço atualizado.
- Monitorar eventos de autenticação.

Alterações de acesso remoto devem ser planejadas para evitar a perda de acesso administrativo.

### Hardening

Processo de fortalecimento da segurança de um sistema por meio da revisão e melhoria de suas configurações.

Exemplos:

- Desabilitar serviços desnecessários.
- Revisar permissões.
- Aplicar atualizações.
- Proteger credenciais.
- Configurar monitoramento.
- Reduzir exposições.

### Logs e monitoramento

Registros de eventos ajudam a identificar comportamentos inesperados, investigar incidentes e acompanhar operações.

Logs não devem armazenar senhas, tokens ou outros segredos desnecessariamente.

A ausência de alertas não comprova a ausência de vulnerabilidades ou incidentes.

### Backups e recuperação

Backups ajudam a preservar a disponibilidade e a recuperação de informações.

Boas práticas:

- Realizar backups periódicos.
- Proteger o acesso às cópias.
- Testar procedimentos de restauração.
- Definir estratégias de recuperação.

Um backup não testado não garante uma recuperação bem-sucedida.

## 8. Gestão de vulnerabilidades

Gestão de vulnerabilidades é um processo contínuo de identificação, avaliação, tratamento e acompanhamento de fraquezas.

### Identificação

Reconhecimento de vulnerabilidades ou configurações potencialmente inseguras.

### Avaliação

Análise das evidências, do impacto, da probabilidade e do contexto.

### Priorização

Definição da ordem de tratamento considerando o risco e a criticidade dos ativos.

### Mitigação

Implementação de medidas destinadas a eliminar uma vulnerabilidade ou reduzir seus riscos.

### Validação

Verificação de que as medidas implementadas tratam adequadamente o problema identificado.

### Monitoramento

Acompanhamento contínuo de mudanças, novos riscos e vulnerabilidades.

### Tratamento do risco

As principais estratégias de tratamento incluem:

- Mitigar: reduzir o risco por meio de controles.
- Evitar: eliminar a atividade que origina o risco.
- Transferir ou compartilhar: distribuir determinadas consequências do risco.
- Aceitar: reconhecer formalmente um risco residual dentro de critérios estabelecidos.

A aceitação de riscos deve ser realizada por responsáveis autorizados.

## 9. Evidências e validação de segurança

### Revisão estática

Análise de código ou configuração sem executar o sistema analisado.

Permite identificar problemas e controles presentes nos arquivos disponíveis.

Não comprova, isoladamente, o comportamento completo da aplicação em execução.

### Testes funcionais

Verificam se as funcionalidades apresentam os resultados esperados.

Exemplos:

- Autenticação com credenciais válidas.
- Rejeição de credenciais incorretas.
- Tratamento de entradas inválidas.
- Preservação das funcionalidades após correções.

### Testes de segurança

Verificações realizadas dentro de um escopo autorizado para avaliar controles e propriedades de segurança.

Devem considerar o ambiente, os possíveis impactos e as limitações existentes.

### Evidência

Informação observável que sustenta uma conclusão.

Exemplos:

- Trechos de código.
- Configurações.
- Registros de eventos.
- Resultados de testes.
- Documentação técnica.

### Hipótese

Explicação ou possibilidade que ainda precisa ser confirmada por evidências.

A ausência de um controle em determinado arquivo não comprova sua ausência em todo o sistema.

### Falso positivo

Situação em que uma análise aponta uma vulnerabilidade que não está efetivamente presente no contexto avaliado.

### Falso negativo

Situação em que uma vulnerabilidade existente não é identificada durante a análise.

Ferramentas automatizadas e agentes de IA podem produzir falsos positivos e falsos negativos.

A validação humana continua sendo importante.

## 10. DevSecOps

DevSecOps integra práticas de segurança ao ciclo de desenvolvimento e operação de software.

O objetivo é identificar e tratar problemas de segurança continuamente.

### Shift Left Security

Abordagem que incentiva a consideração da segurança desde as etapas iniciais do desenvolvimento.

### SAST — Static Application Security Testing

Análise estática de código para identificar possíveis problemas de segurança.

### DAST — Dynamic Application Security Testing

Avaliação de segurança de uma aplicação em execução, dentro de um ambiente autorizado.

### SCA — Software Composition Analysis

Análise de componentes e dependências de software para identificar riscos conhecidos.

### Secret Scanning

Identificação de possíveis credenciais, tokens e segredos presentes em arquivos ou repositórios.

### Integração contínua

Verificações de segurança podem ser incorporadas aos processos de desenvolvimento e integração contínua.

Essas verificações complementam a revisão humana e não garantem, isoladamente, a ausência de vulnerabilidades.

## 11. Ética e responsabilidade

Atividades de segurança devem respeitar:

- Autorização.
- Escopo definido.
- Privacidade.
- Confidencialidade.
- Integridade dos sistemas.
- Legislação aplicável.

Ambientes de laboratório são recomendados para atividades educacionais.

A exposição pública de um sistema não representa autorização para realizar testes.

Análises educacionais não substituem auditorias profissionais completas.

Informações sensíveis devem ser protegidas durante investigações e na documentação de evidências.

## 12. Boas práticas gerais

- Manter sistemas e dependências atualizados.
- Utilizar autenticação forte.
- Aplicar o princípio do menor privilégio.
- Reduzir exposições desnecessárias.
- Proteger senhas e credenciais.
- Validar entradas e utilizar mecanismos seguros de acesso a dados.
- Monitorar eventos relevantes.
- Realizar backups e testar restaurações.
- Corrigir vulnerabilidades conhecidas.
- Validar correções implementadas.
- Documentar evidências e limitações.
- Revisar continuamente os controles de segurança.

## 13. Referências oficiais

| Referência | Endereço |
|------------|----------|
| OWASP | https://owasp.org/ |
| OWASP Cheat Sheet Series | https://cheatsheetseries.owasp.org/ |
| MITRE ATT&CK | https://attack.mitre.org/ |
| MITRE CWE | https://cwe.mitre.org/ |
| CVE Program | https://www.cve.org/ |
| NIST NVD | https://nvd.nist.gov/ |
| FIRST CVSS | https://www.first.org/cvss/ |
| NIST Cybersecurity Framework | https://www.nist.gov/cyberframework |
| Ubuntu Security | https://ubuntu.com/security |

Informações sobre versões, vulnerabilidades recentes, pontuações e recomendações específicas devem ser confirmadas nas fontes oficiais.

---

Esta base de conhecimento possui finalidade educacional e defensiva.

Deve ser utilizada em conjunto com as instruções do `AGENTS.md`, a persona do agente e a skill `vulnerability-analysis`.