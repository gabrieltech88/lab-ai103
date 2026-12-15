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

#Cria um repositório de vetores gerenciado pelo serviço no Azure.
vector_store = openai_client.vector_stores.create(
    name="politicas-empresa"
)

#open() - Abre um arquivo local.
#rb - Abre o arquivo em modo de leitura binária (read binary).
#with - Gerencia o ciclo de vida do recurso, fechando automaticamente o arquivo ao sair do bloco.
#as - Atribui o objeto do arquivo à variável file
#upload_and_poll() - Faz o upload do arquivo, associa ao Vector Store e Consulta periodicamente o status do 
#processamento do arquivo até que ele alcance um estado terminal
with open("politicas_empresa.txt", "rb") as file:
    indexed_file = openai_client.vector_stores.files.upload_and_poll(
        vector_store_id=vector_store.id,
        file=file
    )

print(f"Vector Store ID: {vector_store.id}")
print(f"Status do arquivo: {indexed_file.status}")

