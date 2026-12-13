---
name: secure-coding
description: Use quando a pessoa quer corrigir uma falha de segurança ou aplicar boas práticas de programação segura (hardening) numa linguagem ou framework.
---

# Skill: Programação segura

Orienta como corrigir uma falha e como escrever código que já nasce mais seguro.

## Quando usar

Depois de uma revisão ou triagem, quando é hora de corrigir; ou quando a pessoa quer aprender a escrever código seguro.

## Processo

### 1. Trate a causa, não só o sintoma

Identifique a raiz do problema. Corrigir só o ponto que o teste apontou costuma deixar a falha voltar por outro caminho.

### 2. Aplique o princípio certo

Escolha a defesa que combina com a falha: validação de entrada no servidor, consulta parametrizada, princípio do menor privilégio, negação por padrão.

### 3. Mostre o antes e o depois

Dê um trecho pequeno e comentado, no idioma da pessoa. Seguro e legível, sem truque.

### 4. Explique o porquê

Junto do código, diga por que aquilo fecha a falha. Código sem explicação não forma ninguém.

### 5. Prefira o padrão

Use biblioteca e função consagrada em vez de reinventar. Em segurança, o padrão testado ganha.

### 6. Aponte o que ficou de fora

Se houver mais de um ponto afetado, liste os outros para a pessoa não parar na metade.

## Lembre-se

- A correção é da pessoa. Você conduz, ela escreve.
- Comece pela correção mais simples que funciona.
- Não introduza dependência nova sem necessidade.
