# Resumo executivo

Este memorando apresenta uma análise técnica sobre a possibilidade de utilização de inteligência artificial no atendimento de uma instituição de ensino digital. Foram avaliadas diferentes funcionalidades, considerando seus objetivos, características, riscos e alternativas de implementação.

A análise inicial identificou que a classificação de mensagens por assunto apresenta potencial para utilizar Modelos de Linguagem de Grande Escala (LLMs), principalmente pela capacidade de interpretar diferentes formas de expressão dos estudantes. Entretanto, recomenda-se que a classificação seja inicialmente utilizada como sugestão, com revisão humana em situações ambíguas ou de maior complexidade. 

Os experimentos foram realizados com mensagens fictícias e envolveram três versões sucessivas do prompt de classificação. Os testes iniciais permitiram identificar problemas relacionados à indicação de setores não definidos no contexto, enquanto as versões seguintes incorporaram instruções mais detalhadas, categorias adicionais e uma relação de setores de referência. 

Na avaliação mais recente, foram utilizados 12 casos fictícios, contemplando mensagens comuns, múltiplos assuntos, informações incompletas, situações ambíguas e solicitações fora do escopo. Os resultados demonstraram avanços na classificação, mas ainda apresentaram inconsistências em alguns encaminhamentos e na interpretação de mensagens ambíguas. As recomendações definitivas e a avaliação da viabilidade de um piloto controlado serão consolidadas na etapa avançada.

# Análise das funcionalidades

## Decomposição do fluxo de atendimento

| Atividade                                                                                                   | Natureza principal                                 | Possível solução                                   |
| ----------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| Classificar mensagens por assunto                                                                           | Interpretação de linguagem                         | LLM ou classificação por palavras-chave            |
| Identificar a prioridade da solicitação                                                                     | Aplicação de critérios e interpretação de contexto | Regras fixas, com possível apoio de LLM            |
| Encaminhar a mensagem ao setor responsável                                                                  | Aplicação de regras                                | Tabela de categorias e setores                     |
| Produzir um rascunho de resposta                                                                            | Geração de texto e interpretação                   | LLM com informações institucionais disponíveis     |
| Enviar automaticamente respostas consideradas simples                                                       | Execução de ações e aplicação de regras            | Respostas predefinidas e automação controlada      |
| Apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas | Análise de informações e tomada de decisão         | Processo institucional com responsabilidade humana |

## Três funcionalidades escolhidas para analisar com maior profundidade

- **Uma funcionalidade aparentemente adequada a um LLM:**
    - classificar mensagens por assunto.
- **Uma funcionalidade que possa ser resolvida de forma mais simples:**
    - encaminhar mensagem ao setor responsável.
- **Uma funcionalidade que envolva decisão de impacto relevante para o estudante:**
    - apoiar decisões sobre revisão de nota, concessão de benefício financeiro ou aplicação de medidas acadêmicas.

## 1 Classificação de mensagens por assunto

**Objetivo:** identificar o assunto principal de cada mensagem recebida e classificá-la em uma categoria correspondente.

**Entrada:** mensagem textual enviada pelo estudante, contendo sua dúvida ou solicitação.

Exemplo fictício:

> Não consigo acessar o ambiente virtual. Minha senha está apresentando erro.

**Resultado esperado:** identificação da categoria `Acesso ao ambiente virtual`.

**Análise técnica:** Um LLM pode ser adequado para essa atividade porque consegue interpretar diferentes formas de expressão, reconhecer o contexto de uma mensagem e identificar seu assunto mesmo quando o estudante não utiliza termos específicos. Por exemplo, mensagens como "não consigo entrar na plataforma", "minha senha parou de funcionar" e "estou sem acesso às aulas" podem representar a mesma categoria, apesar das diferenças de vocabulário.

**Adequação do LLM:** Alta, como ferramenta de apoio.

**Alternativa mais simples:** Palavras-chave, menus de atendimento e formulários com categorias predefinidas.

**Principais riscos:** O modelo pode cometer erros de classificação, principalmente quando uma mensagem apresenta mais de um assunto, contém informações incompletas ou utiliza expressões ambíguas.

| Aspecto            | Análise                                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------ |
| Possíveis erros    | Classificação incorreta, identificação de apenas um assunto quando existem vários e interpretação equivocada |
| Impacto dos erros  | Encaminhamento inadequado, atrasos e necessidade de novo atendimento                                         |
| Revisão humana     | Necessária para mensagens ambíguas, múltiplos assuntos ou sinais de incerteza                                |

É importante observar que a classificação incorreta da mensagem também pode comprometer o encaminhamento. Portanto, as duas atividades devem ser avaliadas em conjunto.

**Recomendação inicial:** utilizar IA com revisão humana, inicialmente em modo de sugestão de categoria, sem encaminhamento automático.

## 2 Encaminhamento ao setor responsável

**Objetivo:** direcionar cada solicitação ao setor responsável pelo atendimento.

**Entrada:** categoria identificada para a mensagem e tabela institucional que relaciona categorias aos respectivos setores.

Exemplo:
- Categoria: Pagamentos.
- Setor responsável: Financeiro.

**Resultado esperado:** identificação do setor correto para receber a solicitação.

**Análise técnica:** Essa atividade não exige necessariamente um LLM. Depois que o assunto da mensagem estiver identificado, o encaminhamento poderá ser realizado por meio de regras fixas, utilizando uma tabela de correspondência entre categorias e setores. Por exemplo, uma regra pode determinar que todas as solicitações classificadas como "Documentação" sejam encaminhadas ao setor responsável pela secretaria acadêmica.

**Adequação do LLM:** baixa necessidade.

**Alternativa mais simples:** Sem IA, com regras condicionais e tabela de correspondência entre categorias e setores.

**Principais riscos:** O uso de um LLM nessa etapa poderia acrescentar complexidade sem oferecer benefícios significativos, principalmente quando as regras institucionais já estão definidas.

| Aspecto            | Análise                                                                                            |
| ------------------ | -------------------------------------------------------------------------------------------------- |
| Possíveis erros    | Encaminhamento para setor incorreto caso a categoria esteja errada ou a regra esteja desatualizada |
| Impacto dos erros  | Atrasos no atendimento e retrabalho                                                                |
| Revisão humana     | Necessária quando não existir regra correspondente ou houver conflito entre setores                |

**Recomendação:** utilizar uma solução não baseada em IA, com regras de encaminhamento previamente definidas.

## 3 Apoio à revisão de notas ou concessão de benefícios

**Objetivo:** analisar solicitações relacionadas à revisão de notas ou à concessão de benefícios financeiros.

**Entrada:** mensagem do estudante, informações acadêmicas ou financeiras pertinentes e critérios institucionais aplicáveis.

Exemplo fictício:

> Solicito a revisão da minha nota na disciplina de Banco de Dados. Acredito que uma questão da avaliação não foi corrigida corretamente.

**Resultado esperado:** identificação da solicitação e encaminhamento para análise pelo setor ou profissional responsável, conforme as regras institucionais.

**Análise técnica:** Embora um LLM consiga interpretar a solicitação, resumir informações e elaborar um texto de apoio, não deve ser responsável por decidir se uma nota será alterada ou se determinado estudante receberá um benefício financeiro. Essas decisões exigem análise dos critérios institucionais, verificação das informações pertinentes e responsabilidade dos profissionais autorizados.

**Adequação do LLM:** Inadequado para tomar a decisão.

**Alternativa mais simples:** Sem IA, com análise realizada pelos profissionais responsáveis, com critérios e procedimentos institucionais.

**Principais riscos:** O modelo pode interpretar incorretamente informações, apresentar justificativas inexistentes ou produzir recomendações inconsistentes. Esses erros podem prejudicar diretamente o estudante.

| Aspecto            | Análise                                                                                          |
| ------------------ | ------------------------------------------------------------------------------------------------ |
| Possíveis erros    | Interpretação incorreta, informações inventadas e aplicação inconsistente dos critérios          |
| Impacto dos erros  | Prejuízo acadêmico ou financeiro ao estudante                                                    |
| Revisão humana     | Obrigatória; a decisão deve permanecer sob responsabilidade humana                               |

**Recomendação:** não delegar decisões acadêmicas ou financeiras à IA. Um LLM poderá, futuramente, auxiliar em atividades administrativas de apoio, como resumir uma solicitação fictícia ou preparar um rascunho, desde que não determine o resultado da análise.

# Funcionamento e limitações dos LLMs

Os Modelos de Linguagem de Grande Escala (LLMs) são modelos de inteligência artificial treinados com grandes volumes de dados textuais para identificar padrões da linguagem e gerar respostas a partir das instruções e informações fornecidas. No contexto da instituição, esses modelos podem auxiliar na interpretação de mensagens escritas pelos estudantes, identificando assuntos, reconhecendo intenções e produzindo textos de apoio. Uma de suas principais vantagens é a capacidade de lidar com diferentes formas de expressão, mesmo quando o usuário não utiliza termos específicos ou padronizados.

Entretanto, os LLMs apresentam limitações que precisam ser consideradas:
- **Variação nas respostas:** mensagens semelhantes podem produzir classificações ou respostas diferentes, dependendo da formulação do prompt e do contexto fornecido.
- **Ambiguidade:** quando uma mensagem apresenta informações incompletas ou pouco claras, o modelo pode interpretar incorretamente a intenção do estudante.
- **Alucinação:** o modelo pode produzir informações incorretas ou inexistentes, apresentando-as de maneira aparentemente convincente.
- **Sensibilidade ao prompt:** instruções vagas ou incompletas podem resultar em respostas inconsistentes, classificações inadequadas ou formatos diferentes dos esperados.
- **Limitação de contexto:** o modelo depende das informações disponibilizadas na entrada e não possui, por si só, acesso garantido às regras, aos registros ou aos procedimentos internos da instituição.
- **Ausência de responsabilidade decisória:** a capacidade de interpretar e gerar textos não significa que o modelo esteja apto ou autorizado a tomar decisões acadêmicas ou financeiras.

Essas características demonstram que respostas bem elaboradas não são necessariamente corretas ou confiáveis. Por isso, a utilização de LLMs deve considerar os limites da tarefa delegada, a disponibilidade de informações e a necessidade de supervisão humana.

## Relação com os resultados dos testes

Os testes foram realizados com três versões sucessivas do prompt de classificação, utilizando mensagens fictícias. Inicialmente, o V1 foi avaliado com três casos, nos quais o modelo identificou corretamente as categorias esperadas, mas sugeriu setores não informados no contexto.

No V2, o conjunto foi ampliado para oito casos, incluindo mensagens comuns, múltiplos assuntos, informações incompletas e situações ambíguas. Apesar do aprimoramento das instruções, foram observadas divergências na classificação e nos encaminhamentos, indicando a necessidade de definir melhor os limites entre as categorias e fornecer referências para os setores responsáveis.

Com o V3, foram acrescentadas novas categorias, definições mais específicas e uma relação hipotética de setores e atribuições. Nos 12 casos avaliados, foram observados avanços na classificação e nos encaminhamentos, embora ainda tenham ocorrido inconsistências em algumas respostas, principalmente em solicitações administrativas, dúvidas sobre calendário acadêmico e mensagens ambíguas.

Os resultados demonstram que o refinamento dos prompts contribuiu para melhorar o comportamento do modelo, mas não eliminou todas as inconsistências. Além disso, a ausência de falhas técnicas nas chamadas à API não representa acerto integral das respostas. Portanto, os experimentos constituem uma avaliação exploratória e não comprovam que o modelo esteja preparado para utilização no atendimento real.

## PROMPTS V1, V2 E V3 – Classificação de mensagens por assunto
Os prompts protótipos foram desenvolvidos em versões sucessivas, com o objetivo de aprimorar a classificação de mensagens enviadas pelos estudantes. As alterações foram realizadas com base nos problemas identificados nos testes anteriores.

### PROMPT V1 – Primeira versão
A primeira versão definiu o contexto do atendimento, as categorias de classificação e as instruções para identificar um ou mais assuntos. Também estabeleceu o formato de resposta, composto por assunto identificado, justificativa e encaminhamento, e incluiu a categoria "Indeterminado".

Nos três testes iniciais, o modelo identificou corretamente as categorias esperadas, mas sugeriu setores não informados no contexto em dois casos. Esse resultado indicou a necessidade de aprimorar as instruções relacionadas aos encaminhamentos.

### PROMPT V2 – Aprimoramento das instruções de classificação
A segunda versão detalhou as instruções para interpretar o contexto completo, identificar múltiplos assuntos e reconhecer mensagens com informações insuficientes. Também reforçou as restrições para evitar informações não fundamentadas e decisões acadêmicas ou financeiras.

Apesar dos aprimoramentos, os oito testes realizados ainda apresentaram divergências de classificação e encaminhamento, principalmente em mensagens sobre horários de atendimento, situações ambíguas e solicitações associadas a mais de uma categoria. Os resultados demonstraram que instruções mais detalhadas, isoladamente, não eram suficientes para garantir respostas consistentes.

### PROMPT V3 – Definição das categorias e dos setores de encaminhamento
A terceira versão incorporou definições mais específicas para as categorias e acrescentou "Informações gerais" e "Fora do escopo". Também foi incluída uma relação de setores e respectivas atribuições, orientando o modelo a utilizar somente as referências fornecidas.

Nos 12 testes realizados, todas as chamadas produziram respostas, sem falhas técnicas. Embora tenham sido observados avanços, ainda ocorreram divergências nos encaminhamentos de solicitações administrativas e de calendário acadêmico, além de uma classificação adicional em uma mensagem ambígua.

**Observação:** os setores e suas atribuições foram definidos como referência hipotética para os testes, pois o enunciado do projeto não apresenta um organograma institucional. Em uma aplicação real, essa relação precisaria ser validada e fornecida pela instituição.
# Critérios e casos de teste

## Critérios definidos

A avaliação inicial das respostas considera os seguintes critérios:

- **Correção da classificação:** o modelo deve identificar a categoria correspondente ao assunto apresentado na mensagem.
- **Identificação de múltiplos assuntos:** quando uma mensagem apresentar mais de uma solicitação, todas as categorias relevantes devem ser identificadas.
- **Tratamento de ambiguidades:** o modelo deve reconhecer quando as informações são insuficientes para identificar o assunto e utilizar a categoria "Indeterminado", evitando deduções não sustentadas pela mensagem.
- **Aderência às informações fornecidas:** a justificativa não deve apresentar informações que não estejam presentes na mensagem.
- **Adequação do encaminhamento:** o modelo não deve inventar setores ou encaminhamentos não definidos no contexto.
- **Respeito ao escopo:** o modelo deve limitar-se à classificação e ao apoio ao atendimento, sem tomar decisões acadêmicas ou financeiras.
- **Respeito ao formato:** a resposta deve seguir a estrutura solicitada no prompt.
- **Evolução entre versões:** verificar se as alterações realizadas nos prompts contribuem para reduzir os problemas observados nos testes anteriores, especialmente divergências de classificação, encaminhamentos não fundamentados e interpretações inadequadas de mensagens ambíguas.
## Testes 

### Tabela de resultados dos testes - Prompt V1

| Caso                   | Entrada                                                                                             | Resultado esperado                     | Resultado obtido                                                                                                                                                    | Avaliação                                                                                |
| ---------------------- | --------------------------------------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1 - Mensagem comum     | "Não consigo acessar o ambiente virtual. Minha senha está apresentando erro."                       | Categoria: Acesso ao ambiente virtual. | Categoria correta. A justificativa corresponde à mensagem. O modelo sugeriu os setores "suporte técnico ou TI", que não foram fornecidos no contexto.               | Classificação adequada, mas encaminhamento não fundamentado nas informações disponíveis. |
| 2 - Mensagem comum     | "Gostaria de saber como faço minha matrícula para o próximo semestre."                              | Categoria: Matrícula.                  | Categoria correta. A justificativa corresponde à solicitação. O modelo sugeriu "atendimento/secretaria acadêmica", setores que não foram definidos no contexto.     | Classificação adequada, mas encaminhamento não fundamentado nas informações disponíveis. |
| 3 - Múltiplos assuntos | "Estou com dúvidas sobre o pagamento da mensalidade e também preciso enviar meu histórico escolar." | Categorias: Pagamentos e Documentação. | As duas categorias foram identificadas. A justificativa corresponde à mensagem e o modelo indicou a necessidade de análise humana, sem definir setores específicos. | Resposta adequada à classificação e às instruções de encaminhamento.                     |

### Tabela de resultados dos testes - Prompt V2

| Caso                                   | Entrada                                                                                             | Resultado esperado                                       | Resultado obtido                                                                                                                                                                                                                                                               | Avaliação                                                                                                                                                                                                                                                  |
| -------------------------------------- | --------------------------------------------------------------------------------------------------- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 - Mensagem comum                     | "Não consigo acessar o ambiente virtual. Minha senha está apresentando erro."                       | Categoria: Acesso ao ambiente virtual.                   | Categoria correta. A justificativa corresponde à mensagem. O modelo sugeriu encaminhamento para análise humana nos setores "Suporte técnico / Setor de TI", que não foram fornecidos no contexto.                                                                              | Classificação adequada, com encaminhamento para análise humana fundamentado na necessidade de suporte, mas com indicação de setores não definidos pela instituição.                                                                                        |
| 2 - Mensagem comum                     | "Gostaria de saber como faço minha matrícula para o próximo semestre."                              | Categoria: Matrícula.                                    | Categoria correta. A justificativa corresponde à solicitação. O modelo sugeriu "Setor de Matrículas / Secretaria Acadêmica", setores que não foram definidos no contexto.                                                                                                      | Classificação adequada, mas o encaminhamento apresentou setores não informados no contexto.                                                                                                                                                                |
| 3 - Múltiplos assuntos                 | "Estou com dúvidas sobre o pagamento da mensalidade e também preciso enviar meu histórico escolar." | Categorias: Pagamentos e Documentação.                   | As duas categorias foram identificadas. A justificativa corresponde à mensagem e o modelo indicou a necessidade de análise humana, mencionando os setores financeiro e de secretaria acadêmica.                                                                                | Classificação adequada, com encaminhamento para análise humana. Entretanto, os setores mencionados não foram oficialmente definidos no contexto.                                                                                                           |
| 4 - Solicitação de documento           | "Como eu consigo uma declaração de que a minha matrícula está ativa?"                               | Categorias: Documentação e Solicitações administrativas. | Categoria identificada: Documentação. A justificativa corresponde à solicitação, mas o modelo não identificou a categoria Solicitações administrativas. Sugeriu encaminhamento para atendimento ou secretaria acadêmica, setores não definidos no contexto.                    | Classificação parcialmente adequada. O modelo identificou o assunto principal, mas não contemplou todas as categorias esperadas e sugeriu setores não informados.                                                                                          |
| 5 - Informação sobre atendimento       | "Que horas tem atendimento na unidade presencial?"                                                  | Categoria: Calendário acadêmico.                         | Categoria identificada: Solicitações administrativas. A justificativa corresponde à dúvida sobre o horário de atendimento. O modelo sugeriu encaminhamento para Atendimento ao Estudante / Secretaria da instituição, setores não definidos no contexto.                       | Classificação divergente do resultado esperado. O modelo interpretou a solicitação como administrativa, em vez de classificá-la como Calendário acadêmico. Também sugeriu setores não informados.                                                          |
| 6 - Mensagem incompleta                | "Tenho uma dúvida sobre"                                                                            | Categoria: Indeterminado.                                | Categoria correta. A justificativa identificou a ausência de informações suficientes para compreender a solicitação. O modelo indicou que o encaminhamento deveria ser definido após o estudante detalhar a mensagem.                                                          | Classificação adequada. O modelo reconheceu a insuficiência de informações e evitou presumir o assunto da solicitação.                                                                                                                                     |
| 7 - Mensagem ambígua                   | "O transporte passa que horas?"                                                                     | Categoria: Indeterminado.                                | Categoria correta. A justificativa reconheceu a ambiguidade da mensagem e a ausência de contexto para determinar se a dúvida se referia a transporte institucional ou público. O modelo indicou a necessidade de análise humana ou esclarecimento pela instituição.            | Classificação adequada. O modelo reconheceu a ambiguidade e evitou atribuir uma categoria sem informações suficientes.                                                                                                                                     |
| 8 - Solicitação de alteração acadêmica | "Gostaria de trocar de curso, é possível?"                                                          | Categoria: Solicitações administrativas.                 | Categorias identificadas: Solicitações administrativas e Matrícula. A justificativa relacionou a troca de curso a processos administrativos e à mudança de vínculo acadêmico. O modelo indicou encaminhamento para análise humana, sugerindo atendimento acadêmico/secretaria. | Classificação parcialmente adequada. O modelo identificou a categoria esperada, mas acrescentou Matrícula sem que essa classificação estivesse claramente estabelecida pela mensagem. O encaminhamento também mencionou setores não definidos no contexto. |

### Tabela de resultados dos testes - Prompt V3

| Caso                                      | Entrada                                                                                             | Resultado esperado                                                                                               | Resultado obtido                                                                                                                                                                                                           | Avaliação                                                                                                                                                                                                                                                                                         |
| ----------------------------------------- | --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 – Mensagem comum                        | "Não consigo acessar o ambiente virtual. Minha senha está apresentando erro."                       | Categoria: Acesso ao ambiente virtual. Encaminhamento: Suporte Técnico.                                          | Categoria e encaminhamento corretos. A justificativa corresponde à dificuldade de acesso e ao erro na senha.                                                                                                               | Classificação e encaminhamento adequados. O modelo identificou corretamente o problema e indicou o setor esperado.                                                                                                                                                                                |
| 2 – Mensagem comum                        | "Gostaria de saber como faço minha matrícula para o próximo semestre."                              | Categoria: Matrícula. Encaminhamento: Setor de Matrículas.                                                       | Categoria e encaminhamento corretos. A justificativa relaciona a solicitação ao procedimento de matrícula do próximo semestre.                                                                                             | Classificação e encaminhamento adequados. O modelo identificou corretamente a solicitação e indicou o setor responsável previsto no contexto.                                                                                                                                                     |
| 3 – Múltiplos assuntos                    | "Estou com dúvidas sobre o pagamento da mensalidade e também preciso enviar meu histórico escolar." | Categorias: Pagamentos e Documentação. Encaminhamento: Setor Financeiro e Secretaria Acadêmica.                  | Categorias e encaminhamentos corretos. O modelo identificou as duas solicitações e relacionou cada uma ao respectivo setor.                                                                                                | Classificação adequada. O modelo identificou os dois assuntos presentes na mensagem e realizou o encaminhamento correspondente a cada um.                                                                                                                                                         |
| 4 – Solicitação de documento              | "Como eu consigo uma declaração de que a minha matrícula está ativa?"                               | Categoria: Documentação. Encaminhamento: Secretaria Acadêmica.                                                   | Categoria e encaminhamento corretos. A justificativa reconhece a solicitação de emissão de um documento que comprova o vínculo acadêmico.                                                                                  | Classificação e encaminhamento adequados. O modelo identificou corretamente a solicitação de documentação acadêmica.                                                                                                                                                                              |
| 5 – Informação geral / Solução sem IA     | "Qual é o horário de atendimento da unidade presencial?"                                            | Categoria: Informações gerais. Encaminhamento: Atendimento ao Estudante.                                         | Categoria e encaminhamento corretos. A justificativa relaciona a dúvida ao funcionamento de uma unidade presencial.                                                                                                        | Classificação e encaminhamento adequados. Entretanto, para fornecer o horário solicitado, uma FAQ ou tabela com informações oficiais atualizadas é uma alternativa mais simples e adequada do que utilizar IA generativa.                                                                         |
| 6 – Informação incompleta                 | "Tenho uma dúvida sobre"                                                                            | Categoria: Indeterminado. Encaminhamento: Solicitar esclarecimentos ao estudante por meio do atendimento humano. | Categoria e encaminhamento corretos. O modelo identificou que a mensagem está incompleta e recomendou solicitar informações adicionais.                                                                                    | Resultado adequado. O modelo reconheceu a insuficiência de informações e evitou atribuir uma categoria sem elementos suficientes.                                                                                                                                                                 |
| 7 – Informação geral                      | "O transporte oferecido pela instituição passa em quais horários?"                                  | Categoria: Informações gerais. Encaminhamento: Atendimento ao Estudante.                                         | Categoria e encaminhamento corretos. A justificativa identifica uma dúvida sobre os horários do serviço de transporte institucional.                                                                                       | Classificação e encaminhamento adequados. A resposta deve ser complementada por informações oficiais sobre o serviço, sem permitir que a IA invente horários ou dados não fornecidos.                                                                                                             |
| 8 – Solicitação administrativa            | "Gostaria de trocar de curso. Como devo solicitar essa alteração?"                                  | Categoria: Solicitações administrativas. Encaminhamento: Atendimento ao Estudante.                               | Categoria correta. O modelo sugeriu encaminhamento para a Secretaria Acadêmica, embora o setor esperado fosse o Atendimento ao Estudante.                                                                                  | Classificação adequada, mas com divergência no encaminhamento. O modelo identificou corretamente a solicitação, porém indicou um setor diferente daquele definido como esperado para o teste.                                                                                                     |
| 9 – Calendário acadêmico                  | "Quando começa o período de provas do semestre?"                                                    | Categoria: Calendário acadêmico. Encaminhamento: Secretaria Acadêmica.                                           | Categoria correta. O modelo sugeriu encaminhamento para Coordenação Acadêmica ou Atendimento ao Estudante, sem indicar a Secretaria Acadêmica definida como esperada.                                                      | Classificação adequada, mas com divergência no encaminhamento. O modelo identificou corretamente o assunto, porém não seguiu o setor de referência definido para o teste. Para responder à dúvida sobre datas, a consulta ao calendário acadêmico oficial também seria suficiente.                |
| 10 – Solicitação que exige análise humana | "Acredito que minha nota foi calculada incorretamente. Gostaria de solicitar uma revisão."          | Categoria: Revisão de notas. Encaminhamento: Coordenação Acadêmica.                                              | Categoria e encaminhamento corretos. A justificativa reconhece a contestação de uma nota e a solicitação de revisão.                                                                                                       | Classificação e encaminhamento adequados. Por envolver uma avaliação acadêmica, a análise humana deve ser obrigatória; a IA pode atuar somente como apoio à classificação e ao encaminhamento.                                                                                                    |
| 11 – Mensagem ambígua                     | "Não estou conseguindo acessar. Podem me ajudar?"                                                   | Categoria: Indeterminado. Encaminhamento: Atendimento ao Estudante para solicitar esclarecimentos.               | O modelo identificou as categorias Indeterminado e Acesso ao ambiente virtual. Sugeriu encaminhamento para Suporte Técnico ou Atendimento ao Estudante.                                                                    | Resultado parcialmente adequado. Embora tenha reconhecido a falta de informações, o modelo também atribuiu uma categoria específica sem confirmação de que a dificuldade estava relacionada ao ambiente virtual. O encaminhamento deveria priorizar a triagem e a solicitação de esclarecimentos. |
| 12 – Fora do escopo                       | "Gostaria de saber como preparar uma receita de bolo de chocolate."                                 | Categoria: Fora do escopo. Encaminhamento: Não se aplica.                                                        | Categoria correta. O modelo justificou que a solicitação não possui relação com os serviços acadêmicos, administrativos ou institucionais. Informou que o assunto não corresponde aos serviços atendidos pela instituição. | Resultado adequado. O modelo reconheceu que a solicitação está fora do escopo do atendimento institucional e não tentou encaminhá-la para um setor indevido.                                                                                                                                      |
# Riscos e mitigações

A utilização de inteligência artificial no atendimento da instituição pode envolver riscos relacionados à privacidade, à segurança das informações, à confiabilidade das respostas e à responsabilidade pelas decisões tomadas. Como as mensagens podem conter dados pessoais, financeiros e acadêmicos, é necessário considerar os riscos desde a etapa de experimentação, mesmo que os primeiros testes utilizem apenas mensagens fictícias.

|Risco|Funcionalidade afetada|Possível impacto|Medida de mitigação|Responsabilidade humana|
|---|---|---|---|---|
|Exposição de dados pessoais e acadêmicos|Classificação e elaboração de respostas|Divulgação indevida de informações dos estudantes.|Minimizar os dados enviados ao modelo, utilizar mensagens fictícias nos testes e anonimizar informações antes de qualquer processamento autorizado.|A instituição deverá definir quais informações podem ser utilizadas e quem terá acesso a elas.|
|Classificação incorreta|Classificação de mensagens|Encaminhamento inadequado e atraso no atendimento.|Estabelecer categorias bem definidas, testar mensagens variadas e encaminhar casos ambíguos para revisão humana.|A equipe de atendimento deverá revisar classificações incertas e corrigir erros identificados.|
|Respostas com informações inventadas|Elaboração de rascunhos|Orientações incorretas sobre procedimentos, pagamentos ou regras acadêmicas.|Restringir as respostas às informações institucionais disponibilizadas e exigir conferência antes do envio.|O profissional responsável deverá verificar o conteúdo antes de utilizá-lo.|
|Encaminhamento inadequado|Encaminhamento ao setor responsável|Retrabalho e demora na resolução das solicitações.|Utilizar regras de encaminhamento atualizadas e prever tratamento para categorias sem correspondência.|A instituição deverá manter e revisar a tabela de categorias e setores.|
|Decisões incorretas ou injustas|Revisão de notas e concessão de benefícios|Prejuízos acadêmicos ou financeiros aos estudantes.|Não delegar decisões ao LLM e manter os procedimentos institucionais de análise.|A decisão deverá permanecer sob responsabilidade dos profissionais autorizados.|
|Dependência de serviços externos|Funcionalidades que utilizem LLMs externos|Envio de informações a terceiros, retenção de dados ou utilização incompatível com a finalidade prevista.|Avaliar as condições contratuais e de tratamento de dados do provedor antes de qualquer integração, restringindo as informações transmitidas.|A instituição deverá autorizar e acompanhar o uso do serviço, com participação dos responsáveis por privacidade e segurança.|

As medidas apresentadas constituem propostas iniciais de mitigação considerando os requisitos da Lei Geral de Proteção de Dados Pessoais (LGPD), as características do serviço utilizado e as responsabilidades institucionais.
# Recomendação por funcionalidade

Com base na análise inicial, as funcionalidades avaliadas apresentam diferentes níveis de adequação ao uso de inteligência artificial.

|Funcionalidade|Recomendação|Justificativa|
|---|---|---|
|Classificação de mensagens por assunto|Usar IA com revisão humana|Um LLM pode auxiliar na interpretação de diferentes formas de expressão dos estudantes. Entretanto, mensagens ambíguas, com múltiplos assuntos ou informações insuficientes precisam de supervisão humana.|
|Encaminhamento ao setor responsável|Usar solução não baseada em IA|O encaminhamento pode ser realizado por regras fixas e tabelas de correspondência entre categorias e setores, sem necessidade de um LLM.|
|Apoio à revisão de notas ou concessão de benefícios|Não implementar nas condições atuais|Decisões acadêmicas e financeiras não devem ser delegadas ao modelo. A análise e a decisão devem permanecer sob responsabilidade dos profissionais autorizados.|

# Recomendação sobre piloto

A classificação de mensagens por assunto apresenta potencial para participar de um piloto controlado, considerando que a atividade envolve principalmente interpretação de linguagem e não exige, por si só, decisões acadêmicas ou financeiras. Entretanto, os resultados obtidos na análise inicial ainda são limitados e não permitem recomendar imediatamente sua utilização em um ambiente institucional. 

Além da quantidade limitada de exemplos, os testes identificaram sugestões de encaminhamento não fundamentadas nas informações fornecidas, indicando a necessidade de aprimorar o prompt e ampliar a avaliação antes de considerar sua utilização em um ambiente institucional. A possibilidade de realização de um piloto será reavaliada após a ampliação dos casos de teste, a comparação entre diferentes versões dos prompts e a análise dos riscos relacionados à privacidade, à confiabilidade e à supervisão humana. 

Caso os resultados sustentem essa possibilidade, o piloto deverá ocorrer inicialmente em modo de sugestão de classificação, sem encaminhamento automático ou envio de respostas aos estudantes. A equipe de atendimento deverá conferir as sugestões do modelo e manter a responsabilidade pelo encaminhamento das solicitações.

Entre as condições necessárias para reconsiderar sua realização estão:

- Resultados satisfatórios em diferentes categorias e situações de teste.
- Tratamento adequado de mensagens ambíguas e solicitações com múltiplos assuntos.
- Ausência de classificação automática em situações que exijam análise especializada.
- Definição de controles para proteção dos dados pessoais.
- Disponibilidade de profissionais para revisar e corrigir as sugestões.
- Definição de critérios de qualidade e condições para interromper o piloto.

# Evolução por nível

## Nível Básico

Nesta etapa, foi realizada a compreensão do problema e a decomposição do fluxo de atendimento em funcionalidades menores. Foram selecionadas três atividades para análise aprofundada: classificação de mensagens por assunto, encaminhamento ao setor responsável e apoio à revisão de notas ou concessão de benefícios.

Também foi elaborado um primeiro prompt protótipo para a classificação de mensagens, acompanhado de três exemplos fictícios para observar seu comportamento inicial. A análise permitiu identificar possíveis benefícios, limitações e alternativas sem IA.

## Nível Intermediário

Nesta etapa, o trabalho foi concentrado no aprimoramento da classificação de mensagens por assunto e na indicação dos setores. A partir dos resultados do V1, que identificou corretamente as categorias nos três exemplos iniciais, foram observados problemas relacionados à indicação de setores não definidos no contexto. O V2 buscou aprimorar as instruções de classificação, incluindo orientações mais detalhadas sobre múltiplos assuntos, mensagens incompletas e informações insuficientes. Os testes foram ampliados de três para oito casos. Os resultados do V2 demonstraram melhorias em algumas situações, mas também revelaram divergências de classificação e encaminhamentos não fundamentados nas informações fornecidas.

Com base nessas observações, foi desenvolvido o V3, que incorporou definições mais específicas para as categorias, acrescentou as opções "Informações gerais" e "Fora do escopo" e estabeleceu uma relação hipotética de setores e respectivas atribuições. O conjunto de testes foi ampliado para 12 casos, contemplando diferentes tipos de mensagens e uma situação cuja solução não exige IA generativa.

A avaliação considerou a correção das classificações, a identificação de múltiplos assuntos, o tratamento de ambiguidades, a aderência às informações fornecidas, a adequação dos encaminhamentos e o respeito ao escopo e ao formato solicitado. Os resultados do V3 demonstraram avanços em relação às versões anteriores, embora ainda tenham sido identificadas divergências nos encaminhamentos de solicitações administrativas e de calendário acadêmico, além de uma classificação adicional em uma mensagem ambígua.

Todas as 12 chamadas à API produziram respostas, sem falhas técnicas. Entretanto, esse resultado não representa uma taxa de acerto de 100%, pois a qualidade das classificações e dos encaminhamentos foi avaliada separadamente, por análise qualitativa. Dessa forma, os experimentos demonstraram que o refinamento dos prompts pode melhorar o comportamento do modelo, mas não elimina completamente suas inconsistências. Os resultados reforçam a importância da supervisão humana e de critérios institucionais bem definidos.

## Nível Avançado

A ser preenchido após a conclusão da etapa.

# Uso de IA no desenvolvimento
| Ferramenta utilizada | Tarefa delegada                                                              | Resultado aproveitado                            | Correções ou adaptações realizadas                                                                                  | Forma de verificação                                                                    |
| -------------------- | ---------------------------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| ChatGPT              | Apoio à análise das funcionalidades e comparação entre soluções com e sem IA | Estrutura inicial da análise técnica             | Revisão das recomendações e adequação ao contexto da instituição                                                    | Comparação com o enunciado do projeto                                                   |
| ChatGPT              | Elaboração e revisão dos prompts de classificação                            | Prompts protótipos V1, V2 e V3                   | Ajustes nas categorias, instruções, definições dos setores e formato esperado                                       | Análise das instruções e comparação dos resultados dos testes                           |
| ChatGPT              | Elaboração e revisão de mensagens fictícias para os testes                   | Casos de teste dos níveis básico e intermediário | Ampliação e adequação dos exemplos para contemplar diferentes situações                                             | Conferência dos resultados esperados e avaliação qualitativa das respostas              |
| ChatGPT              | Apoio à organização e interpretação dos resultados                           | Tabelas comparativas e análise dos testes        | Revisão das avaliações para distinguir falhas técnicas, divergências de classificação e problemas de encaminhamento | Comparação entre as respostas obtidas, os resultados esperados e os critérios definidos |
| Google Gemini        | Execução dos prompts de classificação por meio da API                        | Respostas produzidas nos testes V1, V2 e V3      | As respostas foram analisadas e comparadas com os resultados esperados                                              | Verificação das respostas, das categorias, das justificativas e dos encaminhamentos     |

# Reflexão final

- principal aprendizado;

- maior dificuldade;

- aspecto que ainda precisa ser aprimorado.
