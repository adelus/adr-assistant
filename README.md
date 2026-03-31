# ADR Assistant

An AI-powered web application that helps software architects generate and manage Architecture Decision Records (ADRs). It uses Azure OpenAI to intelligently generate multiple architecture options based on your context, constraints, and requirements, then matches them against a library of known architecture patterns.

## Features

- **AI-Powered ADR Generation**: Provide context, problem statement, budget, timeline, tech stack, and NFRs — get multiple architecture options with pros, cons, and complexity ratings
- **Pattern Matching**: Retrieves relevant architecture patterns from the database and incorporates them into AI-generated recommendations
- **ADR Management**: Create, view, list, and delete architecture decision records
- **Admin Interface**: Manage architecture patterns, tech stacks, and NFR templates
- **Multi-Language Support**: Localized UI with 10+ languages via i18next

## Architecture

```
┌──────────────────────────────┐
│   Frontend (React/TypeScript)│
│   Fluent UI + Vite           │
└──────────┬───────────────────┘
           │ REST API
           ▼
┌──────────────────────────────┐
│   Backend (Python/Quart)     │
│   Async + Gunicorn/Hypercorn │
└──────┬──────────┬────────────┘
       │          │
       ▼          ▼
┌────────────┐ ┌───────────────┐
│Azure OpenAI│ │Azure Cosmos DB│
│GPT-4.1-mini│ │ADRs, Patterns │
└────────────┘ └───────────────┘
```

## Azure Services Used

| Service | Purpose |
|---------|---------|
| Azure Container Apps | Host the application (default) |
| Azure Container Registry | Store container images |
| Azure Cosmos DB | Store ADRs, patterns, tech stacks, NFR templates |
| Azure OpenAI | Generate architecture options (GPT-4.1-mini) |
| Azure Monitor / App Insights | Logging and telemetry |
| Azure Blob Storage | File storage |

## Prerequisites

- [Azure Developer CLI (azd)](https://aka.ms/azure-dev/install)
- [Python 3.10+](https://www.python.org/downloads/)
- [Node.js 20+](https://nodejs.org/download/)
- [Git](https://git-scm.com/downloads)
- An Azure account with permissions to create resources (see [Azure account requirements](#azure-account-requirements))

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/<your-org>/adr-assistant.git
cd adr-assistant
```

### 2. Authenticate with Azure

```bash
azd auth login
```

### 3. Create a new environment

```bash
azd env new <environment-name>
```

### 4. Deploy to Azure

```bash
azd up
```

This provisions all Azure resources (Cosmos DB, OpenAI, Container Apps, etc.) and deploys the application. You will be prompted to select a region.

After deployment completes, the application URL is printed to the console.

### Redeploying

If you only changed application code (in `app/`):

```bash
azd deploy
```

If you changed infrastructure (in `infra/` or `azure.yaml`):

```bash
azd up
```

## Local Development

After a successful `azd up` deployment:

```bash
# Mac/Linux
./app/start.sh

# Windows
./app/start.ps1
```

Then navigate to `http://127.0.0.1:50505`.

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `ADMIN_PASSWORD` | Yes | Password for admin login |
| `AZURE_OPENAI_SERVICE` | Yes | Azure OpenAI service name |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | No | Model deployment name (default: `gpt-4.1-mini`) |
| `AZURE_OPENAI_API_VERSION` | No | API version (default: `2024-10-21`) |
| `AZURE_COSMOSDB_ACCOUNT` | Yes | Cosmos DB account name |
| `AZURE_COSMOSDB_ENDPOINT` | Yes | Cosmos DB endpoint URL |
| `NUM_OPTIONS_TO_GENERATE` | No | Number of architecture options to generate (default: `4`) |
| `NUM_PATTERNS_TO_INCLUDE` | No | Number of patterns to include in prompt (default: `5`) |
| `OPENAI_TEMPERATURE` | No | Model temperature 0.0-1.0 (default: `0.7`) |
| `OPENAI_MAX_TOKENS` | No | Max response tokens (default: `4000`) |

## Azure Account Requirements

Your Azure account must have:

- `Microsoft.Authorization/roleAssignments/write` permissions (e.g., [Role Based Access Control Administrator](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles#role-based-access-control-administrator-preview), [User Access Administrator](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles#user-access-administrator), or [Owner](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles#owner))
- `Microsoft.Resources/deployments/write` permissions at the subscription level

## Clean Up

```bash
azd down
```

This deletes the resource group and all Azure resources.

## Project Structure

```
app/
├── backend/           # Python/Quart API server
│   ├── main.py        # API endpoints
│   ├── database.py    # Cosmos DB operations
│   ├── config.py      # Configuration
│   ├── auth.py        # Admin authentication
│   ├── patterns.py    # Pattern matching
│   └── prompts/       # Prompty templates
└── frontend/          # React/TypeScript UI
    └── src/
        ├── pages/adr/ # ADR pages (create, manage, view)
        └── api/       # API client

infra/                 # Bicep infrastructure-as-code
scripts/               # Deployment helper scripts
```

## License

See [LICENSE](LICENSE).
