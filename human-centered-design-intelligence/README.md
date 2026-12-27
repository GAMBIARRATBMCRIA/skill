# Human-Centered Design Intelligence

Skill que ajuda uma IA a **planejar e revisar interfaces** conforme as pessoas, o contexto e o objetivo. Ela não ensina o que é um botão: faz a IA descobrir o que muda a decisão, contestar o que atrapalha, ler só o conhecimento necessário e decidir.

**Versão 1.0.0.** Escrita em português; responde no idioma de quem pede.

## Instalar
Copie a pasta `human-centered-design-intelligence` inteira, sem mudar o nome.

| Ferramenta | Onde colocar | Situação |
|---|---|---|
| Claude Code | `.claude/skills/` no projeto, ou `~/.claude/skills/` para todos | testado no projeto |
| Gemini CLI | `.gemini/skills/` ou `.agents/skills/` no projeto; `~/.gemini/skills/` para todos | conforme a documentação oficial; não testado |
| Outra ferramenta com o formato aberto *Agent Skills* | veja a pasta que ela usa | não testado |
| Ferramenta sem suporte a skills | cole o conteúdo de `SKILL.md` nas instruções do sistema | testado: funciona sem os módulos |

Python 3 só é necessário para o calculador de contraste.

## Usar
Peça normalmente: *"Planeje a tela de agendamento de uma clínica"*, *"O que melhorar neste formulário?"*, *"Escreva o HTML do login"*. Se ela não ativar, cite o nome da skill.

Ajuda muito dizer quem usa, com que frequência, em que situação e o que acontece quando dá errado. O que faltar aparece como **"Supus que"**: corrija ali e peça de novo.

## Como funciona
1. Dimensiona: ajuste, decisão, tela, produto ou revisão.
2. Separa o informado do suposto.
3. Contesta o que prejudica quem usa.
4. Acha o risco dominante e lê de 1 a 3 módulos.
5. Decide, revisa a si mesma e entrega.

| Módulo | Para |
|---|---|
| `uso-repetido` | trabalho diário e volume |
| `formularios-e-erros` | preencher, enviar, pagar |
| `organizacao-e-busca` | navegação, nomes, busca |
| `escolha-e-autonomia` | venda, planos, consentimento, cancelamento |
| `aprendizagem-e-metacognicao` | ensinar; quando pedir reflexão e quando não |
| `informar-e-alertar` | avisos, painéis, risco, saúde |
| `publicos-e-condicoes` | criança, idoso, pouca leitura, aparelho emprestado |
| `visual`, `acessibilidade`, `avaliacao` | aparência, código e teste com pessoas |

## O que ela não faz
- Não substitui teste com pessoas nem declara algo acessível ou aprovado.
- Não dá parecer jurídico, médico ou de segurança.
- Não cobre nesta versão: produtos com IA conversacional, jogos, realidade virtual, carro e relógio, tradução cultural, convenções atuais de cada plataforma.
- Recusa técnicas de engano e pressão.

## Adaptar
Regras de marca ou de setor ficam **no seu projeto**, não aqui. Para criar um módulo, escreva condição, decisão e exceção, e acrescente uma linha na tabela do passo 4 de `SKILL.md`. Só crie se um teste mostrar que a IA erra sem ele.

A origem de cada parte está em [FONTES.md](FONTES.md). A licença ainda precisa ser definida pelo autor antes da distribuição.
