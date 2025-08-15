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
  - Uses OpenAI GPT-4o-mini for task planning, summarization, and tool selection.

---

## Example Usage

Query the multi-agent workflow using the `/run-agentic` endpoint:

```bash
curl --location 'http://127.0.0.1:8000/run-agentic' \
--header 'Content-Type: application/json' \
--data '{"user_query": "When did 2nd world war happen and which country fought in it"}'

Add openai-api-key in .env file to run the api. As per security purpose, it can't be pushed on git.

# Example Response
{
  "final_state": {
    "user_query": "When did 2nd world war happen and which country fought in it",
    "subtasks": [
      "Identify the start and end dates of the Second World War.",
      "List the main countries that participated in the Second World War."
    ],
    "results": [
      {
        "task": "Identify the start and end dates of the Second World War.",
        "output": "The Second World War started on September 1, 1939, and ended on September 2, 1945."
      },
      {
        "task": "List the main countries that participated in the Second World War.",
        "output": "Allies: United States, Soviet Union, United Kingdom, China, France (Free French Forces after 1940); Axis: Germany, Italy (until 1943), Japan"
      }
    ],
    "final_answer": "The Second World War began on September 1, 1939, and concluded on September 2, 1945, involving two major alliances: the Allies (United States, Soviet Union, United Kingdom, China, Free French Forces) and the Axis powers (Germany, Italy until 1943, Japan). Other nations also participated, but these were the primary countries involved."
  },
  "status": "success"
}
