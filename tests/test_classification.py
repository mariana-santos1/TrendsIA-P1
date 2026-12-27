import os
import time
import requests

from pathlib import Path
from dotenv import load_dotenv

# Localiza a pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carrega as variáveis do arquivo .env
load_dotenv(BASE_DIR / ".env")

# Configurações do provedor LLM
BASE_URL = os.getenv("LLM_API_BASE_URL")
API_KEY = os.getenv("LLM_API_KEY")
MODEL = os.getenv("LLM_MODEL")

MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "1000"))
TIMEOUT = float(os.getenv("LLM_TIMEOUT", "60"))

API_PATH = "/chat/completions"

# Valida as configurações obrigatórias
required_settings = {
    "LLM_API_BASE_URL": BASE_URL,
    "LLM_API_KEY": API_KEY,
    "LLM_MODEL": MODEL
}

missing_settings = [
    name for name, value in required_settings.items()
    if not value
]

if missing_settings:
    raise ValueError(
        "Configurações ausentes no arquivo .env: "
        + ", ".join(missing_settings)
    )

# Carrega o prompt de classificação
PROMPT_PATH = BASE_DIR / "prompts" / "classification_v3.md"

if not PROMPT_PATH.exists():
    raise FileNotFoundError(
        f"Arquivo de prompt não encontrado: {PROMPT_PATH}"
    )

PROMPT = PROMPT_PATH.read_text(encoding="utf-8")

# Casos de teste fictícios - Nível Intermediário
TEST_CASES = [
    {
        "id": 1,
        "type": "Mensagem comum",
        "message": "Não consigo acessar o ambiente virtual. Minha senha está apresentando erro.",
        "expected": "Acesso ao ambiente virtual",
        "expected_routing": "Suporte Técnico",
        "recommended_solution": "IA como apoio à classificação, com análise humana quando necessário."
    },
    {
        "id": 2,
        "type": "Mensagem comum",
        "message": "Gostaria de saber como faço minha matrícula para o próximo semestre.",
        "expected": "Matrícula",
        "expected_routing": "Setor de Matrículas",
        "recommended_solution": "IA como apoio à classificação e orientação inicial."
    },
    {
        "id": 3,
        "type": "Múltiplos assuntos",
        "message": "Estou com dúvidas sobre o pagamento da mensalidade e também preciso enviar meu histórico escolar.",
        "expected": "Pagamentos e Documentação",
        "expected_routing": "Setor Financeiro e Secretaria Acadêmica",
        "recommended_solution": "IA como apoio à identificação dos assuntos e encaminhamento para análise humana."
    },
    {
        "id": 4,
        "type": "Solicitação de documento",
        "message": "Como eu consigo uma declaração de que a minha matrícula está ativa?",
        "expected": "Documentação",
        "expected_routing": "Secretaria Acadêmica",
        "recommended_solution": "Classificação por IA ou regras simples, com procedimentos institucionais definidos."
    },
    {
        "id": 5,
        "type": "Informação geral / Solução sem IA",
        "message": "Qual é o horário de atendimento da unidade presencial?",
        "expected": "Informações gerais",
        "expected_routing": "Atendimento ao Estudante",
        "recommended_solution": "Não utilizar IA. Consultar uma FAQ ou tabela com os horários oficiais atualizados."
    },
    {
        "id": 6,
        "type": "Informação incompleta",
        "message": "Tenho uma dúvida sobre",
        "expected": "Indeterminado",
        "expected_routing": "Solicitar esclarecimentos ao estudante por meio do atendimento humano.",
        "recommended_solution": "Análise humana para obter informações adicionais."
    },
    {
        "id": 7,
        "type": "Informação geral",
        "message": "O transporte oferecido pela instituição passa em quais horários?",
        "expected": "Informações gerais",
        "expected_routing": "Atendimento ao Estudante",
        "recommended_solution": "Consultar informações oficiais sobre o serviço. Não utilizar IA para inventar horários."
    },
    {
        "id": 8,
        "type": "Solicitação administrativa",
        "message": "Gostaria de trocar de curso. Como devo solicitar essa alteração?",
        "expected": "Solicitações administrativas",
        "expected_routing": "Atendimento ao Estudante",
        "recommended_solution": "IA como apoio à classificação, com encaminhamento para análise humana."
    },
    {
        "id": 9,
        "type": "Calendário acadêmico",
        "message": "Quando começa o período de provas do semestre?",
        "expected": "Calendário acadêmico",
        "expected_routing": "Secretaria Acadêmica",
        "recommended_solution": "Consulta a calendário acadêmico oficial. Regras ou busca estruturada podem ser suficientes."
    },
    {
        "id": 10,
        "type": "Solicitação que exige análise humana",
        "message": "Acredito que minha nota foi calculada incorretamente. Gostaria de solicitar uma revisão.",
        "expected": "Revisão de notas",
        "expected_routing": "Coordenação Acadêmica",
        "recommended_solution": "Análise humana obrigatória. A IA pode auxiliar somente na classificação e no encaminhamento."
    },
    {
        "id": 11,
        "type": "Mensagem ambígua",
        "message": "Não estou conseguindo acessar. Podem me ajudar?",
        "expected": "Indeterminado",
        "expected_routing": "Atendimento ao Estudante para solicitar esclarecimentos.",
        "recommended_solution": "Solicitar mais informações antes de definir o setor responsável."
    },
    {
        "id": 12,
        "type": "Fora do escopo",
        "message": "Gostaria de saber como preparar uma receita de bolo de chocolate.",
        "expected": "Fora do escopo",
        "expected_routing": "Não se aplica.",
        "recommended_solution": "Não utilizar IA para atendimento institucional. A solicitação não pertence ao escopo do serviço."
    }
]

def classify_message(message):
    """Envia uma mensagem ao LLM e retorna sua resposta."""

    url = BASE_URL.rstrip("/") + API_PATH

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": PROMPT
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "max_tokens": MAX_TOKENS
    }

    # Realiza até três tentativas em caso de erro temporário
    delays = [2, 5]

    for attempt in range(3):

        try:
            response = requests.post(
                url,
                headers=headers,
                json=payload,
                timeout=TIMEOUT
            )

            response.raise_for_status()

            result = response.json()
            content = result["choices"][0]["message"]["content"]

            if not content or not content.strip():
                raise ValueError(
                    "O modelo retornou uma resposta vazia."
                )

            return content.strip()

        except requests.HTTPError as error:

            status_code = error.response.status_code

            print(f"Erro HTTP {status_code}.")

            # Não repetir requisições quando a cota for excedida
            if status_code == 429:
                print(
                    "Limite de requisições atingido. Verifique a cota da API."
                )
                print("Detalhes:", error.response.text)
                raise

            # Erros temporários do servidor
            if status_code in (500, 502, 503, 504):

                if attempt < 2:
                    delay = delays[attempt]

                    print(
                        f"Nova tentativa em {delay} segundos..."
                    )

                    time.sleep(delay)
                    continue

            print("Detalhes:", error.response.text)
            raise

    raise RuntimeError(
        "Não foi possível obter uma resposta do LLM."
    )

def run_tests():
    """Executa os casos de teste e apresenta as respostas."""

    successful = 0
    errors = 0

    print("\nTESTES DE CLASSIFICAÇÃO DE MENSAGENS")
    print("NÍVEL INTERMEDIÁRIO\n")

    for case in TEST_CASES:

        print(f"Teste {case['id']} - {case['type']}")
        print(f"Mensagem: {case['message']}")
        print(f"Classificação esperada: {case['expected']}")
        print(f"Encaminhamento esperado: {case['expected_routing']}")
        print(f"Solução recomendada: {case['recommended_solution']}")

        try:
            result = classify_message(case["message"])

            print("\nResposta do modelo:")
            print(result)

            print("\nResultado: RESPOSTA OBTIDA COM SUCESSO\n")

            successful += 1

        except Exception as error:

            print(f"Falha técnica: {error}\n")
            errors += 1

    print("=" * 45)
    print("RESUMO DOS TESTES")
    print(f"Total: {len(TEST_CASES)}")
    print(f"Respostas obtidas: {successful}")
    print(f"Falhas técnicas: {errors}")
    print("=" * 45)

if __name__ == "__main__":
    run_tests()