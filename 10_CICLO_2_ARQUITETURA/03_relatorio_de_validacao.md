# 3. Relatório de validação

## 3.1 Método
- 15 pedidos de finalidades diferentes, em [casos.json](testes/casos.json). Critérios escritos **antes** de cada resposta. Os oito primeiros, também antes da Skill.
- Modelo testado: Claude Haiku 5.5. Condições: sem Skill, só núcleo, completa.
- Dois avaliadores (Claude Sonnet e Claude Opus), sem saber qual resposta usava a Skill.
- Duas medidas: critérios do projeto e **preferência livre**, sem os critérios, para reduzir a influência de quem escreveu a Skill.

## 3.2 Resultados
**Preferência cega: Skill completa contra sem Skill**
| Versão | Opus | Sonnet |
|---|---|---|
| Intermediária, 12 casos | 9 | não avaliada |
| Rodada 4, 15 casos | 14 | 12 |
| **Rodada 7, 15 casos** | **13** | **15** |

**Critérios específicos do caso, rodada 4 (avaliador Sonnet):** 87 de 90 com a Skill; 66 de 90 sem.

**Núcleo contra completa (versão intermediária, 12 casos, Opus):** completa 7, núcleo 5. A vantagem dos módulos é **pequena** nessa medida. Nos critérios, o módulo de ensino fez diferença clara: 9 de 9 contra 5 de 9.

**Seleção:** casos distintos leram módulos distintos. Falhas encontradas e corrigidas: painel de vendas sem módulo; curso para adultos com o módulo errado; código sem módulo em uma das vezes.

**Ativação automática no Claude Code:** com a descrição original, 0 de 3 pedidos de construir ou consertar; com a atual, 4 de 5. Nenhum acionamento em 3 pedidos fora do tema. O que não ativou pedia uma tela em um aplicativo inexistente.

**Custo médio por resposta no Haiku:** US$ 0,0031 com a Skill e US$ 0,0016 sem. Respostas um pouco menores (648 contra 739 palavras).

**Outro modelo:** Claude Sonnet em 2 casos, seguiu o procedimento. É só um indício.

## 3.3 Correções feitas a partir dos testes
Discordâncias inventadas; "muda se" repetido por hábito; resposta longa para pergunta curta; tela pouco descrita; falta de áudio para quem lê pouco; padrão inseguro em aparelho compartilhado; script não pedido; descrição que não ativava.

## 3.4 Limites
1. **Nenhuma pessoa avaliou** as respostas nem usou uma interface gerada.
2. **Gemini não foi testado.** Não há acesso por linha de comando neste computador.
3. Avaliadores e modelo testado são da mesma família, e os critérios têm o mesmo autor da Skill.
4. Uma resposta por caso em cada rodada. Resultados variam entre execuções. A rodada 3 não foi avaliada.
5. A linha de base das rodadas 4 e 7 é a mesma resposta da primeira execução.
6. Os casos serviram às correções; só N1 a N3 eram novos na rodada 4.
7. Depois da rodada 7 mudou uma linha (gatilho de ensino), testada em 3 repetições de um caso.
8. A opção de revisar interface existente, `visual` e `avaliacao` foram pouco ou nada exercitados.

## 3.5 Defeitos que permanecem
- Ainda aparecem afirmações sem apoio: cerca de 2 por resposta, contra 3 sem a Skill (rodada 4, Sonnet).
- As respostas podem soar densas e com jargão ("Muda se") para quem não é da área.
- Pouca orientação de implantação: etapas, prioridade e métrica.
- Pode omitir itens comuns, como parcelamento ou baixar PDF.
