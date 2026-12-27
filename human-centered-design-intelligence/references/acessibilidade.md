# Acessibilidade: critérios verificáveis

Base: WCAG 2.2, níveis A e AA. **Seleção** para interface comum, não a norma inteira. Cumprir não garante inclusão, e só teste com pessoas mostra isso. Nunca declare conformidade: diga o que verificou e o que falta.

| Verifique | Critério | Nº |
|---|---|---|
| Texto | contraste 4,5:1; grande (18 pt ou 14 pt negrito) 3:1 | 1.4.3 |
| Controle, ícone, estado | 3:1 com a cor ao lado | 1.4.11 |
| Cor | nunca é o único sinal | 1.4.1 |
| Ampliar | texto a 200% sem perda; 320 px de largura sem rolagem em dois sentidos | 1.4.4, 1.4.10 |
| Teclado | tudo funciona; nada prende o foco | 2.1.1, 2.1.2 |
| Foco | visível e não totalmente coberto por barra fixa | 2.4.7, 2.4.11 |
| Alvo | mínimo 24×24 px ou espaço equivalente. Em toque, prefira maior | 2.5.8 |
| Arrastar | existe alternativa sem arrastar | 2.5.7 |
| Tempo limite | desligar, ajustar ou estender, salvo exceções | 2.2.1 |
| Movimento automático com mais de 5 s | pausar, parar ou esconder | 2.2.2 |
| Piscar | no máximo 3 vezes por segundo | 2.3.1 |
| Campos | rótulo visível; finalidade identificável (preenchimento automático) | 3.3.2, 1.3.5 |
| Erro | identificado em texto, com sugestão de correção | 3.3.1, 3.3.3 |
| Compromisso legal, financeiro ou dado | reversível, conferido **ou** confirmado | 3.3.4 |
| Já informado no mesmo processo | não pedir de novo | 3.3.7 |
| Entrar | sem depender de memorizar ou resolver enigma; permitir colar e gerenciador de senha | 3.3.8 |
| Ajuda | no mesmo lugar em todas as páginas | 3.2.6 |
| Componentes | nome, papel e estado legíveis por programa | 4.1.2 |
| Mensagens de estado | anunciadas sem mover o foco | 4.1.3 |

**No código:** elemento nativo antes de componente refeito; títulos em ordem lógica; ordem do código igual à leitura; `label` ligado ao campo; imagem com significado diz **para que está ali**, e a decorativa fica com `alt=""`; respeite `prefers-reduced-motion`. Em login, a caixa é "Continuar conectado neste aparelho", **desmarcada**: quem não mexe em nada fica protegido. Sem script, use a validação do navegador (`required`), sem `novalidate`.

**Percorra você mesmo:** só com teclado, do início ao fim da tarefa. Leitor de tela: se não puder usar, diga que não foi verificado.

**Ferramenta automática** acha parte dos problemas e não julga se o texto faz sentido. **Não recomende** camada pronta (*overlay*) como solução: corrija a origem.
