import os
from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

load_dotenv()

project_endpoint = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
model_deployment = os.getenv("MODEL_DEPLOYMENT_NAME")

# No nosso ambiente de desenvolvimento, ela poderá aproveitar a autenticação 
# realizada anteriormente pelo `az login`.
credential = DefaultAzureCredential()

#AIProjectClient: É o cliente do SDK do Microsoft Foundry que permite interagir com os recursos do projeto.
project_client = AIProjectClient(endpoint=project_endpoint, credential=credential)

openai_client = project_client.get_openai_client()

#open() - Abre um arquivo local.
#rb - Abre o arquivo em modo de leitura binária (read binary).
#with - Gerencia o ciclo de vida do recurso, fechando automaticamente o arquivo ao sair do bloco.
#as - Atribui o objeto do arquivo à variável csv_file
with open("vendas.csv", "rb") as csv_file:
    uploaded_file = openai_client.files.create(
        file=csv_file,
        purpose="assistants"
    )

#tools:	Lista de ferramentas disponibilizadas ao modelo.
#type: Identifica a ferramenta.
#container.type: Delega ao Azure a criação ou reutilização do ambiente de execução.
#container.file_ids: Lista de identificadores dos arquivos que estarão disponíveis para o código Python executado no Azure.
#tool_choice: required - Obriga o modelo a utilizar pelo menos uma das ferramentas disponibilizadas.
response = openai_client.responses.create(
    model=model_deployment,
    input="Calcule o faturamento total, faturamento total por produto e o produto com maior faturamento.",
    tools=[
        {
            "type": "code_interpreter",
            "container": {
                "type": "auto",
                "file_ids": [uploaded_file.id]
            }
        }
    ],
    tool_choice="required"
)

print(response.output_text);
