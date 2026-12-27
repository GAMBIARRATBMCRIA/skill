# 4. Mapa consolidado de conhecimentos e relações

**Códigos:** `L04-R2` = regra 2 da ficha do livro L04, em [livros/](livros/000_LEIA_ANTES.md). `C`, `M`, `A`, `F`, `T`, `B1` = trabalho anterior (ver [análise complementar](03_analise_materiais_complementares.md)). `X` = conflito entre fontes, tratado na seção 4.5.

**Situação de cada afirmação**
- **Evidência:** a fonte cita pesquisa, ou a validação anterior deu grau A ou B.
- **Prática convergente:** várias fontes independentes recomendam, sem estudo citado.
- **Interpretação:** relação feita nesta análise.
- **Hipótese:** precisa de teste.

## 4.1 O que as fontes sustentam em comum

| # | Conhecimento | Fontes | Situação |
|---|---|---|---|
| K1 | A pessoa percorre a tela em busca do que serve à meta e para na primeira opção razoável | L04, L08-R4, L12-R5, C08 | Evidência para a varredura; a força varia com a tarefa |
| K2 | Reconhecer é mais fácil que lembrar; o sistema deve carregar a informação | L01-R4, L02-R16, L09-R2, L12-R8, C04 | Evidência |
| K3 | O aviso só funciona perto de onde o olhar já está; sinal forte repetido perde efeito | L12-R2, R3, L04, C03 | Evidência |
| K4 | Toda ação precisa de resposta rápida e de resultado compreensível | L09, L12 cap. 14, C29 | Evidência para os prazos como aproximação; prática convergente no resto |
| K5 | Desfazer protege melhor que confirmar | L02-R14, L04-R12, L09-R9, L12-R12 | Prática convergente; a explicação pelo hábito (K3) é evidência |
| K6 | Prevenir o erro é melhor que avisar dele | L02-R15, L04-R13, L12-R12, L03 | Prática convergente |
| K7 | Estrutura larga e rasa costuma superar a estreita e profunda | L13-R3, L07-R7 | Evidência: vários estudos, de grupos diferentes |
| K8 | Rótulo deve usar a palavra da pessoa e formar um conjunto coerente | L07-R8, L08-R3, R11, L02 | Prática convergente |
| K9 | A ajuda certa muda com frequência de uso e experiência | L02-R6 a R8, L09-R2, R3, L03-R2, C31 | Evidência (grau B) |
| K10 | Aparência melhora a percepção de facilidade sem garantir desempenho | L02, L15-R3, C21 | Evidência |
| K11 | O que a pessoa diz e o que faz divergem | L01-R16, L11-R11, L15-R3, C38, C39 | Evidência |
| K12 | Barreira de acesso exclui, mesmo sem intenção, com efeito semelhante ao de um padrão enganoso | L14-R8, C36, C40 | A exclusão é observada; a equivalência é interpretação de L14 |
| K13 | O projeto começa por meta e contexto, não por tela | L02, L03-R1, L07-R1, L11-R1 | Prática convergente, com grande acordo |
| K14 | Avaliar cedo e repetir vale mais que avaliar uma vez no fim | L03, L08-R15, L11, L15-R1 | Prática convergente |

## 4.2 Como as áreas se ligam

```mermaid
flowchart LR
  CTX["Contexto e meta<br/>L02 L03 L07 L11"] --> NEC["O que a pessoa precisa<br/>concluir, saber, sentir"]
  PSI["Percepção, memória, atenção<br/>L01 L12"] --> LIM["Limites que a tela respeita"]
  INC["Diversidade de corpo e situação<br/>L14"] --> LIM
  NEC --> EST["Organização e rótulos<br/>L07"]
  LIM --> EST
  EST --> INT["Interação e padrões<br/>L02 L04 L09"]
  LIM --> INT
  INT --> VIS["Hierarquia visual<br/>L08 L10"]
  EST --> VIS
  INT --> INF{"Influencia uma decisão?<br/>L05 L06"}
  INF -->|sim| ETI["Teste de autonomia<br/>B1, F12"]
  VIS --> AVA["Avaliação<br/>L03 L13 L15"]
  ETI --> AVA
  INC --> AVA
  AVA -->|corrige| CTX
```

O diagrama é **interpretação**: mostra dependência de informação (o que preciso saber antes), não uma ordem obrigatória nem uma proposta de módulos.

**Relações que têm apoio**
| De → para | O que passa |
|---|---|
| Cognição → interação | Explica por que a regra existe e quando pode ser quebrada (L12) |
| Contexto → padrão | Mesmo padrão, resultado oposto: assistente ajuda em tarefa rara e atrapalha na frequente (L04-R2, R3) |
| Arquitetura → visual | A hierarquia visual só pode mostrar uma hierarquia que exista (L08-R4, L10) |
| Pesquisa → todas | Muda suposição em fato; sem ela, tudo é hipótese (L11, L13) |
| Inclusão → todas | É condição em cada etapa, não etapa final (L14) |
| Decisão → ética | Toda influência passa por verificação (B1) |

**Relações que não foram forçadas**
- Vieses cognitivos (L05) explicam escolhas, mas **não** oferecem base para layout, navegação ou formulário.
- Não há nas fontes uma ligação demonstrada entre metacognição e padrões de interface (ver [lacunas](05_lacunas_e_limitacoes.md)).
- Beleza e usabilidade se influenciam na percepção; isso não autoriza usar uma como medida da outra.
- Os prazos de resposta (L12) e a capacidade de memória (C04) são fatos diferentes. Nenhum deles limita o número de itens de um menu.

## 4.3 Teoria separada de método

| Teoria (explica) | Método (executa) | Ligação |
|---|---|---|
| Sete estágios da ação (L09) | Perguntar em qual estágio a pessoa trava | Direta: já é diagnóstico |
| Metas, tarefas, modelos mentais (L02) | Dez passos, do problema ao cenário de validação | Direta |
| Necessidades de informação (L07) | Escolher esquema, busca e níveis conforme a necessidade | Direta |
| Lapso e engano (L09) | Lapso: desfazer e diferenciar. Engano: informar melhor | Direta |
| Prazos de percepção (L12) | Tabela de resposta por tempo | Direta |
| Vieses (L05) | Verificar o que a tela favorece | Parcial: diz o que olhar, não o que fazer |
| Gatilho, ação, recompensa (L06) | Auditoria de captura | Invertida: usada para recusar |
| Dois sistemas de pensamento (L01, L12) | nenhum confiável | Fica como explicação, fora das regras |
| Empatia e alteridade (L11) | Declarar suposição e pedir evidência | Interpretação |
| Suficiência (L04, L08) | Caminho certo cedo e com nome claro | Direta |

## 4.4 O que pode virar mecanismo

**Critérios** (respondidos com sim, não ou não sei)
| Assunto | Origem |
|---|---|
| Clareza de lugar: site, página, seções, opções, posição, busca | L08, teste do porta-malas |
| Página inicial: o que é, o que faço, o que há, por que aqui | L08-R13 |
| Estado completo: carregando, vazio, erro, sucesso, cancelado | L04, L09, L12; a lista de estados é interpretação |
| Contraste, foco, teclado, rótulo, título, alternativa textual | L14 e WCAG 2.2 `[EXT]` |
| Ação principal única e distinguível | L10-R8, L04-R10 |
| Autonomia: as sete perguntas | B1 |
| Rastreabilidade: cada elemento atende a um requisito | L02, passo 7 |

**Procedimentos** (sequência com saída definida)
| Procedimento | Origem | Saída |
|---|---|---|
| Do problema ao esboço | L02 | Requisitos, dados e funções, estrutura, cenários |
| Separar fato, dúvida e expectativa | L11-R1 | Lista de suposições |
| Diagnóstico por estágio | L09 | Estágio travado e conserto |
| Momento crítico | M20 | Recurso que falta e saída |
| Percurso cognitivo e avaliação por heurísticas | L03 | Problemas prováveis, sem usuário |
| Planejar medição | L15, L03 | Pergunta, métrica, tarefa, limite |

**Decisões do tipo "se… então… exceto…"**
| Decisão | Variáveis | Fontes |
|---|---|---|
| Assistente, página única ou formulário livre | frequência, ramificação, controle desejado | L04-R2 a R4 |
| Buscar, navegar ou os dois | necessidade de informação, volume | L07-R2, R11 |
| Confirmar, desfazer ou dificultar | reversibilidade, dano, frequência | L02-R14, L09-R9, R13 |
| Interromper ou informar sem parar | perda possível, experiência | L12-R3, L02-R13 |
| Padrão marcado ou escolha vazia | risco, consentimento, quem ganha | L01-R14, C10 |
| Mostrar tudo ou ordenar por critério | peso da decisão, preferência formada | X01 |
| Campo livre ou estruturado | variação do formato | L04-R13, R14 |
| Densidade alta ou espaçada | tempo de uso, experiência | L02-R5, R6, L10-R11 |
| Qual método de avaliação | tipo de pergunta, fase | L13-R1, L15-R2 |

São poucas variáveis repetidas: **frequência de uso, experiência, reversibilidade, consequência, preferência formada, volume, contexto físico e quem ganha com a escolha**. Essa repetição é o achado mais útil do mapa: se a Skill colher essas informações no início, a maior parte das regras pode ser aplicada. É **hipótese**, a testar no Ciclo 2.

## 4.5 Conflitos entre fontes

| Cód. | Conflito | Leitura proposta | Situação |
|---|---|---|---|
| X01 | **Quantas opções?** 3–4 (L01) × todas (L12-R13) × páginas com ~85 links (L07) | O número não decide. Preferência incerta e opções difíceis de comparar: critério e poucas candidatas, com acesso ao restante. Decisão de peso ou item conhecido: tudo, organizado | Evidência (C07, K7) |
| X02 | **Cliques ou clareza?** Desistem após 2–3 níveis (L07) × cliques claros não incomodam (L08-R6, L01-R5) | Preferir estrutura rasa (K7) e, em qualquer profundidade, escolha sem dúvida em cada passo | Evidência para rasa; prática para o resto |
| X03 | **Confirmar?** Quase nunca (L02, L04, L09) × proteger contra dano | Reversível: executar e oferecer desfazer. Irreversível ou com efeito em terceiros, dinheiro ou dado pessoal: revisão específica, que mostre o objeto afetado | Prática convergente, com limite `[EXT]` |
| X04 | **Avisar sem interromper** (L02-R13) × iniciante não percebe (ressalva do próprio L02) | Primeiro uso ou perda possível: aviso junto da ação. Uso repetido: discreto | Prática |
| X05 | **Não fazer pensar** (L08) × dificultar de propósito (L09-R13) × decidir com consciência (F6, C34) | Eliminar esforço de **operar**; preservar esforço de **decidir, aprender e consentir** | Interpretação, coerente com todas |
| X06 | **Projetar para o intermediário** (L02-R8) × para o primeiro uso (L02-R7, L14) | Decidir pela frequência. Uso único, raro ou público: primeiro uso. Diário: intermediário, com entrada fácil | Prática |
| X07 | **Rótulo é o último recurso** (L10-R10) × rótulo sempre (L14, L07-R9) | Pode sair da vista em dado óbvio; nunca do nome acessível. Em formulário e ícone ambíguo, fica visível | Prática e norma `[EXT]` |
| X08 | **Padrão ajuda** (L04, C10) × padrão captura (F5) | Só em baixo risco, explicado e fácil de trocar. Nunca em consentimento ou gasto | Evidência de efeito (B); limite ético |
| X09 | **Quantas pessoas testar?** 3–4 (L08) × 5–8 (L11) × sem número geral (L13, L15) | Rodadas pequenas para achar e corrigir; número maior e outro método para estimar. Não declarar "todos os problemas achados" | Evidência para "não há número geral" |
| X10 | **Recrutar qualquer pessoa** (L08) × perfil definido (L11, L14) | Qualquer pessoa serve só para clareza básica. Inclusão e domínio exigem o perfil | Prática |
| X11 | **Gostou** × **conseguiu** (L15-R3) | Medir os dois; em conflito, investigar, sem escolher o conveniente | Evidência |
| X12 | **Criar hábito** (L06, L01, L11 p.78) × autonomia (F12, B1) | Recusar recompensa imprevisível e exploração de emoção negativa. Aceitar lembrete escolhido e retomada sem punição | Posição do projeto |
| X13 | **Seguir convenção** (L08-R5, L04) × interface própria do problema | Convenção no comportamento; diferença no conteúdo e na estrutura da tarefa, quando houver ganho demonstrável | Prática |
| X14 | **Limite de contraste** (L10) × WCAG | Vale a norma. O livro está impreciso | Fato normativo `[EXT]` |
| X15 | **Persona e empatia** (L02) × estereótipo sem dados (L02-R4, L11) | Uma IA sem pesquisa produz suposição. Marcar assim e dizer o que mudaria a decisão | Interpretação |

## 4.6 O que é diferente para uma IA
As fontes foram escritas para pessoas. Cinco consequências são **interpretação** desta análise:
1. **Não vê o que fez.** "Escolha o que fica bom" (L10) precisa virar valor em conjunto fechado e contraste calculado, ou exame da imagem quando houver essa ferramenta.
2. **Não conhece os usuários.** Precisa separar o que foi informado, o que supôs e o que falta perguntar.
3. **Não mede uso.** Pode planejar teste; não pode relatar resultado de teste que não ocorreu.
4. **Já conhece os nomes dos padrões.** O ganho está na condição de uso, na exceção e na ordem das perguntas, e não na definição.
5. **Revisar a si mesma não aprova o trabalho.** Até especialistas treinados apontam muitos alarmes falsos e deixam passar problemas (L03-R13). A autorrevisão da IA produz suspeitas a testar.
