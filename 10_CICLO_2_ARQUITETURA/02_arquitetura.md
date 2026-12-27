# 2. Arquitetura e justificativas

## 2.1 O que decidiu a estrutura
Antes de escrever a Skill, os casos de teste foram respondidos pelo Claude Haiku **sem ela**. Ele já conhecia os padrões de interface. As falhas eram de julgamento:

| Falha observada | Resposta da Skill |
|---|---|
| Suposição e causa apresentadas como fato | Passo 2 e revisão, itens 1 e 2 |
| Mesmo roteiro longo para qualquer produto | Passo 1 (tamanho) e passo 4 (risco dominante) |
| Aceitou pedido que prejudicava o usuário (reflexão antes de pagar) | Passo 3 |
| Esqueceu o que é específico de um tema (revisão após dias, conflito de interesse) | Módulos |

Isso confirma a sua orientação: uma enciclopédia repetiria o que o modelo já sabe.

## 2.2 Alternativas
| Opção | Decisão | Motivo |
|---|---|---|
| Um arquivo só, com tudo | descartada | todo pedido pagaria por todo o conteúdo |
| Só o núcleo | mantida como **modo reduzido** | já entrega a maior parte do ganho; serve onde não há suporte a arquivos |
| **Núcleo + módulos escolhidos pelo risco** | **adotada** | processo muda conforme o caso; o módulo de ensino foi decisivo |
| Motor de decisão com pontuação | descartada | nenhuma fonte fornece pesos; daria falsa precisão |

**Há um mecanismo de decisão, mas não um motor numérico:** a frase "isto falha se a pessoa ___" escolhe o módulo, e tabelas "se, então, exceto" orientam cada decisão.

## 2.3 Metacognição
- **Da IA (transversal):** passo 6 do núcleo, em toda tarefa.
- **Do usuário (especializada):** módulo próprio, que começa perguntando se o produto precisa disso e lista quando **não** usar.

## 2.4 Por que dez módulos
Sete correspondem a formas diferentes de falhar; três, a etapas (aparência, código, avaliação). Ficaram fora por escolha: produtos com IA, jogos, direito, plataformas e texto de interface como tema próprio.

## 2.5 Custo
O núcleo tem cerca de 1.300 palavras e cada módulo, de 290 a 455. A IA lê o núcleo e de 0 a 3 módulos, nunca os 10.
