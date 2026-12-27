# 6. Recomendações para o desenvolvimento da Skill

São conclusões da pesquisa para orientar o Ciclo 2. **Não definem arquitetura.** Onde há mais de um caminho, as opções ficam abertas.

## 6.1 Recomendações sobre conteúdo
| # | Recomendação | Fundamento | Confiança |
|---|---|---|---|
| R1 | Começar por meta, pessoa e contexto. Não propor tela sem isso, mas permitir seguir com suposição **declarada** | K13; L02; L03-R1 | Alta |
| R2 | Colher cedo as variáveis que mais mudam decisões: frequência, experiência, reversibilidade, consequência, preferência formada, volume, ambiente e quem ganha | Mapa, 4.4 | Média: hipótese a testar |
| R3 | Escrever regra com condição e exceção. "Use X" sozinho não basta | L04; conflitos X01–X15 | Alta |
| R4 | Resolver os conflitos entre autores **dentro** da Skill, sem deixar ao modelo | Conselhos opostos lado a lado produzem resposta aleatória | Média: interpretação |
| R5 | Separar informado, suposto e a perguntar em toda saída | X15; L11-R1 | Alta |
| R6 | Aplicar o teste de autonomia sempre que a tela influenciar gasto, dado, tempo ou permanência | B1; F12; L06 | Alta como princípio; o teste não foi validado |
| R7 | Tratar inclusão como condição de cada etapa, com critérios da norma | L14; G2 | Alta |
| R8 | Tratar a autorrevisão da IA como suspeita, nunca como aprovação | L03-R13: 43% de alarmes falsos entre especialistas | Alta |
| R9 | Exigir ao menos duas alternativas quando a decisão for cara de reverter; dispensar no trivial | L03-R4 | Média |
| R10 | Trocar "fica bom" por valor em conjunto fechado e cálculo | L10; mapa 4.6 | Alta |
| R11 | Levar os números com a condição que os torna verdadeiros, ou não levar | X01, X09; L12 | Alta |
| R12 | Terminar com o que falta testar com pessoas e como | L15; L13 | Alta |

## 6.2 O que deixar de fora
- Definições que os modelos já conhecem, catálogos completos de padrões e biografia de conceitos.
- Listas de vieses como explicação automática de comportamento.
- Recompensa variável, progresso falso, urgência falsa, culpa ao recusar: só como itens de **auditoria**.
- Números sem base geral: 7±2, 3 cliques, 5 usuários acham 85%, perda pesa o dobro, 35 mil decisões.
- Trechos literais dos livros.
- Convenções de plataforma que mudam todo ano.

## 6.3 Recomendações sobre forma, para modelos menores
A pesquisa em livros não testou modelos. Tudo aqui é **hipótese** a verificar no Ciclo 2.
1. Perguntas com resposta observável em vez de adjetivos ("a ação principal se distingue das demais?" e não "é claro?").
2. Uma saída definida por etapa, para que o erro apareça cedo.
3. Exceções junto da regra, não em outro arquivo.
4. Poucos exemplos, incluindo um em que a resposta certa é **não aplicar** a regra. Avisar que são ilustrações, para não virarem lista fechada.
5. Profundidade proporcional ao pedido: ajustar um botão não pode exigir o processo inteiro (L03, p.192).

## 6.4 O motor de decisão é necessário?
**A pesquisa não permite decidir ainda.** O que se sabe:

| A favor | Contra |
|---|---|
| Várias regras dependem das mesmas poucas variáveis (mapa, 4.4) | L07 e L08 insistem que "depende"; regra rígida erra no caso novo |
| L15 já usa tabela situação → métrica; L04, condição → padrão | L13 afirma que projetar não é problema de otimização |
| Modelos menores tendem a ganhar com escolha explícita (hipótese) | Manter muitas ramificações custa contexto e cria contradição |

**Alternativas a comparar no Ciclo 2, da mais simples à mais complexa**
| Opção | Descrição | Risco |
|---|---|---|
| A | Procedimento curto com critérios, sem mecanismo próprio | Modelo menor pode decidir mal nos conflitos |
| B | Procedimento e tabelas "se… então… exceto…" para as poucas decisões recorrentes | Tabela lida como lei |
| C | Motor com pontuação ou árvore completa | Falsa precisão: nenhuma fonte fornece pesos |

A opção **C com pesos numéricos não tem apoio nas fontes**: qualquer peso seria inventado. Entre A e B, a escolha deve vir de teste.

## 6.5 Como saber se funcionou
Propostas para a validação do Ciclo 2:
1. Mesmos pedidos em três condições: sem Skill, só com o núcleo, com os componentes necessários.
2. Casos com finalidades diferentes: resolver, ensinar, informar, vender, prestar serviço. Incluir caso com conflito X e caso em que a resposta certa é recusar.
3. Avaliar decisão, não aparência: identificou suposições? tratou a exceção? respeitou autonomia? cobriu erro e estado vazio?
4. Avaliação às cegas e por mais de um avaliador (L15-R8), com o custo em tokens registrado.
5. Critério de parada definido antes, inclusive o resultado que faria **abandonar** um componente.
