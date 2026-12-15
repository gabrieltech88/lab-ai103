# 01 — Ampliando a IA Generativa com Ferramentas no Microsoft Foundry

[Voltar ao README principal](../README.md)

**Situação:** aula em andamento. Code Interpreter e Web Search concluídos; File Search validado, com limpeza pendente de confirmação; Function Calling e Tool Calling Loop pendentes.

## 1. Objetivo da aula

Compreender como ampliar as capacidades de modelos de IA generativa com ferramentas (Tools), utilizando a Responses API do Microsoft Foundry para executar código, pesquisar informações na Web, recuperar conhecimento de documentos e integrar funções personalizadas.

A prática diferencia ferramentas gerenciadas pelo serviço de funções executadas pela própria aplicação, incluindo a configuração das ferramentas e a inspeção dos resultados retornados pela API.

## 2. Organização dos arquivos

```text
ai-103/
├── code_interpreter/
│   ├── coder_interpreter_example.py
│   ├── coder_interpreter_second_example.py
│   └── vendas.csv
├── web_search/
│   ├── web_search.py
│   └── restricting_domains.py
├── file_search/
│   ├── politicas_empresa.txt
│   ├── file_search_example.py
│   ├── file_search_query.py
│   └── file_search_cleanup.py          # Orientado; execução não confirmada
└── function_calling/                    # Planejada
```

A estrutura representa a organização adotada na aula. O primeiro `web_search.py` foi executado a partir da raiz durante os testes; a árvore considera sua organização junto aos demais exemplos de pesquisa. A localização final desse arquivo deve ser conferida no repositório local.

## 3. Configuração compartilhada

Todos os exemplos utilizam a configuração descrita no [README principal](../README.md): ambiente virtual Python, arquivo `.env`, autenticação com `DefaultAzureCredential`, inicialização de `AIProjectClient` e obtenção do cliente com `project_client.get_openai_client()`.

O parâmetro `tools` da Responses API disponibiliza ferramentas ao modelo. Nas práticas concluídas, utilizamos `tool_choice="required"` para exigir a utilização de pelo menos uma ferramenta.

## 4. Code Interpreter — Intérprete de Código

**Pasta:** [`code_interpreter/`](../code_interpreter/)

Permite que o modelo gere e execute código Python em um contêiner (Container) gerenciado pelo serviço, sem que a aplicação local precise executar esse código. É adequado para cálculos, análise de dados e processamento de arquivos.

| Arquivo | Responsabilidade |
| --- | --- |
| [`coder_interpreter_example.py`](../code_interpreter/coder_interpreter_example.py) | Disponibiliza a ferramenta `code_interpreter` com contêiner automático, solicita o cálculo do fatorial de 20 e inspeciona o status, o código gerado e o identificador do contêiner. |
| [`coder_interpreter_second_example.py`](../code_interpreter/coder_interpreter_second_example.py) | Realiza o upload de um CSV, associa seu identificador ao contêiner por meio de `file_ids` e solicita uma análise de faturamento. |
| [`vendas.csv`](../code_interpreter/vendas.csv) | Dados fictícios de produtos, quantidades e valores unitários utilizados na análise. |

### 4.1. Executar as práticas

A partir da raiz, com o ambiente virtual ativo:

```powershell
cd code_interpreter
python coder_interpreter_example.py
python coder_interpreter_second_example.py
cd ..
```

Resultados validados: fatorial de 20 igual a `2432902008176640000`; faturamento total de R$ 20.900,00, com Notebook como produto de maior faturamento (R$ 10.500,00).

O segundo script realiza um novo upload a cada execução em sua versão testada. Em aplicações reais, é preferível reutilizar o identificador do arquivo quando adequado.

## 5. Web Search — Pesquisa na Web

**Pasta:** [`web_search/`](../web_search/)

Permite recuperar informações públicas e atualizadas na Web. A pesquisa é gerenciada pelo serviço e pode produzir citações estruturadas para rastrear as fontes da resposta.

| Arquivo | Responsabilidade |
| --- | --- |
| [`web_search.py`](../web_search/web_search.py) | Configura `web_search`, consulta novidades do Microsoft Foundry e identifica chamadas da ferramenta por meio dos itens `web_search_call`. |
| [`restricting_domains.py`](../web_search/restricting_domains.py) | Restringe os domínios de pesquisa utilizando `filters.allowed_domains` e recupera títulos e URLs por meio das anotações `url_citation`. |

### 5.1. Executar as práticas

```powershell
cd web_search
python web_search.py
python restricting_domains.py
cd ..
```

O primeiro exemplo retornou múltiplos itens de chamada da ferramenta em uma única solicitação. No segundo, as citações retornadas pertenciam ao domínio `learn.microsoft.com`, conforme o filtro configurado.

Os resultados e as fontes podem variar entre execuções, pois a pesquisa utiliza informações disponíveis na Web. A mesma URL pode aparecer em múltiplas citações.

## 6. File Search — Pesquisa de Arquivos

**Pasta:** [`file_search/`](../file_search/)

Permite fundamentar respostas em documentos previamente indexados em um repositório de vetores (Vector Store). O serviço gerencia o processamento dos documentos e a recuperação de informações, caracterizando uma abordagem gerenciada de geração aumentada por recuperação (Retrieval-Augmented Generation — RAG).

| Arquivo | Responsabilidade |
| --- | --- |
| [`politicas_empresa.txt`](../file_search/politicas_empresa.txt) | Documento fictício com políticas internas sobre auxílio home office, certificações, equipamentos e licença por casamento. |
| [`file_search_example.py`](../file_search/file_search_example.py) | Cria um Vector Store e envia o documento com `upload_and_poll()`, aguardando o processamento da indexação. |
| [`file_search_query.py`](../file_search/file_search_query.py) | Reutiliza o Vector Store existente, realiza consultas com `file_search` e exibe a resposta, consultas realizadas, fragmentos recuperados, pontuações de relevância e citações. |
| [`file_search_cleanup.py`](../file_search/file_search_cleanup.py) | Script orientado para excluir o Vector Store e o arquivo original armazenado no serviço. Criação e execução ainda não confirmadas. |

### 6.1. Executar as práticas

Primeiro, crie e indexe o repositório:

```powershell
cd file_search
python file_search_example.py
```

Aguarde o status `completed` e copie o identificador retornado para a variável `vector_store_id` em `file_search_query.py`. Depois, execute:

```powershell
python file_search_query.py
```

Resultados validados:

- Auxílio home office de R$ 185,00 mensais.
- Reembolso de 90% das certificações Microsoft, limitado a R$ 1.200,00 por ano.
- Recuperação do documento de origem, consultas de pesquisa e citações do arquivo.

A propriedade `include=["file_search_call.results"]` solicita os resultados recuperados pela ferramenta. As citações são extraídas separadamente das anotações `file_citation`.

### 6.2. Limpeza dos recursos

Ao concluir os testes, configure no script `file_search_cleanup.py` os identificadores dos recursos criados exclusivamente para a prática e execute:

```powershell
python file_search_cleanup.py
cd ..
```

O script utiliza `vector_stores.delete()` e `files.delete()` para excluir os recursos no Azure. A exclusão é destrutiva para os recursos identificados, mas não remove o TXT local. Não execute se os recursos forem compartilhados ou ainda necessários. Depois da exclusão, a consulta exigirá um novo Vector Store com o documento indexado.

## 7. Function Calling — Chamada de Função

**Pasta planejada:** `function_calling/`.

Permite que o modelo solicite a execução de funções personalizadas, definidas pela aplicação. Diferentemente das ferramentas gerenciadas estudadas anteriormente, cabe à aplicação executar a função solicitada e devolver seu resultado ao modelo.

Conteúdo previsto: definição de funções com JSON Schema, identificação de chamadas, execução local, retorno de resultados e ciclo de chamada de ferramentas (Tool Calling Loop).

Os arquivos e instruções de execução serão documentados após a implementação. Não há exemplos práticos validados desta etapa até o momento.

## 8. Progresso da aula

| Conteúdo | Situação |
| --- | --- |
| Tools e Tool Choice | Concluído |
| Code Interpreter | Concluído e validado no Azure |
| Web Search | Concluído e validado no Azure |
| File Search | Implementação e consulta validadas no Azure |
| Limpeza dos recursos de File Search | Pendente de confirmação |
| Function Calling | Prática pendente |
| Tool Calling Loop | Prática pendente |
| Parallel Tool Calling | Teoria abordada |
| Revisão final | Pendente |

Esta página documenta o estado atual das práticas do repositório. As anotações definitivas de estudo serão consolidadas ao término da aula.
