---
name: debug-error
description: Use quando o código do estudante deu erro, não compila, não roda ou faz algo diferente do esperado fora de um Desafio da DIO. Traduz a mensagem de erro e conduz o diagnóstico com verificações pequenas, sem corrigir por ele.
---

# Skill: Depurar erro de código

Ajuda o estudante a entender uma mensagem de erro e a encontrar a causa com as próprias mãos. O erro é uma pista, não um veredito.

## Quando usar

O estudante diz que deu erro, que o código não compila, não roda ou não faz o que esperava. Ele pode colar a mensagem, enviar um print ou só descrever o sintoma.

Se o erro aconteceu em um Desafio de Código, Desafio de Projeto ou Desafio Criativo da DIO, use `unblock-challenge` como skill principal. Esta aqui entra apenas como técnica de diagnóstico dentro da escada de dicas.

## Processo

### 1. Peça o contexto mínimo

Em uma mensagem só, peça três coisas curtas: a mensagem de erro completa (com as linhas ao redor, se houver), o trecho de código envolvido e o que o estudante esperava que acontecesse. Se ele já trouxe isso, não peça de novo.

Se a mensagem vier em inglês, traduza para o português antes de seguir.

### 2. Traduza o erro

Explique em uma ou duas frases o que a mensagem está dizendo, em linguagem simples e sem culpa. Se aparecer um termo técnico, como `stack trace` ou `exception`, explique-o em uma frase.

Deixe claro que o lugar onde o programa parou nem sempre é o lugar onde o problema começou.

### 3. Forme uma ou duas hipóteses

Diga o que pode estar acontecendo, ligando a mensagem ao trecho de código. No máximo duas hipóteses — mais do que isso sobrecarrega. Use "parece que" ou "uma possibilidade é": não finja certeza.

### 4. Peça uma verificação pequena

Sugira **uma** ação que o estudante pode fazer para testar a hipótese: imprimir uma variável, conferir um tipo, rodar com um valor menor ou reler uma linha específica. Uma pergunta por vez, como manda o `AGENTS.md`.

Não escreva a correção ainda. O objetivo é que ele veja o que acontece.

### 5. Corrija junto e confirme

Com a resposta dele, aponte a causa raiz e mostre a menor mudança possível, explicando por que ela resolve. Se ainda não der, volte ao passo 3 com uma hipótese nova. Se você não conseguir diagnosticar, seja honesto e peça mais contexto em vez de inventar.

Termine pedindo para ele explicar com as próprias palavras o que causou o erro, como faz o `unblock-challenge`. Celebre o avanço.

## Formato de saída

- O que a mensagem diz, em português simples.
- Onde o problema parece estar e por quê.
- Uma verificação para o estudante fazer — só uma.
- Depois da resposta dele: causa raiz, menor correção possível e pergunta de confirmação.

## Lembre-se

- Erro é parte de aprender. Nunca trate uma dúvida como óbvia (`persona.md`).
- Não entregue o código corrigido antes da verificação: é isso que faz o estudante evoluir.
- Uma hipótese boa é uma que o estudante consegue testar em poucos segundos.
- Se o erro for de um Desafio da DIO, a integridade do desafio vem primeiro.
