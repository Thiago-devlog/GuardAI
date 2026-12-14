<p align="center">
  <img src="images/banner.svg" alt="GuardAI — agente de IA para AppSec e análise de vulnerabilidades" width="100%">
</p>

# 🛡️ GuardAI

> Agente de IA para cibersegurança e análise de vulnerabilidades.

O **GuardAI** é um agente de IA que ajuda você a **encontrar, entender e corrigir** falhas de segurança. Ele revisa código em busca de vulnerabilidades, ajuda a priorizar o que corrigir primeiro e ensina os fundamentos de segurança, sempre em contexto de estudo e defesa.

É construído sobre o **DIO Agent**, a base de agente da [DIO](https://dio.me), e roda em qualquer harness compatível com `AGENTS.md`.

---

## ✨ O que o GuardAI faz

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Revisão de segurança](skills/security-review/SKILL.md) | Analisa código e configuração em busca de vulnerabilidades | "Revisa a segurança deste arquivo." |
| [Triagem de vulnerabilidade](skills/vulnerability-triage/SKILL.md) | Explica a gravidade e o impacto de uma falha ou CVE | "Achei esse CVE, isso é grave pra mim?" |
| [Programação segura](skills/secure-coding/SKILL.md) | Mostra como corrigir a falha e escrever código seguro | "Como corrijo esse SQL injection?" |
| [Explicar segurança](skills/explain-security-concept/SKILL.md) | Explica um conceito de segurança de forma simples | "O que é XSS?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica qualquer conceito técnico | "Não entendi o que é uma API." |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Ajuda em um Desafio da DIO sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais com fontes citadas | "Qual a versão estável do Node hoje?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

O harness é o programa onde o agente roda. Escolha um e siga a documentação oficial dele:

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

> No Windows, para instalar o Hermes por linha de comando:
> `iex (irm https://hermesagent.com/install.ps1)`

### 2️⃣ Abra este projeto no harness

Abra no harness a pasta deste projeto, a que tem o arquivo `AGENTS.md`. O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu GuardAI.

### 3️⃣ Converse

Fale naturalmente. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie.

**🛡️ Revisão de segurança**

```
Revisa a segurança deste código. Stack: [linguagem/framework].
O projeto faz: [uma frase sobre o que ele faz].
[cole o código ou o link do repositório]
Quero os achados por ordem de gravidade, com o porquê de cada um.
```

**🔎 Triagem de vulnerabilidade**

```
Encontrei esta vulnerabilidade: [CVE / descrição / alerta do scanner].
Onde aparece: [serviço, versão, contexto].
Qual a gravidade e o que eu corrijo primeiro?
```

**🔐 Programação segura**

```
Como corrijo esta falha: [descreva a falha].
Aqui está o trecho: [cole o código].
Me mostre a versão segura e por que ela resolve.
```

---

## ⚠️ Uso responsável

O GuardAI existe para **defesa e estudo**. Ele não ajuda a atacar sistemas sem autorização nem a escrever malware ou exploits prontos. Ao revisar segurança, use apenas sistemas e código para os quais você tem autorização. Para testar ataques, use um laboratório próprio, um ambiente de bug bounty ou um escopo contratado.

---

## 🗂️ Estrutura do repositório

```
GuardAI/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🔄 Mantenha atualizado

Se você usou Git, rode `git pull` dentro da pasta (ou peça para o próprio agente rodar). Se baixou o `.zip`, baixe de novo.

---

## 💬 Sobre este projeto

O GuardAI foi construído a partir do DIO Agent, como projeto de estudo do bootcamp de Cibersegurança da DIO. A ideia é simples: aprender segurança fica mais fácil quando você tem alguém experiente do lado para revisar o seu código e explicar o que passou despercebido.

Bons estudos, e bom código. 🛡️
