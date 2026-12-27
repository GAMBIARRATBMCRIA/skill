# 1. Decisões do usuário e fontes externas

## 1.1 Decisões recebidas em 27/12/2026
| # | Decisão | Consequência no projeto |
|---|---|---|
| U1 | Metacognição **do usuário**: conhecimento especializado, só quando o contexto justificar | Fica em módulo, com condição de uso e de não uso |
| U2 | Autorregulação **da IA**: mecanismo transversal | Fica no núcleo, em toda tarefa |
| U3 | Skill distribuível; validação inicial em projetos próprios | Nada no conteúdo depende deste computador, de ferramenta ou de preferência pessoal |
| U4 | Independente de modelo, projeto e segmento; modular; documentada; adaptável | Formato aberto, módulos com gatilho, guia de instalação |
| U5 | A primeira versão não tenta atender a tudo | Fora de escopo declarado |
| U6 | Testar com Gemini, Claude Haiku e outros | Haiku testado aqui; kit de teste para os demais |
| U7 | Pesquisa externa autorizada, sem depender dela; **livros têm prioridade** | Fonte externa só preenche lacuna |
| U8 | Não ser enciclopédia: **selecionar** o conhecimento e convertê-lo em decisão; processos diferentes para situações diferentes | É o requisito central da arquitetura |

A resposta também foi entendida como autorização para iniciar o Ciclo 2, pedida na mensagem anterior.

## 1.2 Fontes externas consultadas
| Fonte | O que foi lido | Uso |
|---|---|---|
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/), W3C | texto de 27 critérios | módulo de acessibilidade. Confirma o erro de *Refactoring UI* sobre texto grande |
| [Organizing Instruction and Study](https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf), IES, 2007 | tabela de recomendações e graus de evidência | módulo de aprendizagem |
| [Metacognition and Self-regulated Learning](https://dera.ioe.ac.uk/id/eprint/31617/), EEF, 1ª edição, 2018 | resumo e trechos sobre carga, desafio e julgamento | metacognição do usuário. Existe 2ª edição, de 2025, que não foi possível abrir |
| [Agent Skills, especificação](https://agentskills.io/specification) e [boas práticas](https://agentskills.io/skill-creation/best-practices) | documentos inteiros ou em grande parte | formato, limites de tamanho |
| [Gemini CLI, Skills](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md) | documento inteiro | confirma que o Gemini CLI adota o mesmo formato |

**Limite importante:** as duas fontes de ensino tratam de escola, crianças e adolescentes. Aplicá-las a interface e a adultos é transposição, marcada como tal na Skill.

**Não aproveitado:** as diretrizes da Microsoft para interação com IA. O documento original não abriu, e produtos com IA ficaram fora da primeira versão.
