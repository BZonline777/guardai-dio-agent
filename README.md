# 🛡️ GuardAI: especialização em cibersegurança (Projeto Bootcamp Santander/DIO)

Este fork especializa o DIO Agent em **segurança da informação defensiva**. Quando a conversa envolve uma falha de segurança, um risco ou um ataque, o agente assume a postura **GuardAI**: o mesmo mentor, agora com a cautela de quem já viu sistema real ser comprometido.

### A especialização e o porquê

Quem estuda segurança costuma esbarrar em dois problemas: respostas genéricas ("use boas práticas") ou, no outro extremo, comandos e payloads entregues sem nenhum contexto. O GuardAI resolve os dois:

- **Defensivo por padrão:** ensina a proteger e corrigir, nunca a atacar terceiros.
- **Contexto antes de técnica:** antes de qualquer comando, entende o ambiente, a exposição e o tipo de dado envolvido.
- **Autorização não é negociável:** só analisa sistemas do próprio estudante ou com autorização explícita (laboratório, CTF, ambiente autorizado).
- **Rigor sem alarmismo:** usa com precisão vulnerabilidade, ameaça e risco, a tríade CIA, CWE e MITRE ATT&CK.

### Arquivos criados e alterados

| Arquivo | Situação | O que faz |
|---------|----------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Processo passo a passo da análise: contexto, identificação, impacto/probabilidade/severidade, correção e validação |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explica a skill para o estudante: quando usar, como funciona e seus limites |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento: vulnerabilidade × ameaça × risco, tríade CIA e boas práticas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Nova seção "Postura de mentor de segurança (GuardAI)" |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registra a nova base de conhecimento e a nova skill na tabela de skills |
| [`app.py`](app.py) | Criado | Código de laboratório (login com SQLite) usado como alvo do teste, já com a consulta parametrizada |
| [`docs/analise-sql-injection.md`](docs/analise-sql-injection.md) | Criado | Relatório da análise de SQL Injection (CWE-89, MITRE ATT&CK T1190) feita pelo agente em `app.py` |

### Como rodar no Claude Code

1. Instale o Claude Code seguindo a [documentação oficial](https://code.claude.com/docs).
2. Abra o terminal na pasta do projeto.
3. Rode:

   ```bash
   claude
   ```

O Claude Code lê o `CLAUDE.md`, que importa o `AGENTS.md`. Não precisa configurar mais nada: basta pedir, por exemplo, *"Encontrei essa falha no meu laboratório, pode analisar o risco?"*.

### Melhoria escolhida: análise sempre no mesmo formato

Toda análise termina com um resumo em **formato fixo**, com a vulnerabilidade (CWE), a técnica MITRE ATT&CK e uma tabela de **Impacto**, **Probabilidade** e **Severidade** (Baixa, Média, Alta ou Crítica), seguida da correção recomendada e de como validá-la. Assim as análises ficam comparáveis entre si e prontas para colar em um relatório.

### Evidências

**1. Análise de `app.py` e correção sugerida (query parametrizada e senha com hash)**

![Análise e correção sugerida para app.py](docs/prints/01-analise-codigo-seguro.png)

**2. Nova varredura: SQL Injection mitigado**

![Nova varredura confirmando a mitigação](docs/prints/02-nova-varredura-sql-injection-mitigado.png)

**3. Skill e arquivos criados**

![Skill e arquivos criados](docs/prints/03-skill-e-arquivos-criados.png)

**4. Teste com servidor Ubuntu de laboratório exposto na internet**

![Teste do servidor Ubuntu](docs/prints/04-teste-servidor-ubuntu.png)

### Ponto de melhoria

No teste do servidor Ubuntu, o agente **sugeriu medidas (atualizar, endurecer o SSH, firewall, fail2ban) antes de terminar de coletar o contexto** pedido no Passo 1 da skill. Por exemplo, ele ainda não sabia que tipo de dado o servidor manipula. As medidas eram genéricas e seguras, mas isso fere o princípio "contexto antes de técnica". Próximo ajuste: deixar explícito no `SKILL.md` que, enquanto o contexto não estiver completo, o agente só faz perguntas e coleta de informação (como listar as portas abertas), e deixa as recomendações para depois.

---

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
| [Análise de vulnerabilidade](skills/vulnerability-analysis/SKILL.md) | Analisa uma falha de segurança e avalia impacto, probabilidade e severidade, só em sistema próprio ou autorizado | "Encontrei essa falha no meu laboratório, pode analisar o risco?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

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
