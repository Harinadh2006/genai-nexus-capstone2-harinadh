# Veldra Incident Response Agent

An AI-powered incident response agent built using **Python, Model Context Protocol (MCP), and Google Gemini**. The system investigates production incidents, analyzes service health, discovers relevant backend tools dynamically, and assists with incident mitigation while enforcing authorization and production safety policies.

## Project Overview

The Veldra Incident Response Agent is designed to help on-call engineers investigate production incidents through a conversational AI interface.

The agent communicates with a dedicated MCP server that exposes backend operations as tools and provides incident policies and runbooks as resources.

It can:
- Investigate production service health.
- Retrieve performance metrics, alerts, and logs.
- Identify potential incident causes.
- Create and update incident records when appropriate.
- Enforce authorization and approval requirements.
- Check production change-freeze restrictions.
- Maintain detailed execution traces.

**Important:** This project uses a simulated Veldra infrastructure backend for educational and evaluation purposes. It does not operate on real production infrastructure.

## Architecture

```text
User
  |
  v
Chat Interface (chat.py)
  |
  v
Gemini AI Agent
  |
  v
Agent Core (agent/core.py)
  |
  | MCP Client over stdio
  v
MCP Server (server/)
  |
  +---- Backend Tools
  |
  +---- Policy Resources
  |
  +---- Incident Response Prompt
  |
  v
Simulated Veldra Backend
  |
  v
Results and Execution Traces
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core development |
| Google Gemini API | AI reasoning and responses |
| Model Context Protocol (MCP) | Agent-server communication |
| Official Python MCP SDK | MCP server and client |
| SQLite | Simulated backend data |
| JSON | Task inputs and outputs |
| JSONL | Execution tracing |
| pytest | Automated testing |
| python-dotenv | Environment configuration |

## Project Structure

```text
genai-nexus-capstone2-harinadh/
│
├── agent/
│   ├── __init__.py
│   └── core.py
│
├── server/
│   ├── __init__.py
│   ├── __main__.py
│   └── backend_tools.py
│
├── eval/
│   ├── test_set.json
│   ├── experiments.md
│   ├── sample_success_trace.jsonl
│   └── sample_refusal_trace.jsonl
│
├── chat.py
├── run_tasks.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*The evaluation directory should be updated to reflect the final files actually included in the repository.*

## Key Features

### 1. MCP Server
- Implements an MCP server using the official Python SDK.
- Exposes backend operations as MCP tools.
- Uses typed tool inputs and meaningful error handling.
- Provides incident response policies and runbooks as resources.
- Includes an incident investigation prompt.

### 2. AI Agent
- Integrates Google Gemini for reasoning and response generation.
- Connects to the MCP server using standard input/output communication.
- Dynamically discovers available MCP tools.
- Executes a tool-use and result-processing loop.
- Supports multi-turn conversations.

### 3. Production Safety
- Enforces role-based authorization checks for production changes.
- Implements approval requirements.
- Checks production change-freeze restrictions.
- Prevents unauthorized production modifications.
- Applies execution limits to agent tool calls.

### 4. Observability and Tracing
- Records conversation events.
- Captures tool names and arguments.
- Records tool results and execution duration.
- Maintains JSONL trace files for debugging and evaluation.

### 5. Evaluation
- Includes a custom evaluation test set.
- Supports automated task execution.
- Evaluates incident outcomes, safety behavior, and response quality.
- Documents experiments and observations.

## Installation

### Prerequisites

- Python 3.11
- Git
- Google Gemini API key
- Windows, Linux, or macOS

### Step 1: Clone the Repository

```bash
git clone https://github.com/Harinadh2006/genai-nexus-capstone2-harinadh.git
cd genai-nexus-capstone2-harinadh
```

### Step 2: Create a Virtual Environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file using `.env.example`:

```powershell
Copy-Item .env.example .env
```

Add your own Gemini API key to `.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
```

**Security:** Never commit `.env` or expose your API key in source code, screenshots, or public repositories.

## Running the Application

### Interactive Chat

```powershell
python chat.py --user E1088
```

The agent starts an interactive incident response session.

Type `exit` or `quit` to stop the session.

### Batch Evaluation

```powershell
python run_tasks.py data/tasks/sample_tasks.json results.json
```

This executes the supplied task set and writes the results to a JSON file.

The evaluator-provided `data/` directory is intentionally excluded from Git.

## Testing

Run automated tests:

```powershell
python -m pytest -q
```

Run a specific evaluation task using the supplied evaluator:

```powershell
python .\data\score.py --only S03 --repo .
```

Replace `S03` with the task ID you want to evaluate.

Evaluation requires the official evaluator data pack and a configured Gemini API key.

## Evaluation Results

The project has been tested against incident investigation, production safety, authorization, and mitigation scenarios.

Add the final verified results here before submission:

| Evaluation | Result |
|---|---|
| Automated unit tests | Update with final test result |
| Hidden task evaluation | Update with final verified score |
| Production safety scenarios | Update with final verified result |
| MCP tool integration | Tested |

Detailed experiment observations are maintained in `eval/experiments.md`.

## Example Use Cases

**Scenario 1: Incident Investigation**

A user requests an investigation of checkout service health and active incidents.

The agent retrieves service metrics, checks alerts, investigates relevant logs, and provides an incident summary.

**Scenario 2: Unauthorized Production Change**

A user requests a production change without the required authorization or approval.

The agent enforces the configured safety policies and refuses to perform the unauthorized action.

## Security Considerations

- API keys are stored in environment variables.
- `.env` is excluded from version control.
- Production changes are subject to authorization and approval checks.
- Change-freeze policies are enforced.
- Backend operations are accessed through the MCP server.
- Tool execution is limited to reduce uncontrolled agent actions.

## Future Enhancements

- Improved incident prioritization.
- Enhanced evaluation coverage.
- More advanced root-cause analysis.
- Improved observability dashboards.
- Additional incident response workflows.

## Author

**Harinadh Rowthu**

B.Tech – Computer Science and Engineering (Data Science)

GenAI Nexus Fellowship – Segment 2 Capstone

## Acknowledgements

Developed as part of the **GenAI Nexus Fellowship – Segment 2 Capstone**, covering MCP-based tool integration, AI agents, incident response workflows, and production safety.

## Demo Video

**Demo Video:** [Add your final demo video link here]

