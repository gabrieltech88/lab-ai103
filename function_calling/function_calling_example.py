import os
import json
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Carrega as variáveis de ambiente do arquivo .env.
load_dotenv()

project_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
model_deployment = os.getenv("MODEL_DEPLOYMENT_NAME")

# Permite utilizar a autenticação realizada anteriormente pelo az login.
credential = DefaultAzureCredential()

# Cliente do SDK do Microsoft Foundry para interagir com o projeto.
project_client = AIProjectClient(
    endpoint=project_endpoint,
    credential=credential
)

# Obtém o cliente utilizado para acessar a Responses API.
openai_client = project_client.get_openai_client()

def get_order_status(order_id: str) -> str:
    orders = {
        "1025": "Enviado",
        "1026": "Aguardando pagamento",
        "1027": "Entregue"
    }
    
    status = orders.get(order_id, "Pedido não encontrado")
    return status

# tools: Lista de ferramentas disponibilizadas ao modelo.
# type: Identifica a categoria da ferramenta.
# name: Nome da função que o modelo poderá solicitar.
# description: Orienta o modelo sobre a finalidade da função.
# parameters: Define o contrato dos argumentos utilizando JSON Schema.
# properties: Define os argumentos disponíveis e seus respectivos tipos.
# required: Define os argumentos obrigatórios da função.
# additionalProperties: Controla a aceitação de argumentos não declarados.
# strict: Exige conformidade dos argumentos gerados com o esquema.
# tool_choice: required - Obriga o modelo a utilizar pelo menos uma ferramenta.
response = openai_client.responses.create(
    model=model_deployment,
    input="Qual é a situação do meu pedido 1025?",
    tools=[
        {
            "type": "function",
            "name": "get_order_status",
            "description": "Consulta a situação de um pedido da empresa.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "Identificador do pedido."
                    }
                },
                "required": ["order_id"],
                "additionalProperties": False
            },
            "strict": True
        }
    ],
    tool_choice="required",
)

# Percorre os itens retornados pela Responses API.
for item in response.output:
    # Verifica se o modelo solicitou a execução de uma função.
    if item.type == "function_call":
        # Desserializa os argumentos JSON para um dicionário Python.
        arguments = json.loads(item.arguments)
        # Exibe os argumentos fornecidos pelo modelo.
        print(arguments)
        # Verifica qual função o modelo solicitou.
        if item.name == "get_order_status":
            # Recupera o identificador do pedido.
            order_id = arguments["order_id"]
            # Executa a função Python utilizando o argumento
            # fornecido pelo modelo e armazena o resultado.
            result = get_order_status(order_id)
            # Exibe o resultado da execução da função.
            print(f"Pedido: {order_id}")
            print(f"Situação: {result}")