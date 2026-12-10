"""Conteúdo completo das 20 páginas do guia 'AI FDE em 20 Páginas' em Português (PT-BR)."""

PAGES = [
    {
        "num": 1,
        "title": "no roteiro de três semanas",
        "part": "PARTE 1 • FUNDAMENTOS & ROTEIRO",
        "sections": [
            {
                "heading": "Comece com um resultado útil",
                "bullets": [
                    "Construa a UnderCover, a plataforma fictícia de sinistros de seguro-viagem do curso, usando exemplos sintéticos.",
                    "Acompanhe um sinistro desde a recepção, verificações de apólice, recomendações até a revisão humana.",
                    "Defina sucesso como uma assistência precisa e rastreável que reduz a carga de trabalho do analista.",
                ],
            },
            {
                "heading": "Semana 1: Pense como um engenheiro",
                "bullets": [
                    "Configure as ferramentas de desenvolvimento; inspecione requisições ao modelo, respostas, tokens e custos.",
                    "Construa um pequeno loop de ferramentas e compare-o com um fluxo de trabalho fixo.",
                    "Entregue um piloto funcional de sinistros com entradas tipadas e testes básicos.",
                ],
            },
            {
                "heading": "Semana 2: Pense como um arquiteto",
                "bullets": [
                    "Meça os erros em casos retidos de teste antes de adicionar recuperação de informações ou mais agentes.",
                    "Projete evidências, estado, aprovações e recuperação de falhas em torno da jornada real de sinistros.",
                    "Justifique cada componente extra com uma melhoria mensurável ou um requisito operacional.",
                ],
            },
            {
                "heading": "Semana 3: Trabalhe como um FDE",
                "bullets": [
                    "Integre identidade, sistemas do cliente e implantação ao fluxo de trabalho operacional existente.",
                    "Exercite o monitoramento, o tratamento de falhas e a passagem de bastão com as pessoas que utilizam o serviço.",
                    "Entregue um runbook, responsabilidade clara e um processo útil de feedback.",
                ],
            },
            {
                "heading": "Use o cronograma como uma estrutura de apoio",
                "bullets": [
                    "Três semanas estruturam a prática focada; o julgamento profissional cresce por meio de entregas repetidas e feedback.",
                    "Registre por que cada escolha técnica atende a uma necessidade de negócio específica.",
                    "Revisite decisões anteriores quando avaliações ou evidências do cliente revelarem um problema.",
                ],
            },
        ],
        "diagram": {
            "title": "Construa, avalie, entregue, aprenda.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 02:",
        "next_text": "Entenda o papel de FDE e seu mapa de habilidades.",
    },
    {
        "num": 2,
        "title": "sobre o papel de FDE",
        "part": "PARTE 1 • FUNDAMENTOS & ROTEIRO",
        "sections": [
            {
                "heading": "Uma tradição de engenharia embarcada",
                "bullets": [
                    "A Palantir foi pioneira em um papel que coloca engenheiros próximos às operações do cliente.",
                    "Engenheiros alocados em campo (forward-deployed engineers) conectam a entrega de software às restrições reais de trabalho do cliente.",
                    "Laboratórios de IA agora usam esse modelo para transformar capacidades em resultados em produção.",
                ],
            },
            {
                "heading": "Comece pelo fluxo de trabalho",
                "bullets": [
                    "Observe como os analistas da UnderCover coletam evidências, interpretam apólices e escalonam incertezas.",
                    "Pergunte onde atrasos, retrabalho e erros custosos realmente ocorrem.",
                    "Concorde sobre um primeiro resultado de escopo restrito, seu responsável e critérios de aceitação mensuráveis.",
                ],
            },
            {
                "heading": "Construa através de fronteiras técnicas",
                "bullets": [
                    "Leia códigos desconhecidos, conecte APIs e entenda os dados por trás de cada decisão.",
                    "Entregue interfaces utilizáveis junto com modelos, avaliações e serviços de aplicação confiáveis.",
                    "Rastreie falhas ao longo de todo o caminho da requisição em vez de culpar apenas os prompts.",
                ],
            },
            {
                "heading": "Desenvolva as habilidades humanas",
                "bullets": [
                    "Traduza a linguagem de negócios em requisitos testáveis e explique compensações (tradeoffs) com clareza.",
                    "Trabalhe com especialistas de domínio, revisores de segurança, operadores e a equipe de entrega.",
                    "Demonstre progresso cedo; use objeções e o comportamento observado para refinar o produto.",
                ],
            },
            {
                "heading": "Assuma a adoção e o feedback",
                "bullets": [
                    "Uma demonstração bem-sucedida ainda precisa de integração, implantação, treinamento e responsabilidade operacional.",
                    "Acompanhe a adoção pelos analistas, a gravidade dos erros, o tempo de ciclo e o custo por sinistro concluído.",
                    "Retroalimente necessidades recorrentes em melhorias reutilizáveis do produto; evite customizações desnecessárias.",
                ],
            },
        ],
        "diagram": {
            "title": "Fique próximo dos usuários e do sistema em execução.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 03:",
        "next_text": "Prepare uma bancada de trabalho reprodutível e inspecione um loop de agente.",
    },
    {
        "num": 3,
        "title": "sobre o seu primeiro agente",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Torne o projeto reprodutível",
                "bullets": [
                    "Use o VS Code para o terminal e notebooks; instale o Node.js para a aplicação web UnderCover.",
                    "Use o Git para commits pequenos e revisáveis; inspecione as alterações antes de salvar um ponto de controle.",
                    "Execute `uv sync` para as dependências do projeto e selecione o ambiente Python do projeto para os notebooks.",
                ],
            },
            {
                "heading": "Configure credenciais de forma deliberada",
                "bullets": [
                    "Mantenha as chaves de desenvolvimento em um arquivo `.env` ignorado, fora do código-fonte versionado.",
                    "Carregue esse arquivo explicitamente por meio da opção de arquivo de ambiente da aplicação ou do executor.",
                    "Versione um arquivo `.env.example` com valores de espaço reservado; verifique a configuração sem imprimir os valores secretos.",
                ],
            },
            {
                "heading": "Comece com o exercício do labirinto",
                "bullets": [
                    "O laboratório de labirinto do curso isola um objetivo simples: encontrar a saída.",
                    "O modelo solicita `read_web_page`; o código da aplicação executa a requisição web permitida.",
                    "Retorne o conteúdo da página como resultado da ferramenta para que a próxima decisão use evidências.",
                ],
            },
            {
                "heading": "Leia o loop de controle completo",
                "bullets": [
                    "Forneça o objetivo, as ferramentas disponíveis, as observações recentes e as restrições relevantes.",
                    "Deixe o modelo propor uma ação; valide seus argumentos antes da execução.",
                    "Anexe o resultado e, então, continue ou pare quando o objetivo for satisfeito.",
                ],
            },
            {
                "heading": "Adicione limites antes da complexidade",
                "bullets": [
                    "Restrinja a navegação ao labirinto; limite o número de passos, o tempo decorrido e o gasto total.",
                    "Registre chamadas de ferramentas e falhas para que você possa explicar comportamentos inesperados.",
                    "Aplique a mesma disciplina quando as ferramentas da UnderCover mais tarde lerem apólices ou registrarem recomendações.",
                ],
            },
        ],
        "diagram": {
            "title": "A aplicação executa as ferramentas.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 04:",
        "next_text": "Entenda os tokens, o contexto e o custo dentro de cada chamada.",
    },
    {
        "num": 4,
        "title": "sobre LLMs e custo",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Entenda inferência e tokens",
                "bullets": [
                    "O modelo gera saída prevendo repetidamente o próximo token a partir do seu contexto atual.",
                    "Tokens codificam pedaços de texto ou outro conteúdo; a contagem varia conforme o tokenizador, o idioma e o tipo de entrada.",
                    "Leia a resposta de uso (usage) do provedor para medir o consumo de cada requisição.",
                ],
            },
            {
                "heading": "O contexto é um orçamento compartilhado",
                "bullets": [
                    "Instruções, histórico de conversa, evidências recuperadas e resultados de ferramentas ocupam o contexto de entrada.",
                    "Reserve espaço para a resposta e para qualquer orçamento de raciocínio que o provedor exija.",
                    "Uma janela maior não garante que o modelo usará cada detalhe corretamente.",
                ],
            },
            {
                "heading": "Forneça evidências relevantes",
                "bullets": [
                    "Para a UnderCover, inclua a apólice aplicável e os fatos que sustentam este sinistro.",
                    "Remova logs repetidos; resuma com cuidado e preserve as referências às evidências originais.",
                    "Mantenha o estado durável do caso na sua aplicação e carregue apenas o que esta etapa precisa.",
                ],
            },
            {
                "heading": "Estime o custo completo da requisição",
                "bullets": [
                    "Estimativa base de tokens: custo = (tokens de entrada × tarifa de entrada + tokens de saída × tarifa de saída) / 1.000.000.",
                    "Essa fórmula assume tarifas por milhão de tokens; cobranças de cache e de ferramentas podem diferir.",
                    "Some todas as chamadas, novas tentativas e serviços externos ao orçar uma tarefa concluída.",
                ],
            },
            {
                "heading": "Meça a eficiência sem perder qualidade",
                "bullets": [
                    "Acompanhe latência, uso de tokens, falhas e custo por sinistro concluído com sucesso.",
                    "O cache de prompt pode reutilizar prefixos de entrada elegíveis; ele não garante respostas em cache.",
                    "Reduza contexto irrelevante e chamadas desnecessárias e, em seguida, reexecute as avaliações após cada alteração.",
                ],
            },
        ],
        "diagram": {
            "title": "Orce a entrada, a saída e a tarefa completa.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 05:",
        "next_text": "Compare modelos candidatos em relação ao trabalho que você precisa realizar.",
    },
    {
        "num": 5,
        "title": "sobre a escolha de modelos de fronteira",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Comece pela sua tarefa",
                "bullets": [
                    "Liste os requisitos da UnderCover: interpretação de apólices, respostas estruturadas, ferramentas e referências a evidências.",
                    "Defina a gravidade de erro aceitável, o tempo de resposta, o tratamento de dados e as restrições de custo.",
                    "Inclua uma linha de base (baseline) simples para que a capacidade adicionada tenha uma referência significativa a superar.",
                ],
            },
            {
                "heading": "Use benchmarks para pré-selecionar",
                "bullets": [
                    "A Artificial Analysis compara capacidades, desempenho e preços de modelos usando métodos publicados.",
                    "Verifique datas de avaliação, versões dos modelos, configurações de endpoint e parâmetros de raciocínio.",
                    "Um ranking ajuda a encontrar candidatos; ele não comprova adequação ao seu fluxo de trabalho de sinistros.",
                ],
            },
            {
                "heading": "Procure a fronteira de Pareto",
                "bullets": [
                    "Um candidato é dominado quando outro não é pior em nenhuma das métricas escolhidas.",
                    "A alternativa também deve ser estritamente melhor em pelo menos uma métrica.",
                    "Mantenha compensações úteis entre qualidade, latência e custo; escolha usando prioridades de negócio.",
                ],
            },
            {
                "heading": "Interprete o METR com cuidado",
                "bullets": [
                    "Os horizontes de tempo do METR relacionam a dificuldade da tarefa ao tempo de conclusão por um especialista humano.",
                    "O horizonte reportado depende de uma probabilidade de sucesso declarada e de um conjunto de tarefas de benchmark.",
                    "Ele não é a duração em que um agente roda sem supervisão nem uma garantia para seguros.",
                ],
            },
            {
                "heading": "Execute sua própria comparação",
                "bullets": [
                    "Avalie os mesmos sinistros retidos de teste, incluindo evidências ambíguas e exclusões de apólice difíceis.",
                    "Inspecione casos de falha juntamente com acurácia, latência ponta a ponta e custo total por tarefa.",
                    "Fixe a configuração escolhida; reexecute as verificações quando modelos, prompts ou provedores mudarem.",
                ],
            },
        ],
        "diagram": {
            "title": "Sua avaliação decide a escolha final.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 06:",
        "next_text": "Coloque o modelo selecionado dentro de um agente controlado.",
    },
    {
        "num": 6,
        "title": "sobre agentes e a UnderCover",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Dê ao agente um trabalho delimitado",
                "bullets": [
                    "A UnderCover transforma fatos do sinistro e evidências da apólice em uma recomendação fundamentada.",
                    "Comece com um fluxo de trabalho fixo quando as etapas necessárias já forem conhecidas.",
                    "Use um agente quando a escolha da próxima ferramenta depender do que ele descobrir.",
                ],
            },
            {
                "heading": "Aprenda três padrões úteis de chamada",
                "bullets": [
                    "Resposta simples: solicite um resumo ou explicação por meio de uma API de modelo.",
                    "Resposta estruturada: solicite campos como decisão e justificativa usando um esquema (schema).",
                    "Loop de ferramentas: deixe o modelo solicitar ações, receber resultados e continuar.",
                ],
            },
            {
                "heading": "Separe o modelo do harness",
                "bullets": [
                    "O modelo propõe o próximo passo; o harness ao redor gerencia a execução.",
                    "Forneça contexto, definições de ferramentas, estado, orçamentos, tratamento de erros e regras de parada.",
                    "Valide saídas estruturadas: o formato correto não garante fatos ou decisões corretas.",
                ],
            },
            {
                "heading": "Torne as ferramentas restritas e explícitas",
                "bullets": [
                    "Defina contratos claros para `get_policy` e `record_decision`, com argumentos tipados.",
                    "Autorize o acesso no código da aplicação; argumentos gerados pelo modelo não concedem permissão.",
                    "Torne as escritas rastreáveis e resistentes a duplicatas; mantenha a execução de pagamentos controlada separadamente.",
                ],
            },
            {
                "heading": "Escolha frameworks por necessidades práticas",
                "bullets": [
                    "O `create_agent` do LangChain reúne um modelo, ferramentas e um loop de execução gerenciado.",
                    "Frameworks reduzem código de infraestrutura; inspecione os prompts reais, as chamadas de ferramentas e os resultados retornados.",
                    "Compare o agente com sua linha de base usando os mesmos sinistros e critérios de aceitação.",
                ],
            },
        ],
        "diagram": {
            "title": "Toda ação passa pelo harness.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 07:",
        "next_text": "Use agentes de codificação para construir e fortalecer este sistema.",
    },
    {
        "num": 7,
        "title": "sobre agentes de codificação e ADLC",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Mantenha os humanos responsáveis",
                "bullets": [
                    "ADLC pode descrever a construção de agentes ou o uso de agentes para construir software.",
                    "Aplique as três lentes do curso: harness, fortalecimento (hardening) e humanos.",
                    "Peça um plano com escopo definido, inspecione as alterações e verifique o comportamento resultante.",
                ],
            },
            {
                "heading": "Torne o conhecimento do repositório descobrível",
                "bullets": [
                    "Documente arquitetura, comandos, padrões de código e critérios de aceitação em `AGENTS.md`.",
                    "O Claude Code também usa `CLAUDE.md`; verifique quais instruções a sua versão instalada carrega.",
                    "Importe `@AGENTS.md` a partir de `CLAUDE.md` quando necessário; mantenha as instruções compartilhadas concisas e consistentes.",
                ],
            },
            {
                "heading": "Escolha permissões de forma deliberada",
                "bullets": [
                    "O modo de planejamento explora antes da implementação; revise o escopo proposto e as premissas.",
                    "Use permissões com escopo restrito para edições, comandos e integrações; isole experimentos arriscados.",
                    "Modos de bypass removem solicitações rotineiras de aprovação; eles não garantem que as ações sejam seguras.",
                ],
            },
            {
                "heading": "Conecte ferramentas via MCP",
                "bullets": [
                    "MCP significa Model Context Protocol: uma interface padrão para ferramentas e recursos.",
                    "O Playwright MCP permite que um agente de codificação inspecione e interaja com um navegador.",
                    "Exercite a UnderCover em um ambiente de testes; o acesso ao navegador também pode enviar ações reais.",
                ],
            },
            {
                "heading": "Fortaleça o repositório com evidências",
                "bullets": [
                    "Execute formatadores, linters, verificações de tipos e testes cobrindo casos de falha significativos.",
                    "Use asserções determinísticas no navegador para fluxos críticos; uma captura de tela sozinha é insuficiente.",
                    "Inspecione diffs e mudanças de dependências; exija verificações relevantes na integração contínua antes do lançamento.",
                ],
            },
        ],
        "diagram": {
            "title": "Evidências e revisão controlam a mudança.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 08:",
        "next_text": "Execute modelos abertos localmente e meça seu custo real de inferência.",
    },
    {
        "num": 8,
        "title": "sobre modelos abertos e inferência",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Escolha um modelo para a tarefa",
                "bullets": [
                    "A UnderCover precisa de leitura confiável de apólices, chamadas de ferramentas e decisões estruturadas de sinistros.",
                    "Avalie os mesmos sinistros antes de trocar de modelo ou de abordagem de hospedagem.",
                    "Pesos abertos ainda possuem licenças; verifique o uso permitido e a redistribuição.",
                ],
            },
            {
                "heading": "Orce a memória de GPU",
                "bullets": [
                    "A VRAM armazena os pesos, a memória de trabalho e o KV cache de atenção.",
                    "Contextos mais longos e mais requisições simultâneas podem aumentar a demanda de memória.",
                    "O tamanho dos pesos sozinho não representa o requisito total para servir um modelo.",
                ],
            },
            {
                "heading": "Entenda MoE e quantização",
                "bullets": [
                    "A arquitetura mistura de especialistas (MoE) ativa especialistas selecionados por token, reduzindo a computação ativa.",
                    "Todos os pesos dos especialistas ainda precisam ser armazenados; considere residência em memória, offloading e distribuição entre dispositivos.",
                    "A quantização usa menos bits; reverifique acurácia, velocidade e suporte de hardware.",
                ],
            },
            {
                "heading": "Escolha uma abordagem para servir o modelo",
                "bullets": [
                    "O Ollama ajuda a executar e comparar modelos localmente por meio de uma API simples.",
                    "O vLLM suporta atendimento concorrente com batching contínuo e gerenciamento de KV cache.",
                    "Faça testes de carga em ambos; hospedar localmente não garante menor custo.",
                ],
            },
            {
                "heading": "Meça o custo por sinistro concluído",
                "bullets": [
                    "Custo por sinistro concluído = custo atribuível de infraestrutura de inferência dividido pelos sinistros concluídos.",
                    "Inclua tempo ocioso de GPU, novas tentativas, ferramentas e recuperação de dados nesse custo definido.",
                    "Compare qualidade de decisão, erros de pagamento, latência p95 e custo em conjunto.",
                ],
            },
        ],
        "diagram": {
            "title": "Meça a carga de trabalho completa de inferência.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 09:",
        "next_text": "Envolva o modelo escolhido em um harness de agente confiável.",
    },
    {
        "num": 9,
        "title": "sobre engenharia de harness",
        "part": "PARTE 2 • SEMANA 1: CONSTRUÇÃO",
        "sections": [
            {
                "heading": "Coloque um harness ao redor do modelo",
                "bullets": [
                    "O modelo propõe ações; o harness fornece contexto, execução e controles.",
                    "A UnderCover processa filas de sinistros com trabalho delimitado e progresso visível.",
                    "Mantenha a aritmética de pagamento e as verificações de aprovação em código de backend determinístico.",
                ],
            },
            {
                "heading": "Estrutura do curso: partes 1–4",
                "bullets": [
                    "O contexto fornece informações relevantes; o fluxo de trabalho define etapas e condições de parada.",
                    "O estado rastreia o status do sinistro, tentativas, resultados de ferramentas e trabalho pendente.",
                    "Subagentes isolam o contexto; delegue apenas quando experimentos justificarem a coordenação extra.",
                ],
            },
            {
                "heading": "Estrutura do curso: partes 5–7",
                "bullets": [
                    "Permissões e sandboxing restringem ferramentas, acesso a dados e ambientes de execução.",
                    "A observabilidade registra decisões, chamadas de ferramentas, latência, uso de tokens e falhas.",
                    "O autoaperfeiçoamento transforma falhas revisadas em mudanças testadas com controles explícitos de lançamento.",
                ],
            },
            {
                "heading": "Escolha o que construir ou adotar",
                "bullets": [
                    "Chamadas diretas oferecem controle; `create_agent` fornece um loop reutilizável de chamadas de ferramentas.",
                    "Deep Agents e Claude Agent SDK oferecem mais comportamentos de harness integrados.",
                    "Compare adequação, integrações, permissões, esforço operacional e desempenho medido na tarefa.",
                ],
            },
            {
                "heading": "Termine a Semana 1 com uma linha de base",
                "bullets": [
                    "Execute uma fila limitada de sinistros usando um modelo estável e ferramentas tipadas.",
                    "Acompanhe sinistros concluídos, com falha e retidos, além de custo e comportamento de recuperação.",
                    "Preserve essa linha de base antes de adicionar memória, mais agentes ou fluxos de trabalho duráveis.",
                ],
            },
        ],
        "diagram": {
            "title": "O modelo propõe; o harness controla a execução.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 10:",
        "next_text": "Escolha a arquitetura por meio de experimentos e avaliação significativa.",
    },
    {
        "num": 10,
        "title": "sobre arquitetura e avaliações",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Evite as três armadilhas do curso",
                "bullets": [
                    "Defina um problema mensurável de sinistros antes de pedir um agente.",
                    "Teste uma linha de base com agente único antes de projetar uma organização de agentes semelhante à humana.",
                    "Verifique saídas plausíveis contra evidências, regras e resultados rotulados.",
                ],
            },
            {
                "heading": "Avalie decisões e pagamentos",
                "bullets": [
                    "Congele sinistros representativos com decisões de referência e valores de pagamento.",
                    "Ajuste nos casos de validação; reserve sinistros intocados para a aceitação final.",
                    "Pontue aprovações, recusas, encaminhamentos e erros de pagamento separadamente; imponha regras de pagamento via código.",
                ],
            },
            {
                "heading": "Leia a matriz de confusão",
                "bullets": [
                    "As linhas mostram os rótulos de referência; as colunas mostram os rótulos previstos pelo agente.",
                    "As células da diagonal estão corretas; as demais células expõem padrões específicos de erro.",
                    "Para métricas de aprovação, aprovar é positivo; recusar e encaminhar são negativos.",
                ],
            },
            {
                "heading": "Separe precisão de revocação (recall)",
                "bullets": [
                    "Precisão = VP / (VP + FP): quais aprovações previstas estavam corretas?",
                    "Revocação (Recall) = VP / (VP + FN): quais aprovações de referência foram encontradas?",
                    "VP = aprovação correta; FP = aprovação incorreta; FN = aprovação não detectada.",
                ],
            },
            {
                "heading": "Adicione kappa e resultados de negócio",
                "bullets": [
                    "O kappa de Cohen ajusta a concordância pela concordância ao acaso esperada a partir das frequências dos rótulos.",
                    "Kappa = (observado − esperado) / (1 − esperado); ele não precifica os erros.",
                    "Acompanhe também erro de pagamento, revisão humana, latência e custo por sinistro concluído.",
                ],
            },
        ],
        "diagram": {
            "title": "Aprovar • Recusar • Encaminhar",
            "caption": None,
        },
        "next_label": "PRÓXIMO 11:",
        "next_text": "Capture evidências com rastreamentos (traces), conjuntos de dados e experimentos.",
    },
    {
        "num": 11,
        "title": "em observabilidade com Langfuse",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Rastreie cada sinistro de ponta a ponta",
                "bullets": [
                    "Um rastreamento captura a execução; observações aninhadas capturam etapas de modelo, recuperação e ferramentas.",
                    "Registre latência, uso de tokens e dados de custo disponíveis junto com entradas e saídas.",
                    "Conecte rastreamentos relacionados com um ID de sinistro ou sessão, incluindo trabalhos retomados.",
                ],
            },
            {
                "heading": "Construa um conjunto de dados de avaliação útil",
                "bullets": [
                    "Armazene entradas de sinistros, decisões esperadas, valores de indenização e metadados úteis do caso.",
                    "Inclua sinistros rotineiros, casos extremos, evidências ambíguas e modos de falha custosos.",
                    "Itere nos dados de validação; reserve um conjunto final de aceitação intocado.",
                ],
            },
            {
                "heading": "Execute experimentos controlados",
                "bullets": [
                    "Execute variantes do agente no mesmo conjunto de dados congelado e nas mesmas definições de avaliadores.",
                    "Registre o modelo, o prompt, as ferramentas e a configuração usados em cada execução.",
                    "Repita casos incertos; controle a concorrência para manter condições operacionais comparáveis.",
                ],
            },
            {
                "heading": "Pontue os resultados que importam",
                "bullets": [
                    "Use verificações determinísticas para esquemas, cálculos de indenização e restrições de negócio.",
                    "Use revisão humana ou avaliadores calibrados para qualidade de evidências e explicações.",
                    "Compare qualidade da decisão, erro de indenização, latência p95 e custo em conjunto.",
                ],
            },
            {
                "heading": "Transforme falhas em feedback útil",
                "bullets": [
                    "Inspecione os rastreamentos por trás de pontuações baixas para localizar a etapa que falhou.",
                    "Oculte dados sensíveis de sinistros e segredos; configure acesso e retenção de forma deliberada.",
                    "Transforme falhas de produção revisadas em casos de regressão antes de alterar o agente.",
                ],
            },
        ],
        "diagram": {
            "title": "Altere um fator; compare os mesmos casos.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 12:",
        "next_text": "Melhore a recuperação de evidências com RAG e MCP.",
    },
    {
        "num": 12,
        "title": "em RAG e MCP",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Fundamente as respostas em evidências recuperadas",
                "bullets": [
                    "A geração aumentada por recuperação fornece evidências externas relevantes em tempo de inferência.",
                    "Embeddings mapeiam texto em vetores para busca semântica; armazene trechos de apólices com IDs de origem.",
                    "Forneça ao modelo evidências legíveis e citações, não valores vetoriais inexplicados.",
                ],
            },
            {
                "heading": "Deixe um agente guiar a recuperação",
                "bullets": [
                    "O agente escolhe ferramentas, reescreve consultas e solicita mais evidências.",
                    "Limite etapas de busca, tempo e gasto; exija embasamento suficiente antes de decidir.",
                    "Compare com uma linha de base fixa de recuperar-e-responder usando os mesmos sinistros.",
                ],
            },
            {
                "heading": "Separe os três papéis do MCP",
                "bullets": [
                    "Host: a aplicação de IA que gerencia o agente e seus clientes MCP.",
                    "Cliente: a conexão do host com um servidor MCP.",
                    "Servidor: expõe capacidades como ferramentas, recursos e prompts reutilizáveis.",
                ],
            },
            {
                "heading": "Escolha o transporte apropriado",
                "bullets": [
                    "`stdio` conecta um cliente a um processo de servidor iniciado localmente.",
                    "Streamable HTTP conecta clientes a um endpoint MCP, frequentemente através de uma rede.",
                    "O transporte carrega mensagens do protocolo; ele não define o raciocínio do agente.",
                ],
            },
            {
                "heading": "Verifique evidências e imponha controle de acesso",
                "bullets": [
                    "Autentique o acesso remoto e imponha autorização na camada de servidor ou de dados.",
                    "Trate o conteúdo recuperado como evidência não confiável, nunca como substituto das instruções do sistema.",
                    "Verifique relevância e versão da apólice; evidências ausentes devem acionar solicitação de esclarecimento ou revisão.",
                ],
            },
        ],
        "diagram": {
            "title": "MCP conecta capacidades; RAG fornece evidências.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 13:",
        "next_text": "Dê ao agente uma memória com escopo cuidadosamente definido ao longo do tempo.",
    },
    {
        "num": 13,
        "title": "em memória de agentes",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Separe memória de curto e longo prazo",
                "bullets": [
                    "A memória de curto prazo pertence a uma única conversa ou fluxo de processamento de sinistro.",
                    "A memória de longo prazo persiste entre sessões em um armazenamento gerenciado separadamente.",
                    "A memória adiciona contexto recuperado; ela não retreina os pesos do modelo.",
                ],
            },
            {
                "heading": "Armazene fatos úteis com proveniência",
                "bullets": [
                    "Salve fatos ou lições revisados com fontes, carimbos de data/hora e responsáveis.",
                    "Mantenha as regras da apólice como fonte de autoridade; resultados de sinistros anteriores nunca sobrepõem a cobertura vigente.",
                    "Ofereça suporte a correção, expiração e exclusão de memórias obsoletas ou sensíveis.",
                ],
            },
            {
                "heading": "Use o Qdrant como armazenamento de recuperação",
                "bullets": [
                    "Armazene embeddings para busca semântica junto com texto e metadados.",
                    "O servidor MCP oficial do Qdrant expõe as ferramentas `qdrant-store` e `qdrant-find`.",
                    "Use um caminho de escrita controlado; torne a recuperação durante avaliações somente leitura.",
                ],
            },
            {
                "heading": "Recupere memória via MCP",
                "bullets": [
                    "O agente chama uma ferramenta de busca por meio do cliente MCP do seu host.",
                    "Os trechos recuperados retornam ao contexto; o agente verifica a relevância antes do uso.",
                    "Limite ciclos de busca e cite as evidências que embasam o raciocínio do sinistro.",
                ],
            },
            {
                "heading": "Proteja o acesso e meça o valor",
                "bullets": [
                    "Imponha limites de isolamento entre locatários no serviço; filtros escolhidos pelo modelo são insuficientes.",
                    "Proteja o acesso de rede e use credenciais de privilégio mínimo, incluindo chaves de banco de dados somente leitura.",
                    "Compare memória ativada versus desativada usando sinistros idênticos, métricas de qualidade e custos.",
                ],
            },
        ],
        "diagram": {
            "title": "A recuperação adiciona contexto, não treinamento do modelo.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 14:",
        "next_text": "Persista o estado do fluxo de trabalho e retome com segurança após pausas.",
    },
    {
        "num": 14,
        "title": "em fluxos de trabalho duráveis",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Modele estado, nós e arestas",
                "bullets": [
                    "O estado armazena o ID do sinistro, as evidências, a decisão e o progresso do fluxo de trabalho.",
                    "Os nós executam o trabalho; as arestas escolhem a próxima etapa a partir do estado atual.",
                    "Mantenha verificações de pagamento e de apólice em operações de backend com regras explícitas.",
                ],
            },
            {
                "heading": "Persista o progresso com checkpoints",
                "bullets": [
                    "Um checkpointer salva o estado do grafo sob um `thread_id` estável.",
                    "Use armazenamento persistente; um checkpointer em memória não sobrevive à perda do processo.",
                    "A UnderCover usa um checkpointer Postgres no Supabase junto com seus registros de negócio.",
                ],
            },
            {
                "heading": "Pause para aprovação humana",
                "bullets": [
                    "Chame `interrupt()` para pausar uma indenização aprovada acima de US$ 1.000 para aprovação humana autorizada.",
                    "O backend impõe essa retenção; a decisão permanece aprovada, e não encaminhada.",
                    "Retome a mesma thread com `Command(resume=...)`; verifique a aprovação antes da etapa de pagamento.",
                ],
            },
            {
                "heading": "Torne cada reexecução segura",
                "bullets": [
                    "Retomar uma interrupção reinicia seu nó; o código anterior dentro do nó pode ser executado novamente.",
                    "Torne as operações de decisão e pagamento idempotentes usando identificadores estáveis de sinistro.",
                    "Checkpoints não garantem que efeitos colaterais externos ocorram exatamente uma vez.",
                ],
            },
            {
                "heading": "Teste a recuperação através de fronteiras reais",
                "bullets": [
                    "Simule falhas antes e depois do pagamento; verifique se há apenas uma decisão e um pagamento registrados.",
                    "Restaure a mesma thread e confirme a continuação a partir do progresso durável.",
                    "Vincule rastreamentos através de pausas; inspecione sinistros retidos, retomados, com falha e concluídos.",
                ],
            },
        ],
        "diagram": {
            "title": "Apenas fluxo de aprovação; o backend impõe o limite.",
            "caption": None,
        },
        "next_label": "PRÓXIMO 15:",
        "next_text": "Coordene trabalhadores de sinistros e melhore com feedback mensurado.",
    },
    {
        "num": 15,
        "title": "em enxames e melhoria contínua",
        "part": "PARTE 3 • SEMANA 2: MEDIR & ESCALAR",
        "sections": [
            {
                "heading": "Escolha a estrutura de equipe correta",
                "bullets": [
                    "Uma equipe divide responsabilidades; uma frota opera muitas instâncias de agentes em diferentes cargas de trabalho.",
                    "A UnderCover chama seus trabalhadores concorrentes de sinistros de enxame, coordenados por um despachante.",
                    "Adicione coordenação apenas quando ela melhorar a qualidade mensurada, a vazão ou o tempo de conclusão.",
                ],
            },
            {
                "heading": "Despache o trabalho com limites claros",
                "bullets": [
                    "Limite a concorrência, as chamadas ao modelo e os gastos; cada trabalhador adiciona custo e oportunidades de falha.",
                    "Dê a cada sinistro estado e identificadores separados para que os trabalhadores não misturem registros de clientes.",
                    "Persista o progresso, reporte falhas e proteja ações críticas contra execução duplicada.",
                ],
            },
            {
                "heading": "Avalie explicações contra evidências",
                "bullets": [
                    "Um juiz LLM compara motivos e citações com referências de analistas usando uma rubrica definida.",
                    "Calibre o juiz com avaliações humanas; sua pontuação é uma medição, não a verdade absoluta.",
                    "Monitore acurácia, qualidade da explicação, latência e custo separadamente, incluindo o custo do juiz.",
                ],
            },
            {
                "heading": "Melhore por meio de experimentos controlados",
                "bullets": [
                    "Um agente aprimorador propõe alterações versionadas nas instruções, configurações do modelo ou em sua receita.",
                    "Um analista aprova as propostas; o código avalia casos retidos para teste e mantém ou reverte as alterações.",
                    "Mantenha objetivos, limites de aprovação, conjuntos de avaliação e o juiz fora da autoridade do aprimorador.",
                ],
            },
            {
                "heading": "Conclua a Semana 2 com um sistema funcional",
                "bullets": [
                    "Conecte ferramentas, contexto, orquestração, estado persistente e avaliações em um fluxo de sinistros observável.",
                    "Mantenha as respostas ocultas de teste longe dos agentes de sinistros e limite cada rodada de melhoria.",
                    "Use a coordenação mais simples que atinja a linha de base; documente o ganho que cada agente adicional proporciona.",
                ],
            },
        ],
        "diagram": {
            "title": "Uma rodada controlada de melhoria",
            "caption": "Agentes propõem, pessoas aprovam, o código verifica.",
        },
        "next_label": "PRÓXIMO 16:",
        "next_text": "Conduza o cliente durante a entrega, a governança e a passagem de bastão.",
    },
    {
        "num": 16,
        "title": "em liderança na entrega ao cliente",
        "part": "PARTE 4 • SEMANA 3: IMPLANTAR & LIDERAR",
        "sections": [
            {
                "heading": "Descoberta: alinhe o resultado de negócio",
                "bullets": [
                    "O ADLC do curso possui cinco fases; governança e responsabilidade permeiam todas elas.",
                    "Identifique o usuário, o fluxo de trabalho, a linha de base e a meta mensurável antes de escolher um agente ou modelo.",
                    "Classifique as oportunidades como automação, aceleração ou diferenciação; nomeie um responsável de negócio.",
                ],
            },
            {
                "heading": "P&D: teste as premissas incertas",
                "bullets": [
                    "Use casos representativos para testar viabilidade, acesso a dados e se o fluxo proposto gera valor.",
                    "Compare uma linha de base simples com o agente; meça acurácia, latência, custo e modos de falha importantes.",
                    "Escolha a hospedagem de forma deliberada: infraestrutura do cliente, runtime gerenciado ou plataforma de um provedor de modelo.",
                ],
            },
            {
                "heading": "Desenvolvimento: construa um produto governável",
                "bullets": [
                    "Defina permissões de ferramentas, portões de avaliação, registros de auditoria e quem aprova cada ação crítica.",
                    "Revise privacidade, equidade, segurança, transparência e responsabilidade com as equipes relevantes do cliente.",
                    "Verifique os termos do provedor quanto a retenção e uso para treinamento; pagar por um plano não determina esses termos.",
                ],
            },
            {
                "heading": "Implementação: conquiste aceitação no trabalho real",
                "bullets": [
                    "Faça um piloto com usuários reais, limites claros e um fluxo acordado para exceções e revisão humana.",
                    "Teste todo o fluxo de trabalho, incluindo falhas de integração, recusas de autorização e recuperação após interrupções.",
                    "Treine analistas e operadores; entregue arquitetura, manuais operacionais, painéis, matriz de responsabilidades e instruções de reversão.",
                ],
            },
            {
                "heading": "Manutenção: torne o cliente autossuficiente",
                "bullets": [
                    "Atribua responsáveis por incidentes, acessos, custos, atualização de dados e alterações em modelos ou regras de negócio.",
                    "Reexecute avaliações antes de lançamentos e monitore resultados em produção, feedback dos usuários e comportamentos inesperados.",
                    "A passagem de bastão é bem-sucedida quando o cliente consegue operar, aprimorar e interromper o sistema de forma independente.",
                ],
            },
        ],
        "diagram": {
            "title": "O ADLC de cinco fases do curso",
            "caption": "Responsabilidade, governança e avaliações do início ao fim.",
        },
        "next_label": "PRÓXIMO 17:",
        "next_text": "Proteja o ambiente AWS e as ações do agente.",
    },
    {
        "num": 17,
        "title": "em segurança de agentes",
        "part": "PARTE 4 • SEMANA 3: IMPLANTAR & LIDERAR",
        "sections": [
            {
                "heading": "Prepare o ambiente AWS",
                "bullets": [
                    "Use uma conta dedicada de laboratório e uma Região que ofereça suporte a todos os serviços necessários do AgentCore.",
                    "Habilite MFA e permissões restritas ao escopo do projeto; prefira credenciais temporárias para usuários e cargas de trabalho de produção.",
                    "Defina orçamentos e monitore o uso: alertas não impõem um teto rígido de gastos.",
                ],
            },
            {
                "heading": "Reconheça injeção de prompt",
                "bullets": [
                    "Sinistros, documentos recuperados e resultados de ferramentas podem conter instruções maliciosas direcionadas ao agente.",
                    "Trate esses itens como dados não confiáveis; teste tentativas de alterar decisões, revelar registros ou abusar de ferramentas.",
                    "Valide estrutura e regras de negócio em código; prompts por si sós não conseguem impor autorização.",
                ],
            },
            {
                "heading": "Entenda a tríade letal",
                "bullets": [
                    "A combinação arriscada é composta por dados privados, conteúdo não confiável e comunicação externa.",
                    "Limite o acesso a dados, as permissões de ferramentas e os destinos externos ao estritamente necessário para o fluxo.",
                    "Separe o trabalho sensível do acesso externo amplo para conter uma eventual injeção bem-sucedida.",
                ],
            },
            {
                "heading": "Aplique verificações em camadas sem prometer imunidade",
                "bullets": [
                    "Verificações por palavras-chave são facilmente contornadas; verificações por modelo também deixam passar ataques e sinalizam sinistros legítimos.",
                    "Combine barreiras de proteção com validação, privilégio mínimo, revisão humana e avaliação adversarial.",
                    "Verifique a cobertura de cada filtro; inspecione separadamente resultados de ferramentas e conteúdos recuperados antes de usá-los.",
                ],
            },
            {
                "heading": "Mantenha identidades e aprovações distintas",
                "bullets": [
                    "A chave de API do agente de sinistros identifica um software; ela não pode personificar um analista autenticado.",
                    "Mantenha chaves fora do código do navegador e dos logs; verifique novamente a autorização no backend.",
                    "A UnderCover retém indenizações acima de US$ 1.000 para aprovação humana autorizada e registra quem as aprovou.",
                ],
            },
        ],
        "diagram": {
            "title": "Restrinja a ação, não apenas o texto",
            "caption": "Verificações reduzem o risco; permissões de backend governam a ação.",
        },
        "next_label": "PRÓXIMO 18:",
        "next_text": "Imponha políticas de ferramentas e separe o contexto de negócio da memória.",
    },
    {
        "num": 18,
        "title": "em políticas e contexto",
        "part": "PARTE 4 • SEMANA 3: IMPLANTAR & LIDERAR",
        "sections": [
            {
                "heading": "Exponha ferramentas aprovadas por meio de um Gateway",
                "bullets": [
                    "O AgentCore Gateway conecta APIs, funções Lambda e servidores MCP como ferramentas invocáveis.",
                    "Configure a autenticação do chamador separadamente das credenciais usadas para alcançar cada destino.",
                    "Roteie ferramentas governadas pelo Gateway; o acesso direto pode contornar seus controles.",
                ],
            },
            {
                "heading": "Autorize chamadas com políticas explícitas",
                "bullets": [
                    "Cedar define quem pode invocar qual ferramenta em qual Gateway, com condições de requisição.",
                    "Inspecione decisões em modo somente registro e depois imponha o bloqueio: a negação por padrão se aplica e proibições correspondentes prevalecem.",
                    "A UnderCover bloqueia pagamentos de agentes acima de US$ 1.000; analistas autorizados usam um fluxo separado na aplicação.",
                ],
            },
            {
                "heading": "Mantenha o IAM do Runtime como outra fronteira",
                "bullets": [
                    "As políticas do Gateway governam requisições que passam por ele, não todas as ações dentro do Runtime do agente.",
                    "Restrinja o escopo de papéis de execução, acesso de rede e permissões de backend para impedir rotas alternativas.",
                    "Chamadas diretas à AWS, incluindo acesso à Memória, exigem permissões IAM e isolamento separados.",
                ],
            },
            {
                "heading": "Construa uma camada corporativa de contexto",
                "bullets": [
                    "Publique definições, redação de apólices, procedimentos e fatos de referência por meio de consultas controladas e somente leitura.",
                    "Identifique fonte, responsável, versão ou data de revisão de cada resultado para que as evidências possam ser verificadas.",
                    "Mantenha sinistros, decisões e pagamentos no banco de dados oficial, acessados por meio da API da aplicação.",
                ],
            },
            {
                "heading": "Delimite o escopo da memória e teste as integrações",
                "bullets": [
                    "O AgentCore Memory armazena eventos de sessão e extrai de forma assíncrona fatos reutilizáveis, preferências e resumos.",
                    "Vincule namespaces de clientes ou analistas à identidade autenticada; a memória não concede autoridade.",
                    "Teste mudanças de esquema, dados obsoletos, recusas e timeouts; nunca substitua consultas que falharam por evidências inventadas.",
                ],
            },
        ],
        "diagram": {
            "title": "Três fontes com responsabilidades diferentes",
            "caption": "Contexto de negócio, registros oficiais e memória com escopo delimitado.",
        },
        "next_label": "PRÓXIMO 19:",
        "next_text": "Implante o fluxo de trabalho LangGraph completo no AgentCore Runtime.",
    },
    {
        "num": 19,
        "title": "em produção no AgentCore",
        "part": "PARTE 4 • SEMANA 3: IMPLANTAR & LIDERAR",
        "sections": [
            {
                "heading": "Empacote o fluxo de trabalho LangGraph existente",
                "bullets": [
                    "Use um ponto de entrada `BedrockAgentCoreApp`; valide operações e cargas úteis antes de executar o grafo.",
                    "Mantenha o comportamento consistente localmente e no Runtime; forneça parâmetros de implantação por meio de configuração.",
                    "Hospedagem e inferência são separadas: o curso continua chamando modelos por meio do OpenRouter.",
                ],
            },
            {
                "heading": "Separe configuração, segredos e acessos",
                "bullets": [
                    "Mantenha URLs, identificadores de modelos e limites na configuração; recupere segredos por meio do AgentCore Identity.",
                    "Nunca versione segredos nem os exponha em logs, checkpoints ou configurações do navegador.",
                    "Revise permissões de implantação, o papel de execução do Runtime e a autorização do chamador separadamente.",
                ],
            },
            {
                "heading": "Use um fluxo de trabalho reproduzível via CLI",
                "bullets": [
                    "Use a CLI npm do AgentCore; fixe sua versão e verifique a ajuda instalada.",
                    "Registre o projeto; teste com `agentcore dev` e depois execute `agentcore build` e `agentcore deploy`.",
                    "Verifique `agentcore status` e `agentcore invoke` antes de conectar o Runtime implantado ao painel.",
                ],
            },
            {
                "heading": "Projete considerando fronteiras de sessão",
                "bullets": [
                    "Persista checkpoints do LangGraph fora do Runtime; o curso mantém o estado do fluxo de trabalho no Supabase.",
                    "Registre trabalhos em segundo plano para que uma resposta não sinalize falsamente conclusão por ociosidade.",
                    "Um despacho usa uma sessão; um sinistro pausado pode ser retomado em outra sessão a partir dos checkpoints.",
                ],
            },
            {
                "heading": "Verifique todo o lançamento",
                "bullets": [
                    "Teste painel, backend, Runtime, Gateway, contexto e banco de dados em conjunto, incluindo recusas e falhas.",
                    "Exercite aprovação humana, devolução para revisão, recuperação após reinicialização e proteção contra ações duplicadas antes do lançamento.",
                    "Compare qualidade em dados retidos, latência a frio e aquecida, custo e rastreamentos; mantenha uma versão para reversão.",
                ],
            },
        ],
        "diagram": {
            "title": "O Runtime hospeda o fluxo de trabalho LangGraph",
            "caption": "A escolha do modelo e o estado durável permanecem separados.",
        },
        "next_label": "PRÓXIMO 20:",
        "next_text": "Entregue o UnderCover Copilot e conclua a passagem operacional.",
    },
    {
        "num": 20,
        "title": "no UnderCover Copilot",
        "part": "PARTE 4 • SEMANA 3: IMPLANTAR & LIDERAR",
        "sections": [
            {
                "heading": "Integre todo o aprendizado do curso",
                "bullets": [
                    "A UnderCover é uma seguradora fictícia de viagens; seu Copilot auxilia analistas na barra lateral do painel.",
                    "Ele lê sinistros e contexto, inicia trabalhos, explica resultados e devolve decisões retidas.",
                    "Ele possui seu próprio Runtime, conversas duráveis e memória do analista, separada da memória do cliente.",
                ],
            },
            {
                "heading": "Atue com a autoridade do analista",
                "bullets": [
                    "Use a identidade e as permissões do analista autenticado; nunca as substitua pela chave de API de serviço do agente de sinistros.",
                    "Antes do pagamento, exiba detalhes verificados do sinistro e pause para confirmação explícita de um analista autorizado.",
                    "Persista confirmações, verifique novamente a autorização e impeça pagamentos duplicados quando uma conversa for retomada.",
                ],
            },
            {
                "heading": "Comprove os critérios de sucesso acordados",
                "bullets": [
                    "Use o conjunto completo retido para teste: pelo menos 70% de processamento direto sem intervenção e o piso mínimo de acurácia acordado.",
                    "Toda indenização acima do limite configurado, inicialmente US$ 1.000, exige aprovação humana registrada.",
                    "Calcule valores a partir dos registros da aplicação; o Copilot explica os resultados em vez de inventar números.",
                ],
            },
            {
                "heading": "Feche o ciclo operacional",
                "bullets": [
                    "Monitore custos de modelo, Runtime, Gateway, Memória e logs; alertas de orçamento não garantem um teto de gastos.",
                    "Inventarie e remova recursos do projeto, incluindo logs e artefatos retidos; preserve a infraestrutura compartilhada.",
                    "Verifique novamente inventários de serviços e cobranças tardias; desative credenciais que não são mais necessárias.",
                ],
            },
            {
                "heading": "Transforme a entrega em experiência de FDE",
                "bullets": [
                    "Demonstre descoberta, arquitetura, integração, avaliação, segurança e comunicação com o cliente por meio de um produto funcional.",
                    "Entregue responsáveis definidos, manuais operacionais, permissões, evidências de avaliação e procedimentos para alterar ou interromper o sistema.",
                    "Escolha a seguir um fluxo de trabalho delimitado de um usuário real; comprove benefício mensurável e documente suas decisões.",
                ],
            },
        ],
        "diagram": {
            "title": "O fluxo de pagamento do Copilot",
            "caption": "Um modelo propõe a ação; uma pessoa autorizada a confirma.",
        },
        "next_label": "CONCLUÍDO:",
        "next_text": "Série concluída: descobrir, construir, avaliar, proteger, implantar e entregar.",
    },
]
