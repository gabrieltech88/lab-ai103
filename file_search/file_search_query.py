import os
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

# Identificador do Vector Store criado e indexado anteriormente.
# Reutilizamos o repositório para evitar novos uploads e indexações.
vector_store_id = "vs_6BhdcBrfwgdeRYVSyE8Q0Hnj"

# tools: Lista de ferramentas disponibilizadas ao modelo.
# type: Identifica a ferramenta.
# vector_store_ids: Lista de identificadores dos Vector Stores disponíveis
# para consulta durante a execução do File Search.
# tool_choice: required - Obriga o modelo a utilizar pelo menos uma ferramenta.
# include: Solicita informações adicionais na resposta da API.
# file_search_call.results: Inclui os resultados recuperados pelo File Search.
response = openai_client.responses.create(
    model=model_deployment,
    input="Qual é o valor do auxílio home office e quais são as regras de reembolso de certificações da empresa?",
    tools=[
        {
            "type": "file_search",
            "vector_store_ids": [vector_store_id]
        }
    ],
    tool_choice="required",
    include=["file_search_call.results"]
)

# Exibe a resposta final gerada pelo modelo.
print("\n--- RESPOSTA DO MODELO ---")
print(response.output_text)

# Percorre os itens retornados pela Responses API.
for item in response.output:
    # Identifica os itens referentes à execução do File Search.
    if item.type == "file_search_call":
        print("\n--- EXECUÇÃO DO FILE SEARCH ---")
        # Estado da execução da ferramenta.
        print(f"Status: {item.status}")
        # Consultas utilizadas pela ferramenta para recuperar informações.
        print(f"Consultas: {item.queries}")
        # Percorre os resultados recuperados do Vector Store.
        # Caso results seja None ou vazio, utiliza uma lista vazia.
        for result in item.results or []:
            print("\n--- RESULTADO RECUPERADO ---")
            # Nome do arquivo de origem do fragmento.
            print(f"Arquivo: {result.filename}")
            # Pontuação de relevância atribuída ao resultado.
            print(f"Relevância: {result.score}")
            # Fragmento de texto recuperado pela ferramenta.
            print(f"Conteúdo: {result.text}")
    # Identifica as mensagens retornadas pelo modelo.
    if item.type == "message":
        # Percorre os conteúdos presentes na mensagem.
        for content in item.content:
            # Identifica os conteúdos textuais gerados pelo modelo.
            if content.type == "output_text":
                # Percorre as anotações associadas ao texto.
                for annotation in content.annotations:
                    # Identifica as citações referentes aos arquivos.
                    if annotation.type == "file_citation":
                        print("\n--- CITAÇÃO ---")
                        # Nome do arquivo citado na resposta.
                        print(f"Arquivo: {annotation.filename}")
                        # Identificador do arquivo citado.
                        print(f"File ID: {annotation.file_id}")