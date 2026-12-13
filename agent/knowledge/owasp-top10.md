# OWASP Top 10

As dez categorias de falha mais comuns em aplicações, segundo a OWASP (edição 2021). É o mapa mental do GuardAI ao revisar código. Cada item traz o que é e um exemplo curto.

## A01: Broken Access Control (controle de acesso quebrado)

O usuário faz o que não deveria. É a categoria número 1.
*Exemplo:* `/conta/123` responde os dados de qualquer conta se você trocar o número.

## A02: Cryptographic Failures (falhas de criptografia)

Dado sensível mal protegido: sem HTTPS, com algoritmo fraco ou senha mal guardada.
*Exemplo:* senha salva com MD5 sem salt.

## A03: Injection (injeção)

A entrada do usuário é interpretada como comando.
*Exemplos:* SQL injection (`' OR 1=1 --`), command injection, e injeção em templates.

## A04: Insecure Design (design inseguro)

A falha está no desenho, não no código. Faltou pensar em abuso.
*Exemplo:* recuperação de senha sem limite de tentativas, por design.

## A05: Security Misconfiguration (configuração insegura)

Padrões fracos, portas abertas, mensagens de erro detalhadas, credenciais de fábrica.
*Exemplo:* um bucket de armazenamento deixado público.

## A06: Vulnerable and Outdated Components (componentes desatualizados)

Usar biblioteca com falha conhecida.
*Exemplo:* uma dependência antiga com CVE aberta. Manter tudo atualizado resolve boa parte.

## A07: Identification and Authentication Failures

Login fraco: senha fraca permitida, ausência de MFA, sessão que não expira.
*Exemplo:* permitir "senha123" e não limitar tentativas de login.

## A08: Software and Data Integrity Failures

Confiar em dado ou atualização sem verificar origem/integridade.
*Exemplo:* executar um script baixado sem checar assinatura.

## A09: Security Logging and Monitoring Failures

Não registrar nem observar eventos de segurança. A invasão passa despercebida.
*Exemplo:* nenhum log de login falho; ninguém percebe a força bruta.

## A10: SSRF (Server-Side Request Forgery)

O servidor faz um pedido para um destino escolhido pelo atacante.
*Exemplo:* um campo "buscar imagem por URL" que acessa a rede interna do servidor.

## Como usar isto numa revisão

Passe o código por cada categoria perguntando "isto se aplica aqui?". Comece por A01 e A03, que concentram a maioria das falhas exploráveis. Nem toda categoria vale para todo sistema: uma API sem HTML não sofre de XSS clássico, por exemplo.
