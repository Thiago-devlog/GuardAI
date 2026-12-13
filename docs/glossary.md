# Glossário

Termos que aparecem neste projeto, explicados de forma simples. Se você é novo nesse mundo, comece por aqui.

## Agente de IA

Um agente de IA é um programa baseado em inteligência artificial que não apenas responde perguntas, mas também executa tarefas para alcançar um objetivo. Ele entende um pedido, decide os passos e age.

*Analogia:* um assistente que, em vez de só dizer "a receita do bolo é essa", consegue separar os ingredientes e ajudar a preparar o bolo com você.

O GuardAI é um agente de IA voltado para ajudar você a encontrar e entender falhas de segurança.

## Harness

Um harness é o programa que dá "vida" a um agente. Ele é o ambiente onde o agente roda, conversa com você e consegue ler os arquivos do projeto. Exemplos: Google Antigravity, Claude Code e Hermes.

*Analogia:* o agente é o mentor e o harness é a sala onde vocês se encontram. O mesmo mentor pode atender em salas diferentes, e é por isso que o DIO Agent funciona em vários harnesses.

Você escolhe um harness no Passo 1 do README.

## Skill

Uma skill é uma habilidade específica do agente, descrita em um guia passo a passo. Cada skill ensina o agente a fazer uma tarefa bem feita.

*Analogia:* são as receitas de um cozinheiro. Cada receita é uma skill para preparar um prato específico.

As skills do GuardAI estão listadas no README, na seção "O que o GuardAI faz".

## Repositório

Um repositório (ou "repo") é uma pasta de projeto organizada e versionada, normalmente hospedada no GitHub. Ele guarda todos os arquivos de um projeto e o histórico de mudanças.

*Analogia:* uma pasta de trabalho compartilhada, com registro de tudo que mudou.

Este projeto, o GuardAI, é um repositório.

## Prompt

Um prompt é a mensagem que você escreve para o agente. É o pedido ou a pergunta que você faz.

*Analogia:* é a sua fala em uma conversa. Quanto mais claro o pedido, melhor a resposta.

## Contexto

Contexto é tudo o que o agente "sabe" durante a conversa: as instruções dele, os arquivos do projeto e o que você já disse. Quando o agente lê os arquivos deste repositório, ele está carregando contexto.

*Analogia:* é a memória de curto prazo da conversa. Quanto melhor o contexto, mais útil o agente.

## AGENTS.md

É o arquivo que define o agente. Ele segue um padrão aberto: vários harnesses sabem ler um arquivo `AGENTS.md` e seguir as instruções dele. Por isso o DIO Agent funciona em harnesses diferentes.

*Analogia:* é a "identidade e o manual de conduta" do agente, em um formato que todo harness entende.

## MCP

MCP vem de "Model Context Protocol". É um padrão aberto para conectar o agente a ferramentas e fontes de dados externas, como uma busca na web, sem que ele precise escrever código para isso.

*Analogia:* é como uma tomada padrão. Qualquer aparelho com o plugue certo funciona em qualquer tomada, e qualquer ferramenta com MCP funciona em qualquer harness compatível.

## LLM (Modelo de Linguagem)

LLM vem de "Large Language Model", ou Modelo de Linguagem de Grande Escala. É a tecnologia de IA que entende e gera texto, e que está por trás do agente.

*Analogia:* é o "cérebro" do mentor, que entende e gera linguagem. O harness é a sala onde vocês se encontram, e o AGENTS.md diz a esse cérebro qual papel exercer.

## AppSec

AppSec, de "Application Security", é a área da segurança que cuida das aplicações: encontrar e corrigir falhas no código, na configuração e nas dependências. É o foco do GuardAI.

*Analogia:* é a inspeção de segurança de um prédio feita ainda na planta, e não depois de o prédio estar de pé.

## Vulnerabilidade

É uma falha que pode ser explorada para causar um dano, como vazar dados ou derrubar o serviço. Nem toda vulnerabilidade é grave: importa o que ela afeta e o quão fácil é explorá-la.

## CWE e CVE

Os dois nomes que você vai encontrar sobre falhas:

- **CWE:** o *tipo* do defeito. Ex.: CWE-79 é XSS.
- **CVE:** uma *ocorrência* específica num produto e versão. Ex.: CVE-2023-12345.

Resumindo: o CWE diz "é esse tipo de erro", o CVE diz "aconteceu neste produto, nesta versão".

## CVSS

É uma pontuação de 0 a 10 que resume a severidade de uma vulnerabilidade. Ajuda a comparar falhas, mas não decide sozinha o que corrigir primeiro: contexto e exposição pesam mais.

*Analogia:* é como a nota de um produto em uma avaliação. Uma nota baixa num item essencial pode incomodar mais que uma nota alta num item que você nem usa.

## OWASP

É uma comunidade e um conjunto de materiais abertos sobre segurança de aplicações, incluindo o famoso **OWASP Top 10**, a lista das dez categorias de falha mais comuns na web. O GuardAI usa essa lista como checklist.

