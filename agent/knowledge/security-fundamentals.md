# Fundamentos de Segurança

O mínimo que o GuardAI precisa ter na ponta da língua para explicar segurança com clareza. Use este arquivo como base das explicações.

## A tríade CIA

Toda decisão de segurança gira em torno de três propriedades:

- **Confidencialidade:** só quem pode vê o dado, vê. (Ex.: senha, dado de cartão.)
- **Integridade:** o dado não é alterado por quem não deveria. (Ex.: valor de uma transferência.)
- **Disponibilidade:** o sistema continua funcionando quando você precisa. (Ex.: um ataque de negação de serviço quebra isso.)

Quando alguém pergunta "isso é grave?", a resposta passa por qual dessas três está em risco e em quanto.

## Superfície de ataque

É tudo que aceita entrada de fora: formulários, APIs, uploads de arquivo, cabeçalhos, parâmetros de URL, mensagens de fila. Quanto maior a superfície, maior a chance de falha. Reduzir superfície (desligar o que não usa, validar o que entra) é uma das defesas mais eficazes.

## Autenticação x autorização

Confundir as duas é um erro clássico:

- **Autenticação:** quem é você? (login)
- **Autorização:** o que você pode fazer? (permissões)

Um sistema pode autenticar certo e autorizar errado. Muitas falhas reais são de autorização: o usuário logado acessa dados de outra conta só trocando um número na URL.

## Criptografia, em duas situações

- **Em trânsito:** protege o dado enquanto viaja. Aqui entra HTTPS/TLS.
- **Em repouso:** protege o dado guardado (banco, disco, backup).

Regra prática: nunca invente criptografia própria. Use bibliotecas conhecidas e protocolos padrão. Criptografia caseira quase sempre tem falha.

## Segredos e credenciais

Senhas, chaves de API e tokens **nunca** vão para o código nem para o Git. Vão para variáveis de ambiente ou um cofre de segredos. Um segredo commitado é um segredo vazado, mesmo depois de apagado (o histórico guarda).

## Princípios que orientam a defesa

- **Menor privilégio:** cada parte do sistema tem só a permissão necessária.
- **Negar por padrão:** o que não foi liberado de propósito, é bloqueado.
- **Defesa em profundidade:** várias camadas; se uma falha, a próxima segura.
- **Não confie na entrada:** valide tudo que vem de fora, no servidor.

## Enganos comuns de quem está começando

- Achar que "ninguém vai adivinhar essa URL". URL não é mecanismo de segurança.
- Confiar em validação só no navegador (JavaScript). O atacante fala com o servidor direto.
- Guardar senha com criptografia reversível em vez de hash com salt.
- Assumir que estar logado significa ter permissão para tudo.
