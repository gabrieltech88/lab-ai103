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

#tools:	Lista de ferramentas disponibilizadas ao modelo.
#type: Identifica a ferramenta.
#container.type: Delega ao Azure a criação ou reutilização do ambiente de execução.
#tool_choice: required - Obriga o modelo a utilizar pelo menos uma das ferramentas disponibilizadas.
response = openai_client.responses.create(
    model=model_deployment,
    input="Utilize Python para calcular o fatorial de 20.",
    tools=[
        {
            "type": "code_interpreter",
            "container": {
                "type": "auto"
            }
        }
    ],
    tool_choice="required"
)

print(response.output_text)

#Mas como podemos comprovar programaticamente que o modelo realmente utilizou o Code Interpreter?
#A propriedade `response.output` contém uma coleção de itens produzidos durante o processamento da solicitação, 
#incluindo chamadas de ferramentas e mensagens.
for item in response.output:
    if item.type == "code_interpreter_call":
        print(item.status)
        print(item.code)
        print(item.container_id)
