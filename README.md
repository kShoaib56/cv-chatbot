# CV Chatbot

An AI-powered CV assistant that answers questions about a resume, suggests improvements, and keeps conversation history. The project combines Azure OpenAI for natural-language responses, Azure AI Search for CV retrieval, and Azure Cosmos DB for persistent chat memory.

## Features

- Answers questions using CV content retrieved from Azure AI Search
- Provides professional CV review and improvement suggestions
- Stores user and assistant messages in Azure Cosmos DB
- Uses environment-based configuration for secrets and cloud resources
- Simple command-line interface for local testing

## Tech Stack

- Python
- Azure OpenAI
- Azure AI Search
- Azure Cosmos DB

## Project Structure

```text
cv-chatbot/
|-- main.py
|-- config.py
|-- requirements.txt
|-- services/
|   |-- cosmos_service.py
|   |-- openai_service.py
|   `-- search_service.py
`-- utils/
    `-- helpers.py
```

## Getting Started

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file:

```bash
copy .env.example .env
```

Then update `.env` with your Azure resource values:

```env
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_DEPLOYMENT=
AZURE_OPENAI_API_VERSION=2023-05-15

AZURE_SEARCH_ENDPOINT=
AZURE_SEARCH_KEY=
AZURE_SEARCH_INDEX=

COSMOS_CONNECTION_STRING=
COSMOS_DATABASE_NAME=
COSMOS_CONTAINER_NAME=
```

### 4. Run the chatbot

```bash
python main.py
```

## Security

Never commit `.env` or real cloud credentials. This repository includes `.env.example` as a safe template only. For production deployments, store secrets in Azure Key Vault or another managed secret store.

## Future Improvements

- Add a web interface with Streamlit or FastAPI
- Support file upload and CV parsing
- Add automated tests for service wrappers
- Improve session handling for multiple users
