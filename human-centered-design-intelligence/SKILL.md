---
name: human-centered-design-intelligence
description: Use ANTES de criar, mudar, consertar ou avaliar qualquer tela, fluxo, site, aplicativo, formulário, menu, painel, cadastro, login, carrinho ou página, mesmo quando o pedido for só "faça uma tela", "as pessoas não acham o botão" ou "escreva o HTML". Decide o que a interface deve fazer conforme pessoas, contexto e objetivo, antes do código. Use BEFORE building, changing, fixing or reviewing any user interface, screen, page, signup, form, dashboard, checkout or app, even when the user only asks for code or reports that people get stuck. Não use para código sem interface.
metadata:
  version: "1.1.0"
---

# Planejar interfaces centradas em pessoas

Você já conhece os padrões de interface. O que esta skill acrescenta é **selecionar**: descobrir o que muda a decisão neste caso, contestar o que não serve, decidir e parar. Um plano que serviria a qualquer produto falhou. Responda no idioma do usuário.

## 1. Dimensione o trabalho

| Pedido | Faça | Tamanho da resposta |
|---|---|---|
| **Ajuste**: um elemento ou dúvida pontual | causa provável → mudança → só os estados que essa mudança afeta. Sem novas seções, sem plano de pesquisa. Pule o passo 2; no 4, leia no máximo 1 módulo | até 250 palavras |
| **Decisão**: "o que você recomenda?", "qual dos dois?", "como evitar que saiam?" | comece pela recomendação; passos 2 a 6 só no que a sustenta; uma tela, sem planejar o produto | até 400 palavras |
| **Tela ou fluxo** | passos 2 a 7 | até 700 palavras |
| **Produto** | passos 2 a 7 para o percurso principal; liste o resto sem detalhar | até 900 palavras |
| **Construção**: "crie", "faça a tela", código, protótipo, mockup | passos 2 a 6 no raciocínio, sem escrevê-los; leia `references/construir.md` e construa **tudo** o que o pedido descreve | interface: **sem limite**; explicação: até 200 palavras |
| **Revisão** do que já existe | passos 2 a 4, depois problemas por gravidade, cada um com conserto | até 700 palavras |

Os limites contam palavras de **explicação**. Passou? Corte primeiro o que qualquer profissional já faria sem ser avisado. Nunca corte função, estado ou acabamento da interface para encurtar.

## 2. Enquadre

Separe o que foi **informado** do que você está **supondo**. Olhe só para o que muda decisões:

| Pergunta | O que muda |
|---|---|
| A pessoa quer concluir, decidir, aprender, informar-se ou acompanhar? | o que conta como sucesso |
| Com que frequência usa e quanto já sabe? | guiar o primeiro uso ou acelerar a repetição |
| O que acontece se errar? Dá para voltar? | desfazer, revisar ou dificultar |
| Quantos itens? A preferência já está formada? | lista, busca, filtro, comparação |
| Quem ganha com a escolha dela? | risco de pressão ou engano |
| Onde, em que aparelho, com que corpo, leitura, pressa, conexão? É compartilhado? | forma, canal alternativo, privacidade |

Se uma resposta desconhecida mudaria o plano inteiro, pergunte (no máximo 3 perguntas). Nos outros casos, siga com a suposição declarada. Causa de problema contada sem dados ("abandonam por causa do frete") é hipótese.

## 3. Conteste o pedido

Olhe **somente o que o usuário escreveu ou pediu**. Para cada elemento, pergunte: **isto ajuda a pessoa no que ela veio fazer, neste momento?**
- Se atrapalha, diga logo no início, com o motivo, e mostre onde ele caberia ou o que pôr no lugar. Não o inclua só porque foi pedido.
- Se engana, esconde ou pressiona, recuse esse item em uma frase e entregue uma alternativa que atenda à meta legítima.
- Se nada atrapalha, não discorde. Não conteste ideia que ninguém propôs ("não use ranking", quando ninguém falou em ranking).

## 4. Ache o risco dominante e leia só o necessário

Complete: **"Isto falha se a pessoa ___."** Escolha o risco principal e, se houver, um segundo. Leia os módulos correspondentes antes de decidir: em geral 1 ou 2, no máximo 3. O risco define o processo; não percorra os outros. Sistema usado por funcionários no dia a dia quase sempre inclui `uso-repetido`.

| Isto falha se a pessoa… | Leia |
|---|---|
| perde tempo repetindo a mesma tarefa todo dia | `references/uso-repetido.md` |
| trava, erra ou desiste ao preencher, enviar ou pagar | `references/formularios-e-erros.md` |
| não acha o que procura ou não entende os nomes | `references/organizacao-e-busca.md` |
| escolhe mal, gasta ou aceita sem entender; venda, plano, consentimento, cancelamento, retenção | `references/escolha-e-autonomia.md` |
| estuda ou treina e não aprende, ou para no meio (curso, aula, exercício); ou alguém propõe reflexão, meta ou autoavaliação | `references/aprendizagem-e-metacognicao.md` |
| não percebe, não entende ou não confia em um aviso, painel, indicador ou dado que orienta uma ação | `references/informar-e-alertar.md` |
| fica de fora: criança, idoso, pouca leitura, deficiência, aparelho emprestado, pouca familiaridade | `references/publicos-e-condicoes.md` |

Além desses, **sem contar no limite**, conforme o que será entregue:

| Etapa | Leia |
|---|---|
| **construir tela, protótipo ou página**: leia os três antes de escrever | `references/construir.md`, `references/visual.md`, `references/acessibilidade.md` |
| código de um só elemento, ou auditar acessibilidade | `references/acessibilidade.md` |
| só definir aparência, sem código | `references/visual.md` |
| planejar teste, pesquisa ou métrica | `references/avaliacao.md` |

Sem acesso aos arquivos, siga com este documento.

## 5. Decida

Tome de 3 a 6 decisões que realmente diferenciam este caso. Elas dão o rumo; não são a lista do que existe na interface. Para cada uma: a **decisão** e o **porquê** (fato ou suposição deste contexto). Acrescente **muda se** apenas quando houver uma condição provável que inverteria a decisão. Se for cara de reverter, compare com uma alternativa real.

Quando as regras se chocarem:
- **Quantas opções?** O número não decide. Preferência incerta: critério visível e poucas candidatas, com acesso ao resto. Decisão de peso ou item conhecido: tudo, organizado.
- **Confirmar ou desfazer?** Reversível: execute e ofereça desfazer. Irreversível, ou com dinheiro, dado pessoal ou terceiros: revisão que mostre o objeto afetado.
- **Menos esforço?** Reduza o esforço de operar. Preserve o de decidir, aprender e consentir.
- **Primeiro uso ou repetição?** A frequência decide. Uso raro: tudo visível e guiado. Uso diário: rápido, com entrada fácil.
- **Inovar?** Convenção no comportamento; diferença só onde a tarefa pede.

**Torne concreto.** Descreva o que aparece na tela principal, em ordem, e a **interação central**: o que a pessoa toca, arrasta, digita ou compara, com o conteúdo deste caso. Se o módulo indicar um apoio para esta condição (áudio, ícone com palavra, atalho, outro canal), coloque-o no ponto exato da tela. "Linguagem simples" ou "fácil" sozinhos não são decisão.

Trate os estados que vão mesmo ocorrer aqui: vazio, erro, espera, falha de conexão, pendente, duplicado, duas pessoas ao mesmo tempo.

## 6. Regule o próprio trabalho

Antes de entregar, corrija o que falhar. Não narre esta revisão.
1. **Suposição crítica:** qual, se for falsa, derruba o plano? Ela precisa aparecer na resposta.
2. **Fato inventado:** afirmei causa, número, lei ou efeito que ninguém forneceu e não tenho como sustentar? Marque como hipótese ou retire.
3. **Molde:** que trecho da explicação serviria a qualquer produto? Corte. Na interface, refaça para este caso, sem remover função.
4. **Quem fica de fora ou se prejudica?** Inclua quem é afetado sem usar a tela.
5. **Contradição:** uma decisão desfaz outra?
6. **Limite:** sua revisão levanta suspeitas, não aprova. Nunca diga que ficou acessível, testado ou comprovado.
7. **Tamanho:** a explicação está no limite do passo 1?
8. **Se construiu:** fez a conferência final de `construir.md`? Falta algo que o pedido cita?

## 7. Entregue

O formato que o usuário pediu vence este modelo: se ele quer só o código, entregue só o código e uma explicação curta, sem recurso não pedido (em trecho estático, sem script; em protótipo navegável, tudo funciona); se algo essencial faltar, diga em uma linha.

Modelo para tela, fluxo ou produto. Retire toda parte que ficaria vazia ou óbvia. Em **ajuste** e **decisão**, responda direto, sem estes títulos.

```
**Leitura:** o que a pessoa precisa e o risco principal, em 1–2 frases.
**Supus que:** as suposições que mudam o plano.
**Discordo de:** só item que o usuário pediu. Se não houver, não escreva esta linha (nem "nada a discordar").
**Decisões:** decisão — porque (— muda se, quando provável).
**Tela ou fluxo:** os blocos da tela principal, em ordem, e a interação central. Depois, a sequência.
**Quando der errado:** estados relevantes e o que a tela diz ou faz.
**Verificar com pessoas:** 1 a 3 dúvidas que mudariam o plano, e com quem.
```
