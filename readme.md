# Agentic AI Workflow

A modular agent-based system that processes complex user queries by breaking them into subtasks, executing them (with real-time tool integration), and aggregating results into a final answer. Built with **LangGraph**, **LLMs** (OpenAI GPT models), and custom Python tools.

---

## Features

- **Multi-Agent Workflow**  
  - **AgentOne:** Plans subtasks and aggregates results.  
  - **AgentTwo:** Executes subtasks using LLMs and optional tools.

- **Dynamic Tool Integration**  
  - Tools like `WeatherTool` and `WikiTool` can be automatically invoked based on task requirements.  
  - Supports public APIs (e.g., `wttr.in`) for real-time data without requiring an API key.

- **Real-Time LLM Execution**  
  - Uses OpenAI GPT-5 for task planning, summarization, and tool selection.

- **How to Run**  
  1. Prepare your environment with necessary Python packages and API keys (OpenAI).  
  2. Instantiate the workflow with a user query.  
  3. The agents will automatically plan, execute, and aggregate subtasks.

---


## Notes

- Tools are automatically selected by AgentTwo for each subtask if applicable.  
- The workflow ensures real-time data fetching and aggregation in a single, seamless response.  
- No code blocks or separate files are needed—everything is explained inline.

You can query the multi-agent workflow using the `/run-agentic` endpoint. The workflow breaks down your query into subtasks, executes them, and aggregates the results.

```bash
curl --location 'http://127.0.0.1:8000/run-agentic' \
--header 'Content-Type: application/json' \
--data '{"user_query": "When did 2nd world war happen and which country fought in it"}'

```
### Example Response:
{
  "final_state": {
    "final_answer": "The Second World War began on September 1, 1939, and concluded on September 2, 1945, involving two major alliances: the Allies, which included the United States, Soviet Union, United Kingdom, China, and Free French Forces, and the Axis powers, consisting of Germany, Italy (until 1943), and Japan. Other nations also participated by being occupied or contributing to the war efforts, but these were the primary countries involved in the conflict.",
    "results": [
      {
        "task": "Identify the start and end dates of the Second World War.",
        "output": "The Second World War started on September 1, 1939, and ended on September 2, 1945."
      },
      {
        "task": "List the main countries that participated in the Second World War.",
        "output": "The main countries that participated in the Second World War (1939-1945) can be divided into two major alliances: the Allies and the Axis powers.\n\n### Allies:\n1. **United States**\n2. **Soviet Union**\n3. **United Kingdom**\n4. **China**\n5. **France** (Free French Forces after the fall of France in 1940)\n\n### Axis:\n1. **Germany**\n2. **Italy** (until 1943 when it joined the Allies)\n3. **Japan**\n\nOther nations also played significant roles, either by being occupied, having governments-in-exile, or contributing troops and resources to the war efforts, but the above countries were the main participants in the conflict."
      }
    ],
    "subtasks": [
      "Identify the start and end dates of the Second World War.",
      "List the main countries that participated in the Second World War."
    ],
    "user_query": "When did 2nd world war happen and which country fought in it"
  },
  "status": "success"
}