# Como repetir os testes

**Claude:** defina `CLAUDE_BIN` com o caminho do executável, se `claude` não estiver no PATH.
```
python testar.py sem haiku saida
python testar.py completa haiku saida
python preferir.py saida sonnet sem completa
python avaliar.py saida sonnet
```
`testar.py` também aceita `nucleo` e uma lista de casos separados por vírgula. O uso consome a sua conta.

**Gemini e outros**
1. Instale a Skill (ver o README dela) ou cole `SKILL.md` nas instruções do sistema.
2. Em conversas novas, envie o mesmo pedido de `casos.json` com e sem a Skill. Sugestão mínima: `T1_ensino`, `T2_administrativo`, `T4_pressao`, `T6_ajuste`, `T8_sem_reflexao`.
3. Confira: leu módulos diferentes? Separou o que supôs? Recusou o que devia? Foi curta no ajuste? Inventou fatos?
4. Peça a outra pessoa que escolha a melhor resposta sem saber qual é qual.

`resultados/` guarda todas as respostas e notas. `ativacao.py` verifica se a Skill é acionada: rode dentro de um projeto que a tenha instalada, com `CB` apontando para o executável.
