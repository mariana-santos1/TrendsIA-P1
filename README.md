# P1 - Avaliação de uma Proposta de Uso de IA

# Resumo do caso

Uma instituição de ensino digital recebe milhares de mensagens mensais de estudantes relacionadas a assuntos acadêmicos e administrativos.

Este projeto propõe uma análise técnica sobre a possibilidade de utilização de Inteligência Artificial, especialmente Modelos de Linguagem de Grande Escala (LLMs), para auxiliar no atendimento. São considerados os benefícios, as limitações, os riscos e as alternativas que não dependem de IA.

O objetivo é avaliar individualmente as funcionalidades propostas e identificar em quais atividades a tecnologia pode agregar valor, onde são necessários controles humanos e onde soluções mais simples são suficientes.

# Objetivo do projeto

Produzir uma recomendação técnica sobre a utilização de IA no atendimento da instituição, fundamentada na análise das funcionalidades, na elaboração e experimentação de prompts protótipos e na avaliação dos resultados obtidos.

O projeto está organizado em três níveis de desenvolvimento:

- **Básico:** compreensão do problema, análise inicial das funcionalidades e elaboração do primeiro prompt protótipo, com testes iniciais.
- **Intermediário:** aprimoramento dos prompts, definição de critérios de avaliação e realização de testes com diferentes situações.
- **Avançado:** análise de riscos, proposição de medidas de mitigação e consolidação das recomendações sobre a utilização de IA e a possibilidade de um piloto controlado.

# Estrutura dos arquivos
```
TrendsIA-P1/
├── README.md
├── LICENSE
├── MEMORANDO_TECNICO.md
├── requirements.txt
├── .env.example
├── prompts/
│   └── classification_v1.md
│   └── classification_v2.md
│   └── classification_v3.md
└── tests/
    └── test_classification.py
```

# Ferramentas utilizadas

- **Python:** utilizado na execução dos testes de classificação.
- **Google Gemini:** modelo `gemini-3.5-flash-lite`, acessado por meio da API compatível com o formato da OpenAI.
- **ChatGPT:** utilizado como apoio à análise das funcionalidades, à elaboração e à revisão dos prompts e à preparação dos casos fictícios.
- **Git e GitHub:** utilizados para controle de versão e organização dos artefatos.
- **Markdown:** utilizado na elaboração da documentação e no registro dos resultados.

# Instruções para reproduzir os testes

Os testes podem ser reproduzidos de duas maneiras: utilizando diretamente o prompt disponível em `prompts/classification_v1.md` ou executando o script `tests/test_classification.py`, que envia as mensagens fictícias à API do Gemini.

## Utilizando o prompt

1. Acesse uma interface de IA compatível com o prompt.
2. Insira o conteúdo completo do arquivo `prompts/classification_v1.md`.
3. Envie uma das mensagens fictícias apresentadas nos casos de teste do memorando técnico.
4. Compare a resposta obtida com a classificação esperada e os critérios de avaliação definidos no projeto.

## Utilizando o script de testes

### Instalação

Os comandos abaixo foram preparados para o **PowerShell no Windows**. Em Linux ou macOS, utilize `source .venv/bin/activate` para ativar o ambiente virtual.

1. Clone o repositório e entre na pasta do projeto:
```powershell
git clone https://github.com/mariana-santos1/TrendsIA-P1.git
cd TrendsIA-P1
```
2. Crie e ative um ambiente virtual:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
3. Instale as dependências:
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. Crie o arquivo de configuração local a partir do modelo:
```powershell
Copy-Item .env.example .env
```
5. Edite o arquivo `.env` e informe sua chave de API e as configurações necessárias, conforme o exemplo a seguir.
### Obtenção da chave de API

1. Acesse o [Google AI Studio](https://aistudio.google.com/app/apikey) com uma conta Google.
2. Crie uma chave de API.
3. Copie a chave e insira seu valor na variável `LLM_API_KEY`, no arquivo `.env`.

Exemplo de configuração:
```dotenv
LLM_API_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
LLM_API_KEY=sua-chave-aqui
LLM_MODEL=gemini-3.5-flash-lite
LLM_MAX_TOKENS=1000
LLM_TIMEOUT=60
```
### Execução dos testes

Com o ambiente virtual ativado e o arquivo `.env` configurado, execute o script a partir da raiz do projeto:
```powershell
python tests/test_classification.py
```
O script executa 12 casos de teste fictícios definidos no próprio código e apresenta as respostas geradas pelo modelo. A avaliação da adequação dessas respostas é realizada separadamente, conforme os critérios definidos no memorando técnico.

Para alterar o prompt utilizado na execução dos testes, identifique o prompt na linha 43 do arquivo `test_classification.py`:
```python
PROMPT_PATH = BASE_DIR / "prompts" / "classification_v3.md"
```

**Observação:** a execução depende da disponibilidade do serviço e dos limites de utilização da API. Erros de conexão, indisponibilidade ou esgotamento de cota podem impedir a realização dos testes.

# Memorando técnico

O documento [MEMORANDO_TECNICO.md](MEMORANDO_TECNICO.md) apresenta a análise das funcionalidades, os prompts protótipos, os critérios e resultados dos testes, os riscos e as recomendações sobre o uso de IA.

# Vídeo de apresentação

[Avaliação de uma Proposta de Uso de IA para uma Instituição de Ensino, TrendsIA P1 - Mariana Santos](https://youtu.be/DYmnFw-3DL4?si=leZteZ4xa95YLYlR)

# Identificação do autor

Projeto desenvolvido para o programa de capacitação **Trends IA**, por _Mariana Rafaela dos Santos Silva_.
