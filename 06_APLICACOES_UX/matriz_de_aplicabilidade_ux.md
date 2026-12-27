# Matriz de aplicabilidade ao UX

As soluções partem do que o autor apresenta. O que acrescentei leva `[EXT]`; **os testes são todos propostos por mim**. Evidência de laboratório não garante efeito no seu produto: por isso cada aplicação termina com um teste.

## Visão rápida

| Cód. | Área | Problema humano | Mecanismo | Solução | Métrica principal | Confiança |
|---|---|---|---|---|---|---|
| A01 | Arquitetura da informação | Sabe a meta, não a categoria interna | C05, C07 | Entrada por meta + catálogo completo | Primeiro clique correto | Média |
| A02 | Hierarquia visual | Atenção na tarefa ignora o resto | C03, C11 | Aviso no ponto da ação; nada sobre o botão | Percepção do aviso | Alta |
| A03 | Formulários e cadastro | Redigitar e lembrar | C04, C34 | Reaproveitar dados, salvar, explicar | Conclusão sem erro | Alta |
| A04 | Onboarding | Decidir antes de entender | C31, C32 | Primeira tarefa real | Tarefa concluída sozinho | Média |
| A05 | Fluxos de navegação | Contexto muda e o caminho some | C04, C29 | Preservar estado e saída | Retomada com sucesso | Alta |
| A06 | Tomada de decisão | Preferência incerta entre opções complexas | C07, C10 | Comparador com critério e padrão explicado | Qualidade da escolha | Média |
| A07 | Apresentação de informações | Número isolado engana | C12, C13, C20 | Dois lados, frequência e total | Compreensão | Média/alta |
| A08 | Feedback e reconhecimento | Não sabe se deu certo | C29 | Estado verdadeiro, específico e acionável | Ações repetidas | Alta |
| A09 | Gamificação | Difícil sustentar esforço | C18, C24 | Progresso por competência | Desempenho sem recompensa | Média |
| A10 | Retenção e hábitos | Intenção não vira rotina | C18, C17 | Gatilho escolhido, retomada sem punição | Uso com valor | Média/baixa |
| A11 | Aprendizagem digital | Parecer saber ≠ saber | C04, C31 | Exemplo, prática e ajuda que diminui | Teste após dias | Média |
| A12 | Experiências adaptativas | Uma tela não serve a todos | C31, C35 | Adaptação explicada e reversível | Acerto e correções | Baixa/média |
| A13 | Familiaridade tecnológica | Medo de errar e canal único | C36, C30, C29 | Alternativa equivalente, desfazer, texto claro | Conclusão por grupo | Média |

## Aplicações detalhadas

### A01 Arquitetura da informação: entrada por meta
1. **Problema:** a pessoa sabe o que quer resolver, mas o menu reflete departamentos ou produtos.
2. **Mecanismo:** traduzir meta em categoria exige esforço (C05); preferência incerta agrava a escolha (C07).
3. **Solução:** 4 a 6 entradas com verbos da pessoa ("Quero trocar", "Comi algo rápido e barato"), geradas de buscas e atendimento. Manter busca e "ver tudo". Um item pode aparecer em mais de uma meta.
4. **Por que pode funcionar:** troca comparação de categorias por reconhecimento. O autor propõe agrupar por meta (V001 8:58).
5. **Riscos:** metas mal definidas escondem itens; especialistas perdem velocidade. O número 4–6 é ponto de partida, não lei.
6. **Teste:** *tree test* comparando as estruturas, com 8–10 tarefas; medir sucesso, primeiro clique e tempo, separados por experiência.

### A02 Hierarquia visual: aviso no caminho da tarefa
1. **Problema:** avisos existem, mas não são vistos; chat e cookies cobrem a ação (V008).
2. **Mecanismo:** atenção seletiva (C03); posição e destaque (C11).
3. **Solução:** colocar restrição ao lado do controle afetado ("Café não incluído" sob a foto e junto do preço). Reservar área livre para o botão principal; widgets recolhem em telas pequenas.
4. **Por que pode funcionar:** a informação entra no foco já ativo, em vez de competir com ele.
5. **Riscos:** muitos avisos se anulam. Destaque também pode manipular: mostrar com igual clareza o que limita a oferta.
6. **Teste:** após a tarefa, perguntar o que está incluído (sem consultar). Automatizar checagem de sobreposição em larguras de 320 a 430 px.

### A03 Formulários e cadastro: não pedir de novo
1. **Problema:** redigitar 10–15 min de dados já enviados (V003); depender de SMS em aparelho ausente (V005).
2. **Mecanismo:** memória de trabalho (C04) e atrito (C34).
3. **Solução:** preencher com o que já existe e pedir só confirmação; salvar cada etapa; dizer por que o dado é pedido; oferecer segundo método de recuperação; custos antes dos dados de pagamento. Referências normativas `[EXT]`: entrada redundante e autenticação acessível na [WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/).
4. **Por que pode funcionar:** remove trabalho sem valor e preserva a decisão.
5. **Riscos:** dado antigo aceito sem leitura; privacidade; formulário em etapas pode ser mais lento. Consentimento nunca vem marcado.
6. **Teste:** A/B com conclusão, tempo **e taxa de dado incorreto**; simular perda do celular e queda de rede.

### A04 Onboarding: primeira tarefa real
1. **Problema:** o novato recebe configurações e um tour antes de ter contexto para decidir.
2. **Mecanismo:** falta de padrões mentais (C31); revelação gradual (C32).
3. **Solução:** uma pergunta de meta, uma tarefa com exemplo editável e dica acionada pelo próprio passo. "Já conheço" pula tudo. Configurações ganham padrão reversível.
4. **Por que pode funcionar:** a explicação chega quando pode ser usada.
5. **Riscos:** exemplo pronto pode esconder que a pessoa não aprendeu; ajuda fixa irrita quem já sabe.
6. **Teste:** no dia seguinte, pedir a mesma tarefa sem ajuda. Comparar por experiência prévia. Não usar "tour concluído" como sucesso.

### A05 Fluxos de navegação: estado que sobrevive
1. **Problema:** rota some sem internet (V010); a escolha precisa ser decorada até o balcão (V018, V019).
2. **Mecanismo:** memória externa (C04); estado visível (C29).
3. **Solução:** guardar o último estado útil com horário ("Rota salva às 14:02, sem conexão"); lista temporária que acompanha a pessoa; voltar mantém filtros; em pedido repetido, "duplicar".
4. **Por que pode funcionar:** a interface guarda o que a pessoa teria de lembrar.
5. **Riscos:** estado antigo pode parecer atual; aparelho compartilhado expõe dados.
6. **Teste:** interromper a tarefa por 5 min e em modo avião; medir retomada, itens perdidos e se a pessoa percebe que o dado está desatualizado.

### A06 Tomada de decisão: comparador com critério
1. **Problema:** opções parecidas, atributos difíceis e pouca clareza do que importa.
2. **Mecanismo:** condições da sobrecarga de escolha (C07); efeito do padrão (C10).
3. **Solução:** seguir M14: perguntar 1–2 critérios, mostrar três candidatas com diferenças reais e o motivo ("menor custo total para 2 usuários"), mais "ver todas". Se houver sugestão paga, dizer.
4. **Por que pode funcionar:** reduz a dificuldade da comparação, e não apenas a quantidade.
5. **Riscos:** o critério pode favorecer margem; o padrão pesa muito. Não cortar opções para quem já decidiu.
6. **Teste:** A/B medindo adequação ao critério declarado, trocas, devoluções e arrependimento após 7–14 dias, além da conversão.

### A07 Apresentação de informações: quadro completo
1. **Problema:** "91% sem gordura" ou parcela apresentada como preço levam a conclusões erradas.
2. **Mecanismo:** enquadramento (C13), âncora (C12), afeto (C20).
3. **Solução:** mostrar as duas faces ("9 g de gordura em 100 g; 91% sem gordura"), total antes da parcela, risco em frequência com denominador fixo ("3 em cada 100") e comparação pertinente.
4. **Por que pode funcionar:** limita a dependência de uma única formulação.
5. **Riscos:** mais texto; frequência pode elevar demais a percepção de risco. Para decisões de saúde, validar com especialistas.
6. **Teste:** compreensão, não preferência: "quanto pagará ao todo?", "de 100 pessoas, quantas…?".

### A08 Feedback e reconhecimento: estado verdadeiro
1. **Problema:** maquininha sem valor (V017), painel "pronto" falso (V012), alarme sem identificação (V017).
2. **Mecanismo:** feedforward e feedback (C29).
3. **Solução:** antes: "Pagar R$ 12,00"; durante: "Enviando"; depois: "Pago às 10:32, comprovante"; se falhar: o que houve, se cobrou e o que fazer. Estado vem do evento real. Elogio só com informação ("Você corrigiu os 3 erros").
4. **Por que pode funcionar:** a pessoa compara intenção e resultado e corrige a tempo.
5. **Riscos:** excesso de notificações; prometer prazo que não se cumpre.
6. **Teste:** injetar lentidão e falha; medir toques repetidos, contatos ao suporte e resposta a "foi cobrado?".

### A09 Gamificação: progresso por competência
1. **Problema:** esforço agora, benefício distante.
2. **Mecanismo:** meta curta e retorno (C18, C24); recompensa esperada pode reduzir a motivação própria.
3. **Solução:** marcos que descrevem uma capacidade ("resolve frações sem ajuda"), escolha de ritmo, sem ranking por padrão. Sequência com pausas.
4. **Por que pode funcionar:** o ganho médio é pequeno a moderado, e o marco informa domínio.
5. **Riscos:** otimizar pontos, comparar pessoas desiguais, ansiedade.
6. **Teste:** A/B de 4 semanas ou mais; desempenho e continuidade **depois** de retirar pontos; observar os piores desempenhos.

### A10 Retenção e hábitos: retorno por valor
1. **Problema:** a pessoa quer continuar, mas esquece ou se culpa ao falhar.
2. **Mecanismo:** repetição em contexto estável (C18); custo afundado como risco (C17).
3. **Solução:** ela escolhe momento e canal ("depois do café"); ao voltar, a tela oferece retomar de onde parou, sem contagem de perda. Cancelar e exportar em poucos passos.
4. **Por que pode funcionar:** associa a ação a uma situação já existente. Evita retenção por medo.
5. **Riscos:** frequência alta pode ser dependência ou ineficiência; formação de hábito varia muito entre pessoas.
6. **Teste:** coorte de 8 a 12 semanas; meta alcançada por uso, cancelamento e reclamações; grupo sem lembrete.

### A11 Aprendizagem digital: da ajuda à autonomia
1. **Problema:** assistir e reconhecer dá sensação de domínio.
2. **Mecanismo:** memória limitada (C04); novatos e especialistas precisam de ajuda diferente (C31). O autor não trata de aprendizagem de forma direta.
3. **Solução** `[EXT]`**:** exemplo resolvido, depois exemplo parcial, depois problema; perguntas para recuperar da memória e revisão espaçada; pular por teste de nível.
4. **Por que pode funcionar:** a ajuda diminui conforme a competência cresce.
5. **Riscos:** retirar cedo frustra; parte dos resultados depende da disciplina.
6. **Teste:** pré-teste, pós-teste e teste após 1–2 semanas com problemas novos. Satisfação é secundária.

### A12 Experiências adaptativas: mudança com controle
1. **Problema:** novato precisa de guia, especialista de velocidade.
2. **Mecanismo:** moderação pela experiência (C31); filtragem (C35).
3. **Solução:** começar por oferta, não por mudança silenciosa: "Você usa isto com frequência. Fixar atalho?". Explicar o motivo, desfazer e desligar. Posição de comandos essenciais não muda.
4. **Por que pode funcionar:** diminui esforço sem quebrar o modelo mental.
5. **Riscos:** inferência errada, bolha, uso de dado sensível, perda de previsibilidade.
6. **Teste:** comparar fixa × sugerida × automática; medir tempo, erro, reversões e sensação de controle, com análise por perfil.

### A13 Diferentes níveis de familiaridade tecnológica
1. **Problema:** pai do autor deixa o restaurante por não usar QR (V017); medo de errar e ser observado no caixa eletrônico (L p.106–107).
2. **Mecanismo:** convenções desconhecidas (C30), incerteza do resultado (C29), exclusão pelo canal (C36). A autoeficácia está associada a maior [intenção de uso entre idosos](https://devpsy.bnu.edu.cn/CN/Y2025/V41/I6/799) `[EXT]`.
3. **Solução:** alternativa equivalente visível desde o início (papel, atendente, telefone); ícone com texto; um passo por tela em tarefa rara; revisão antes de confirmar; desfazer; sem limite de tempo curto; ajuda no mesmo lugar.
4. **Por que pode funcionar:** reduz a consequência do erro e não exige aprender um código novo para receber o serviço.
5. **Riscos:** "modo idoso" estigmatiza, e idade não mede habilidade: na pesquisa relatada pelo autor, jovens também receavam errar. Alternativa pior que a digital não é equivalente.
6. **Teste:** recrutar por habilidade observada, incluindo baixo letramento e deficiência; medir conclusão sem ajuda, erros recuperados e desistência **por grupo**, não só na média.

## Regras comuns de teste
- Definir antes: hipótese, métrica principal, menor efeito que importa, amostra e regra de parada.
- Toda métrica de negócio leva uma **métrica de proteção**: arrependimento, erro, reclamação, cancelamento difícil, desigualdade entre grupos.
- Teste com 5 a 8 pessoas encontra problemas; **não** estima efeito.
- Resultado inicial pode ser novidade: repetir a medida depois de semanas.
- Se a variante só ganha quando a pessoa entende menos, ela perdeu.
