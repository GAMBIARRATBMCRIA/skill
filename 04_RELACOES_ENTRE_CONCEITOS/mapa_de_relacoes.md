# Mapa de relações entre conceitos

## 1. Estrutura causal

```mermaid
flowchart TD
  LIM["Limites humanos<br/>C03 atenção · C04 memória"] --> C05["C05 Sobrecarga"]
  C05 --> C02["C02 Heurísticas"]
  C31["C31 Experiência prévia"] -->|modera| C05
  C02 --> C08["C08 Suficiência"]
  C09["C09 Arquitetura de escolha"] --> C10["C10 Padrão"]
  C09 --> C11["C11 Ordem e destaque"]
  C09 --> C12["C12 Âncora"]
  C09 --> C13["C13 Enquadramento"]
  C02 -->|torna sensível a| C09
  C10 --> DEC["Decisão"]
  C11 --> DEC
  C12 --> DEC
  C13 --> DEC
  C14["C14 Perda"] --> DEC
  C16["C16 Dor de pagar"] --> DEC
  C20["C20 Afeto"] --> DEC
  C29["C29 Feedforward e feedback"] --> DEC
  DEC --> EXP["Experiência"]
  C26["C26 Expectativa"] --> EXP
  EXP --> C23["C23 Memória pico-fim"]
  C23 --> RET["Retorno"]
  C18["C18 Hábito e compromisso"] --> RET
  C40["C40 Padrões sombrios"] -.->|exploram| C09
  C40 -.->|exploram| C14
  C39["C39 Pesquisa enviesada"] -.->|distorce a leitura de| EXP
```

As setas resumem o modelo **implícito do autor**, organizado por mim. Não são todas relações causais demonstradas; ver os graus.

## 2. Relações principais

| Relação | Tipo | Consequência para projeto |
|---|---|---|
| C03 → C33 | Fundamento | Informação só conta se vista no ponto de uso |
| C04 → M09 | Problema e solução | Externalizar a memória |
| C05 ↔ C31 | Moderação | A mesma tela sobrecarrega um e atrasa outro |
| C07 ↔ C08 | Complementares | Poucas opções boas e bem ordenadas atendem quem para cedo |
| C10 ↔ C14 | Causa parcial | Mudar parece perda; reversibilidade reduz a barreira |
| C12 ↔ C11 | Confundidos pelo autor | Ordem de avaliações ≠ âncora numérica |
| C13 ↔ C39 | Mesmo mecanismo, outro alvo | A redação enviesa também o pesquisador |
| C16 ↔ C29 | Tensão | Pagar sem esforço exige mais confirmação |
| C17 ↔ C18 ↔ C24 | Frequentemente fundidos | Separar gasto irrecuperável, meta, hábito e recompensa |
| C19 ↔ C39 | Conflito | Recompensa atrai resposta e pode comprar elogio |
| C21 ↔ C26 | Sequência | Halo eleva a expectativa e amplia a decepção |
| C28 ↔ C07 | Tensão | Participar agrada até virar trabalho |
| C34 ↔ C40 | Mesmo instrumento | Atrito protege ou aprisiona conforme a direção |

**Mesmo fenômeno, nomes diferentes:** default/opção padrão/pré-seleção; paralisia por análise/paralisia decisória/paradoxo da escolha; padrões sombrios/obscuros/designs impostores (o último é mais estreito); atrito/fricção.

## 3. Recorrência

Contagem de vídeos em que há fonte direta no catálogo. **Repetição mostra interesse do autor, não validade.**

| Faixa | Conceitos |
|---|---|
| 7 ou mais vídeos | C29 feedback; C30 affordance; C33 visibilidade; C34 atrito; C26 expectativa |
| 4 a 5 | C04 memória; C11 ordem; C36 diversidade; C40 padrões sombrios; C41 jornada |
| 2 a 3 | C01, C03, C05, C07, C09, C13, C15, C19, C21, C22, C25, C27, C28, C31, C37, C38, C39 |
| 1 vídeo | C02, C06, C08, C10, C12, C14, C20, C23, C24, C32, C35, C43 |
| Só no livro | C16, C17, C18, C42 |

**Leitura:** nos vídeos disponíveis, o autor é sobretudo um observador de **usabilidade e serviço**. Os vieses que dão identidade ao canal dependem quase só de V001, V021 e do livro. Isso reflete a amostra transcrita, não necessariamente o canal.

## 4. Tensões e contradições

| Cód. | Tensão | Onde | Leitura proposta |
|---|---|---|---|
| T01 | Vieses "não são ferramentas" × listas de como projetar com eles | L p.15–16 × L p.30, 43, 55, 68, 85, 101, 124, 139 | Contradição real. Tratar viés como **risco a diagnosticar** e usar o checklist só após o teste ético |
| T02 | Ética como exigência × táticas de culpa e saída difícil mostradas como persuasão eficaz | V001 6:29, V006 1:30 × L p.40–41 | Contradição com a lista do próprio autor [L p.142]. O livro reconhece que o fluxo da Adobe pode gerar estresse. Não aproveitar essas táticas |
| T03 | Cashless leva a dívida × remova a dor de pagar | L p.51 × p.54–55 | Reduzir esforço sem reduzir consciência |
| T04 | Recompensa por avaliação criticada × aceita | V006 12:00 × V014 8:57, V016 12:32 | Diferença de condição: recompensar participação, longe do avaliado, sem depender da nota. No próprio V016 há divergência |
| T05 | Reduza opções × não trate todos como iniciantes; exceções | V001 8:58, L p.124 × V001 8:28, 12:28, L p.120 | Compatíveis se a redução for adaptada à preferência e à experiência |
| T06 | Totem elogiado × criticado | V003 × V001, V012, V020, L p.107–109 | Depende da tarefa: item conhecido × exploração, repetição e fila |
| T07 | Cardápio digital ruim × tablet bom | V011, V017, V018 × V005 | A variável não é digital ou papel: é aparelho próprio, visão geral, imagem e acesso |
| T08 | Sem fotos sinaliza sofisticação × fotos ajudam a escolher | V016 19:33 × V017, V018 | Hipótese de posicionamento × necessidade de informação. Testar por segmento |
| T09 | Tudo é intencional × falhas por descuido | V007 2:59 × V008, V010 | Intenção não deve ser presumida; o autor às vezes atribui má-fé sem prova (V005, V012) |
| T10 | Critica publicidade não declarada × série patrocinada | V009 7:30–8:00 | Não é contradição estrita: ele diz declarar o patrocínio. Exemplos com o produto patrocinado têm interesse comercial |

## 5. Mudança de posição do autor

- **Observável:** o livro (2022) alterna crítica ética e táticas de persuasão. A aula V001, que cita o livro e portanto é posterior, dá mais peso a contexto, feedforward, diferenças de experiência e benefício mútuo.
- **Não demonstrável:** que tenha havido mudança de convicção. A data dos vídeos não foi registrada, e o formato (livro × aula introdutória) explica parte da diferença.
- **Mantido:** a culpa é do design, não da pessoa; a decisão depende do ambiente.

## 6. Aprofundamentos ao longo da série
(ordem real: V020 → V002)

1. **Memória:** da vitrine de onde não se pede (V019) ao conceito nomeado (V018) e à solução da lista temporária (V017).
2. **Pesquisa:** pressão social e pergunta indireta (V016), depois ordem da identificação (V014), depois crítica à recompensa (V006).
3. **Expectativa:** fotos enganosas (V017), capa do Ibis (V014), marca × realidade (V012), nome do serviço (V009).
4. **Informação visível:** cardápio (V018), ônibus (V010), exposição (V006), totem × vitrine (V003).

## 7. Conceitos isolados
C43 biomimética, C27 ociosidade (só mencionada em V015), C24 reforço, C23 pico-fim e C12 em vídeo. São pontos de entrada para os vídeos ainda não transcritos.

## 8. Fundamentos centrais

1. **Capacidade limitada** (C03, C04, C05).
2. **Contexto molda a escolha** (C09–C13).
3. **Clareza de ação e estado** (C29, C30, C33).
4. **Valor é relativo a uma referência** (C12, C13, C14, C26).
5. **Afeto e memória pesam na avaliação** (C20, C21, C23).
6. **Experiência e corpo variam** (C31, C36).
7. **Influência traz responsabilidade** (C40, C42).
