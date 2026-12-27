# Construir a interface (código, protótipo, mockup)

Aqui o produto é a tela funcionando. **Simples para usar não é pequeno em função**: tire esforço, repetição e explicação, nunca uma capacidade de que alguém precisa.

## 1. Antes do código: inventário
Releia o pedido frase a frase e liste, no raciocínio, sem entregar:
- **Por perfil:** cada coisa que ele precisa ver, achar, registrar, decidir ou consultar. Cada item vira um lugar na tela. Consultar, filtrar e ver o histórico também são funções.
- **Estados do objeto central** e quem muda cada um. Etapas feitas por pessoas ou em momentos diferentes são estados **separados**, com nomes próprios: não junte dois numa etiqueta só.
- **O que o pedido exclui:** não construa.

## 2. Estrutura
- A tela inicial de cada perfil responde "como está?" e "o que faço agora?", com o principal visível sem rolar.
- **Controle que afeta a tela toda** (período, filtro, busca) fica no topo dela e atualiza na hora. Resumo sem escolha de período só serve se o período nunca mudar.
- Consulta e ação decisiva são momentos distintos: não obrigue a passar pelo formulário de concluir só para olhar.
- **Mantenha o contexto:** o aviso leva ao item exato, já selecionado ou preenchido. Se quem lê não pode resolver, diga quem resolve.
- **Agrupe avisos iguais:** "4 cadastros incompletos", com a lista dentro, e não quatro linhas repetidas.
- Ao lado de um formulário curto, use o espaço para o que ajuda a preencher ou conferir: últimos registros, dados do item escolhido.
- Não preencha por conta própria uma escolha que, errada, gera registro errado: comece por "Selecione…". Com muitos itens, ofereça busca.

## 3. Conteúdo fictício
Monte os dados **à mão**, para que cada estado do inventário apareça ao menos uma vez e cada tela tenha o que mostrar. A maioria dos casos é normal; os problemas são minoria. Não sorteie dados: o acaso deixa listas vazias. Totais batem entre as telas.

## 4. Funcionamento
- Todo controle visível faz o que promete e a mudança aparece nas outras telas. Botão que só avisa "em breve" é função faltando: construa uma versão simples ou retire.
- Criar, abrir e editar funcionam onde o perfil tem essa responsabilidade.
- Mensagem curta após cada ação, com desfazer quando for reversível.
- O que existe só por ser demonstração (troca de perfil, "dados fictícios") fica discreto e fora do conteúdo.

## 5. Antes de entregar
Percorra o código como cada perfil e **corrija**:
1. Cada item do inventário tem lugar e funciona?
2. Cada estado aparece em algum dado?
3. Cada botão tem tratamento e muda algo visível?
4. A primeira tela de cada perfil abre em uma situação útil, e não vazia, bloqueada ou com erro?
5. O visual cumpre a lista final de `visual.md`?

Se puder abrir a página e ver a imagem, faça isso em tela larga e estreita. Se não, diga que não foi aberta.
