# 5. Lacunas e limitações

## 5.1 Limites desta pesquisa
| Limite | Efeito |
|---|---|
| Nenhum livro foi lido palavra por palavra. Cada ficha declara o que foi lido | Pode haver contribuição útil em trecho não lido, sobretudo em L02 (desktop, celular e web), L04 (cerca de 45 padrões), L07 (casos), L14 (caps. 6, 7 e 9) |
| L03, L08 e L13 foram lidos por reconhecimento óptico | Números em tabela e figura podem ter erro de leitura |
| Livros não foram conferidos com os estudos que citam | "E" significa "o livro cita pesquisa", não "a pesquisa foi verificada" |
| Uma única análise, sem segundo revisor | Seleção e leitura das regras carregam o critério de quem analisou |
| Transcrições brutas ausentes | Citações dos vídeos não puderam ser reconferidas |
| Edições antigas de L03, L08 e L09 | Exemplos e parte dos termos estão datados |

## 5.2 Lacunas de conhecimento
A coluna "Verificação" indica a busca feita por palavra no texto dos livros, em português e inglês. Ausência da palavra é indício, não prova, de ausência do assunto.

| # | Lacuna | Verificação | Gravidade para a Skill | O que fazer |
|---|---|---|---|---|
| G1 | **Metacognição**, pedida no objetivo específico 1 | nenhuma ocorrência em nenhum livro; sem ficha própria no catálogo anterior | **Alta**: um objetivo sem fonte | Decidir com você: buscar fonte ou definir o que se espera (ver 5.4) |
| G2 | **Critérios normativos de acessibilidade** | L14 explica a WCAG 2.2, mas não substitui a norma | **Alta** | Consultar a WCAG 2.2 diretamente |
| G3 | **Interfaces com IA**: assistente, resposta gerada, incerteza, agente que age pela pessoa | "IA generativa" só em L14 (3 vezes); agentes: nenhuma ocorrência atual | **Alta** para produtos novos | Fonte recente |
| G4 | **Ensino e aprendizagem**: a Skill deve planejar interfaces que ensinam | quase nada em livro; A11 usa conhecimento externo | **Alta**: finalidade citada no objetivo 5 | Fonte de projeto instrucional |
| G5 | **Direito brasileiro**: LGPD, consumidor, acessibilidade | LGPD só em L11, para pesquisa | **Média/alta** no Brasil | Texto legal; validação jurídica |
| G6 | **Movimento e animação** | preferência por movimento reduzido: nenhuma ocorrência; L12 dá um prazo | Média | WCAG e documentação de plataforma |
| G7 | **Convenções atuais de plataforma** (iOS, Android, web) | L04 é de 2020 | Média; mudam rápido | Consultar na hora; não fixar na Skill |
| G8 | **Mudança de comportamento** sem manipulação | COM-B não aparece em nenhum livro; já estava na base anterior como externo | Média | COM-B, já localizado em `07_LACUNAS` |
| G9 | **Texto de interface** | regras espalhadas (L08, L12, L04); quase nada como método | Média | Fonte de redação para interface, ou testar antes se as regras atuais bastam |
| G10 | **Crianças, pessoas idosas e baixa escolaridade** | menções em vários livros, sem método próprio nas partes lidas | Média/alta conforme o produto | Pesquisar quando o público exigir |
| G11 | **Outras culturas e idiomas** | L02 e L14 mencionam | Baixa/média | Idem |
| G12 | **Venda e negócio** | só L06 e trechos; viés comercial | Média: vender é finalidade citada | Usar L08-R18, F6 e B1; medir com métrica de proteção |

## 5.3 Fontes adicionais recomendadas
| Prioridade | Fonte | Resolve | Por que é necessária |
|---|---|---|---|
| 1 | WCAG 2.2 (W3C) | G2, G6 | É a referência normativa. Sem ela a Skill citaria critério de segunda mão, e um dos livros já erra o limite de contraste |
| 1 | Fonte sobre metacognição, conforme decisão | G1 | Objetivo sem base |
| 1 | Fonte sobre projeto instrucional, com evidência | G4 | Uma das finalidades centrais |
| 2 | Diretrizes recentes de interação entre pessoas e IA | G3 | Tema ausente e em mudança |
| 2 | LGPD e Código de Defesa do Consumidor, texto oficial | G5 | Consentimento, cobrança e cancelamento |
| 2 | *The Design of Everyday Things*, edição de 2013 | L09 | Termo "significante" e revisão do modelo |
| 3 | Edições atuais de Krug e de *Design de Interação* | L03, L08 | Celular e contexto atual |

**Não são necessários agora:** mais livros de padrões visuais, de vieses ou de formação de hábito. O acervo já tem o suficiente, e o excesso aumentaria redundância.

## 5.4 Dúvidas para o usuário
1. **Metacognição** pode significar duas coisas: (a) ajudar **a pessoa** a perceber o que entendeu, planejar e corrigir-se, útil em produtos de ensino e decisão; (b) fazer **a IA** revisar as próprias suposições antes de concluir. A pesquisa sustenta (b) de forma indireta e quase nada em (a). Qual você tinha em mente, ou as duas?
2. A Skill será só para uso próprio ou será distribuída? Muda o cuidado com direitos autorais e a escolha do idioma.
3. Quais **modelos menores** estarão disponíveis para teste? Sem acesso a eles, a compatibilidade só poderá ser estimada.
