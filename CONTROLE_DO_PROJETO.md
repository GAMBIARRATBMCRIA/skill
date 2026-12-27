# Controle do projeto: HUMAN-CENTERED DESIGN INTELLIGENCE

Atualizado em 27/12/2026. **Leia este arquivo antes de continuar o projeto.**

| | |
|---|---|
| **Ciclo 1** (pesquisa, fases 1 a 5) | **CONCLUÍDO** |
| **Ciclo 2** (fases 6 a 10) | Versão **1.0.0 entregue**, validada no Claude Haiku. Falta testar no Gemini e em projetos reais |

## Onde está
| O quê | Arquivo |
|---|---|
| **A Skill** | [human-centered-design-intelligence/](human-centered-design-intelligence/README.md) |
| Pesquisa | [índice do Ciclo 1](09_CICLO_1_PESQUISA/00_indice.md) |
| Decisões do usuário e fontes externas | [01](10_CICLO_2_ARQUITETURA/01_decisoes_do_usuario_e_fontes_externas.md) |
| Arquitetura | [02](10_CICLO_2_ARQUITETURA/02_arquitetura.md) |
| Validação | [03](10_CICLO_2_ARQUITETURA/03_relatorio_de_validacao.md) |
| Repetir testes | [LEIA](10_CICLO_2_ARQUITETURA/testes/LEIA.md) |

## Fases do Ciclo 2
| Fase | Situação |
|---|---|
| 6. Arquitetura | concluída |
| 7. Desenvolvimento | concluída |
| 8. Otimização e compatibilidade | concluída para o Haiku; Gemini pendente |
| 9. Testes | 15 casos, dois avaliadores automáticos; sem pessoas |
| 10. Entrega | versão 1.0.0 |

## Decisões e justificativas
| # | Decisão | Por quê |
|---|---|---|
| D1–D8 | Ciclo 1: reaproveitar análises, ler localmente, *Hooked* só para auditoria, motor em aberto | registradas na pesquisa |
| D9 | Metacognição da IA no núcleo; a do usuário em módulo condicional | decisão do usuário |
| D10 | Núcleo e módulos escolhidos pelo risco dominante | processo diferente para cada situação |
| D11 | Sem motor numérico | nenhuma fonte fornece pesos |
| D12 | Livros primeiro; fonte externa só em lacuna | decisão do usuário |
| D13 | Produtos com IA fora da versão 1 | escopo limitado; sem fonte lida |
| D14 | Texto em português, descrição também em inglês | conferível pelo autor e ativável nos dois idiomas |

## Problemas e limitações
Ver a seção 3.4 e 3.5 do relatório de validação.

## Pendências
| # | Pendência | Quem |
|---|---|---|
| P1 | Testar no Gemini, com o roteiro pronto | usuário |
| P2 | Usar em 2 ou 3 projetos próprios e anotar onde erra | usuário |
| P3 | Escolher a licença antes de distribuir | usuário |
| P4 | Avaliação por pessoas | usuário, com apoio |

## Próximo passo
Corrigir a partir do uso real. Só acrescentar regra ou módulo quando um caso mostrar a falha.
