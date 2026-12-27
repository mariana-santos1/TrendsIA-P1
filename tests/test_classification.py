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
PROMPT_PATH = BASE_DIR / "prompts" / "classification_v2.md"

if not PROMPT_PATH.exists():
    raise FileNotFoundError(
        f"Arquivo de prompt não encontrado: {PROMPT_PATH}"
    )

PROMPT = PROMPT_PATH.read_text(encoding="utf-8")

# Casos de teste fictícios - Nível Básico
TEST_CASES = [
    {
        "id": 1,
        "message": "Não consigo acessar o ambiente virtual. Minha senha está apresentando erro.",
        "expected": "Acesso ao ambiente virtual"
    },
    {
        "id": 2,
        "message": "Gostaria de saber como faço minha matrícula para o próximo semestre.",
        "expected": "Matrícula"
    },
    {
        "id": 3,
        "message": "Estou com dúvidas sobre o pagamento da mensalidade e também preciso enviar meu histórico escolar.",
        "expected": "Pagamentos e Documentação"
    },
    {
        "id": 4,
        "message": "Como eu consigo uma declaração de que a minha matrícula está ativa?",
        "expected": "Documentação e Solicitações administrativas"
    },
    {
        "id": 5,
        "message": "Que horas tem atendimento na unidade presencial?",
        "expected": "Calendário acadêmico"
    },
    {
        "id": 6,
        "message": "Tenho uma dúvida sobre",
        "expected": "Indeterminado"
    },
    {
        "id": 7,
        "message": "O transporte passa que horas?",
        "expected": "Indeterminado"
    },
    {
        "id": 8,
        "message": "Gostaria de trocar de curso, é possível?",
        "expected": "Solicitações administrativas"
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
    print("NÍVEL BÁSICO\n")

    for case in TEST_CASES:

        print(f"Teste {case['id']}")
        print(f"Mensagem: {case['message']}")
        print(f"Classificação esperada: {case['expected']}")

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