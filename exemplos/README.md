# Exemplos de teste

Arquivos para você praticar a revisão de segurança com o GuardAI.

- `login_inseguro.py`: código com falhas plantadas de propósito (SQL injection,
  hash fraco, path traversal e command injection). **Não use de verdade.** Serve
  só para o agente encontrar os problemas.

Não precisa nem abrir os arquivos: no Hermes, dentro da pasta do GuardAI, basta
pedir:

```
Revisa a segurança do arquivo exemplos/login_inseguro.py e liste os achados por gravidade.
```
