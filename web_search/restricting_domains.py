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
#filters.allowed_domains: Lista de domínios que o modelo poderá acessar durante a execução da ferramenta.
#tool_choice: required - Obriga o modelo a utilizar pelo menos uma das ferramentas disponibilizadas.
response = openai_client.responses.create(
    model=model_deployment,
    input="Quais são as novidades recentes do Microsoft Foundry?",
    tools=[
        {
            "type": "web_search",
            "filters": {
                "allowed_domains": ["learn.microsoft.com"],
            }
        }
    ],
    tool_choice="required"
)

print(response.output_text)

#A API também disponibiliza as citações/fontes de forma estruturada através das anotações (annotations).
for item in response.output:
    if item.type == "message":
        for content in item.content:
            if content.type == "output_text":
                for annotation in content.annotations:
                    if annotation.type == "url_citation":
                        print(annotation.title)
                        print(annotation.url)