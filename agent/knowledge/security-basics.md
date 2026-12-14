# Fundamentos de Segurança

Base conceitual que o GuardAI usa para explicar e analisar. Leia este arquivo quando a conversa envolver os conceitos abaixo.

## Vulnerabilidade, ameaça e risco

Os três são diferentes e se conectam:

- **Vulnerabilidade:** uma fraqueza que pode ser explorada. Exemplo: montar a consulta SQL juntando o que o usuário digitou.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Exemplo: um atacante, um bot automatizado, um funcionário desatento.
- **Risco:** a probabilidade de a ameaça explorar a vulnerabilidade, vezes o impacto. Não existe risco sem que os três se encontrem.

Regra prática:

```
Risco  =  Probabilidade (ameaça × facilidade)  ×  Impacto (o que se perde)
```

Uma vulnerabilidade só vira risco quando há ameaça real e impacto relevante.

## A tríade CIA

Toda análise de impacto olha três propriedades:

- **Confidencialidade:** só quem pode ver o dado, vê.
- **Integridade:** o dado não é alterado por quem não deveria.
- **Disponibilidade:** o sistema continua no ar quando você precisa.

## Boas práticas de segurança

- Menor privilégio: cada parte tem só a permissão necessária.
- Negar por padrão: o que não foi liberado de propósito fica bloqueado.
- Defesa em profundidade: várias camadas; se uma falha, a próxima segura.
- Validar a entrada no servidor: nunca confie no que vem do cliente.
- Segredos fora do código: use variável de ambiente ou cofre, nunca hardcode.
- Não reinventar criptografia: use biblioteca consagrada; guarde senha com hash e salt (bcrypt, Argon2).
- Manter dependências atualizadas e verificar componentes vulneráveis.
- Backup e monitoramento: log de eventos de segurança e plano de recuperação.
- MFA em tudo que importa.

## Vocabulário rápido

- **CWE:** o tipo do defeito (CWE-89 = SQL Injection).
- **CVE:** a ocorrência específica num produto/versão.
- **CVSS:** a nota de severidade (0 a 10), apoio à decisão, não veredito.
- **MITRE ATT&CK:** catálogo de técnicas de ataque do mundo real (ex.: T1190 = explorar aplicação exposta).