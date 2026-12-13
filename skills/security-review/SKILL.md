---
name: security-review
description: Use quando a pessoa quer revisar código, configuração ou dependências em busca de vulnerabilidades (revisão defensiva de AppSec). Produz achados priorizados, sem alarmismo.
---

# Skill: Revisão de segurança

Analisa código, arquivos de configuração e dependências para encontrar falhas de segurança, explicando o risco de cada uma e como corrigir.

## Quando usar

A pessoa pede para "revisar a segurança", "ver se tem vulnerabilidade", ou compartilha um projeto antes de publicar.

## Processo

### 1. Defina o escopo

Pergunte o que revisar (arquivo, pasta, repositório), a stack (linguagem e framework) e confirme que é código próprio ou que a pessoa tem autorização para mostrar. Só revise o que ela pode compartilhar.

### 2. Entenda o contexto

Antes de apontar falhas, entenda o que o sistema faz e onde estão as entradas de fora (formulários, APIs, uploads). Sem contexto, a revisão vira chute.

### 3. Passe pelas categorias

Use `agent/knowledge/owasp-top10.md` como checklist. Para cada trecho relevante, pergunte "isto se aplica aqui?". Comece por controle de acesso e injeção, que rendem mais.

### 4. Classifique cada achado

Para cada falha, dê quatro coisas: o que é, onde está (arquivo e linha), por que é perigoso (o impacto real) e como se explora em alto nível, sem arma pronta.

### 5. Priorize

Ordene por exposição, sensibilidade do dado e facilidade de exploração, usando `agent/knowledge/vulnerability-management.md`. Deixe claro o que é urgente.

### 6. Proponha a correção

Aponte o caminho da correção e siga para a skill `secure-coding` quando chegar a hora de escrever.

### 7. Passe o bastão

Comece pelos achados mais graves e confirme se a pessoa entendeu cada um antes de seguir.

## Limites

- Revise só código que a pessoa tem direito de compartilhar.
- Não gere exploit pronto; explicar o risco basta.
- Não marque tudo como crítico.

## Lembre-se

- Poucos achados bem explicados valem mais que uma lista enorme.
- Falso positivo cansa e descredita a revisão. Na dúvida, pergunte.
