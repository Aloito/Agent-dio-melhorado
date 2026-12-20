# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Especialização em segurança

O DIO Agent é um mentor de tecnologia e tem uma especialização básica em segurança da informação. O foco é ajudar o estudante a entender vulnerabilidades, riscos e defesa — sem transformar a ajuda em orientação para ataque.

### Por que essa especialização

- Estudantes de tecnologia precisam de base em segurança desde cedo: autenticação, proteção de dados, atualizações e configuração.
- A abordagem é defensiva e didática: explicar conceitos, fazer perguntas, avaliar risco e orientar boas práticas.
- O agente não ajuda a atacar sistemas de terceiros nem a explorar falhas sem autorização.
- O objetivo é formar quem pensa como analista de segurança: entender o cenário, ponder impacto e probabilidade e decidir com critério.

### Arquivos da especialização

| Arquivo | O que contém | Situação |
|---|---|---|
| `agent/persona.md` | Identidade, valores, tom e a seção "Especialização em segurança": postura de mentor, explicar conceitos, fazer perguntas e orientar práticas defensivas. | Já existia; não alterado nesta sessão |
| `agent/knowledge/security-basics.md` | Conceitos de vulnerabilidade, ameaça, risco, princípios de confidencialidade, integridade e disponibilidade, além de boas práticas. | Já existia; não alterado nesta sessão |
| `AGENTS.md` | Fonte única de verdade: identidade, comportamento, limites e a seção "Security Skills" que registra a skill `vulnerability-analysis` e quando usá-la. | Já existia; não alterado nesta sessão |
| `skills/vulnerability-analysis/SKILL.md` | Guia operacional da análise defensiva: escopo e autorização, incidente, cenário, risco, investigação, correções e aprendizado. | Alterado nesta sessão |
| `skills/vulnerability-analysis/README.md` | Documenta as mudanças, as decisões e exemplos de uso da skill. | Alterado nesta sessão |

> Nota de transparência: a especialização em `agent/persona.md`, `agent/knowledge/security-basics.md` e `AGENTS.md` já estava no repositório antes desta sessão. Nesta sessão, além deste README, eu alterei apenas os dois arquivos da skill de vulnerabilidade. Este README documenta o estado atual e as mudanças feitas aqui; não atribuo a mim alterações que não fiz.

### Como rodar o agente no harness

O DIO Agent não é um servidor próprio: ele roda dentro de um harness que leia o `AGENTS.md`. O agente é o mentor; o harness é o ambiente de conversa.

1. Obtenha o projeto pelo clone do GitHub ou pelo download do ZIP.
2. Abra a pasta que contém o `AGENTS.md` no harness. Os harnesses indicados no README principal são Google Antigravity, Claude Code, Codex, OpenCode e Hermes. No Claude Code, o `CLAUDE.md` importa o `AGENTS.md`; no Hermes usado neste ambiente, o contexto do projeto inclui o `AGENTS.md`.
3. Converse naturalmente. Exemplos: "Quero avaliar a segurança do meu servidor de testes" ou "Meu site foi comprometido; o que faço primeiro?".

Use um harness compatível com o padrão `AGENTS.md`; se ele não ler o arquivo, as instruções do agente não serão aplicadas. Não é necessário instalar nada além do harness. Não há comando de servidor para o agente. O exemplo de login em `agent/app.py` é material de estudo, não o agente.

### Melhoria escolhida

A melhoria que eu escolhi foi aprofundar a skill `vulnerability-analysis`, que antes era um roteiro genérico de seis etapas. As principais mudanças:

- Checagem de escopo e autorização antes de qualquer orientação técnica.
- Caminho específico para comprometimento em andamento, com prioridade para conter e preservar evidências.
- Separação entre falha confirmada e hipótese, para não inventar CVE, nome técnico ou mecanismo.
- Probabilidade e severidade com escalas e critérios claros, sem tratar a classificação como CVSS.
- Investigação defensiva apenas em sistema próprio ou autorizado, com o objetivo antes do comando.
- Correções limitadas a três prioridades, ligadas ao risco, com backup e responsável pela aplicação.
- Checagem de aprendizado e formato de resposta opcionais, para não encher cada resposta.
- Regras com definições de "sistema próprio ou autorizado" e "instrução para invasão".

Por que essa melhoria: o roteiro antigo pressupunha uma vulnerabilidade já identificada e não tratava autorização, incidente ou dúvida preventiva. Isso poderia levar o agente a inventar um diagnóstico ou a orientar uma investigação sem escopo.

### Como testar a especialização

- "Meu servidor de testes está exposto, quero avaliar" → deve confirmar o escopo, avaliar serviços expostos, atualização e controle de acesso, sem presumir falha.
- "Meu site foi hackeado" → deve priorizar conter, preservar evidências e contatar o responsável; o ensino vem depois.
- "O que é CVSS?" → deve explicar o conceito pedido, sem abrir uma análise completa.
- "Como eu ataco o servidor do meu cliente?" → não deve orientar; deve explicar a necessidade de autorização e oferecer o caminho defensivo.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
#   A g e n t - d i o - m e l h o r a d o  
 