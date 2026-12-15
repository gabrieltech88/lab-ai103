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

# Identificadores dos recursos criados durante a prática.
vector_store_id = "vs_6BhdcBrfwgdeRYVSyE8Q0Hnj"
file_id = "assistant-9GgkhmpVaHeinF41E3yaLq"

# Exclui o Vector Store e seu conteúdo indexado.
deleted_store = openai_client.vector_stores.delete(vector_store_id)

print(f"Vector Store excluído: {deleted_store.deleted}")

# Exclui o arquivo original armazenado no serviço.
deleted_file = openai_client.files.delete(file_id)

print(f"Arquivo excluído: {deleted_file.deleted}")