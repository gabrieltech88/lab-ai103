# AI-103 | Preparação para a certificação Microsoft

Repositório de estudos e implementações práticas da formação AI-103 da DIO.me, com foco no desenvolvimento de soluções de inteligência artificial utilizando Python, Azure e Microsoft Foundry.

## 1. Objetivo do repositório

O objetivo é consolidar os conhecimentos necessários à preparação para a certificação AI-103 e desenvolver experiência prática na integração de modelos de IA generativa com ferramentas, documentos e sistemas externos.

O repositório reúne exemplos incrementais desenvolvidos durante as aulas, permitindo revisar conceitos, consultar implementações e reproduzir experimentos em um ambiente real do Microsoft Foundry.

Além da preparação para a certificação, os estudos buscam fortalecer competências de engenharia de software aplicadas à engenharia de IA, como autenticação, integração com APIs, gerenciamento de recursos, rastreabilidade de respostas e controle de custos.

## 2. Tecnologias utilizadas

- **Python 3.12:** linguagem utilizada nas implementações práticas.
- **Microsoft Azure:** plataforma de nuvem para provisionamento dos recursos.
- **Microsoft Foundry:** plataforma de desenvolvimento e integração de soluções de IA.
- **Microsoft Entra ID:** autenticação e autorização para acessar os recursos.
- **Azure CLI:** autenticação local durante o desenvolvimento.
- **Azure AI Projects SDK (`azure-ai-projects`):** integração com projetos do Foundry.
- **OpenAI SDK (`openai`):** acesso à Responses API e suas ferramentas.
- **Azure Identity (`azure-identity`):** obtenção de credenciais.
- **python-dotenv:** carregamento das configurações locais.

## 3. Aulas

Cada aula com implementação prática possui uma documentação própria com seus objetivos, conceitos abordados, organização dos arquivos e instruções de execução.

| Aula | Conteúdo | Situação | Documentação |
| --- | --- | --- | --- |
| 01 — Ampliando a IA Generativa com Ferramentas no Microsoft Foundry | Code Interpreter, Web Search, File Search e Function Calling | Em andamento | [Guia da aula](docs/01-ampliando-ia-generativa-com-ferramentas.md) |

A numeração acima corresponde à organização deste repositório de práticas, não à numeração oficial da formação. Novas aulas serão adicionadas conforme forem implementadas.

## 4. Estrutura do repositório

```text
ai-103/
├── README.md
├── .env                       # Configuração local (não versionar)
├── .venv/                     # Ambiente virtual (não versionar)
├── docs/                      # Documentação das aulas
│   └── 01-ampliando-ia-generativa-com-ferramentas.md
├── code_interpreter/          # Execução de código Python e análise de arquivos
├── web_search/                # Pesquisa na Web e citações
├── file_search/               # Indexação e recuperação de documentos
└── function_calling/          # Integração com funções personalizadas (planejada)
```

As pastas de implementação são organizadas por ferramenta e compartilham o mesmo ambiente virtual e as configurações do projeto. Consulte o guia da aula para conhecer os arquivos de cada pasta.

## 5. Configuração do ambiente

### 5.1. Pré-requisitos

- Python 3.12 (versão utilizada nas práticas).
- Azure CLI.
- Uma assinatura do Azure e um projeto no Microsoft Foundry.
- Uma implantação de modelo compatível com as ferramentas estudadas.
- Permissões para acessar o projeto e utilizar os recursos necessários.

### 5.2. Criar o ambiente virtual e instalar as dependências

Execute os comandos abaixo no PowerShell, a partir da raiz do repositório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install azure-ai-projects azure-identity openai python-dotenv
```

### 5.3. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do repositório:

```dotenv
FOUNDRY_PROJECT_ENDPOINT=<endpoint-do-projeto-foundry>
MODEL_DEPLOYMENT_NAME=<nome-da-implantacao-do-modelo>
```

Substitua os valores pelos dados do seu próprio projeto. O nome da implantação não é necessariamente igual ao nome comercial do modelo.

Nas práticas já executadas, foi utilizada a implantação `gpt-6-luna`. A disponibilidade e a compatibilidade de modelos podem variar conforme o ambiente.

### 5.4. Autenticar no Azure

```powershell
az login
```

Se necessário, selecione a assinatura correta com `az account set --subscription "<assinatura>"`.

Os scripts utilizam `DefaultAzureCredential`, que pode aproveitar a sessão autenticada da Azure CLI no ambiente de desenvolvimento, sem exigir uma chave de API no código.

## 6. Executar os exemplos

Com o ambiente virtual ativo, acesse a pasta da ferramenta desejada e execute o script correspondente. Por exemplo:

```powershell
cd code_interpreter
python coder_interpreter_example.py
```

Alguns scripts utilizam arquivos com caminhos relativos. Por isso, execute-os a partir da pasta indicada na documentação de cada aula.

Práticas que dependem de recursos criados anteriormente, como Vector Stores, exigem a configuração dos identificadores válidos no seu ambiente.

## 7. Segurança e gerenciamento de custos

As práticas utilizam recursos reais do Azure e podem gerar cobranças por inferência, uso de ferramentas, armazenamento e outros recursos consumidos.

- Não versione arquivos `.env`, credenciais, tokens ou informações privadas.
- Não versione o ambiente virtual `.venv/`.
- Reutilize recursos existentes quando possível para evitar duplicação de uploads e indexações.
- Acompanhe o consumo no Azure Cost Management e utilize alertas de orçamento. Um orçamento com alertas não representa, por si só, um bloqueio de gastos.
- Exclua recursos temporários quando não forem mais necessários, verificando antes se não são utilizados por outras aplicações.

Recomenda-se incluir, no mínimo, os seguintes padrões no `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

## 8. Metodologia e evolução

Os exemplos são desenvolvidos progressivamente: estudo do conceito, demonstração, implementação prática, execução e revisão dos resultados. A documentação é atualizada conforme novas práticas são concluídas.

Este é um repositório educacional, não uma aplicação pronta para produção nem um repositório oficial da Microsoft ou da DIO.me.
