import json
from app.langchain.invoke_langchain import create_prompt_template, invoke_langchain

class AgentTwo:
    def __init__(self, state, tools=None):
        """
        Agent Two takes an AgentState object and optional tools.
        Tools are a list of objects, each with:
        - name: str
        - description: str
        - run(arg): function to execute
        """
        self.state = state
        self.tools = tools or []

    def execute_subtasks(self):
        """
        Processes each subtask using either:
        1. A suitable tool (determined by LLM)
        2. The LLM itself if no tool is needed
        Stores results in state as a list.
        """
        subtasks = self.state.get("subtasks")
        if not subtasks:
            raise ValueError("No subtasks found in state.")

        # Use a list to store results
        results = self.state.get("results", [])

        tool_descriptions = "\n".join([f"- {t.name}: {t.description}" for t in self.tools])

        for task in subtasks:
            #  Tool selection prompt
            tool_prompt = """
                You are an intelligent assistant.
                Task: {task}

                Available tools:
                {tool_descriptions}

                Instructions:
                - If a tool is suitable, respond in JSON:
                  {{ "tool": "<tool_name>", "arg": "<argument>" }}
                - If no tool is needed, respond: {{ "tool": "none" }}
            """

            tool_prompt_template = create_prompt_template(
                template_string=tool_prompt,
                sys_prompt="You are a meta-tool selector."
            )

            llm_response = invoke_langchain(tool_prompt_template, {
                "task": task,
                "tool_descriptions": tool_descriptions,
                "temperature": 1
            }).content

            try:
                tool_choice = json.loads(llm_response)
            except json.JSONDecodeError:
                tool_choice = {"tool": "none"}

            #  Run selected tool
            if tool_choice.get("tool") != "none":
                selected_tool = next((t for t in self.tools if t.name == tool_choice["tool"]), None)
                if selected_tool:
                    arg = tool_choice.get("arg")
                    task_output = selected_tool.run(arg)
                    results.append({"task": task, "output": task_output.strip()})
                    continue

            #  Run LLM for task
            prompt = f"""
                You are an intelligent assistant.
                Perform the following task and return the answer clearly.
                Instructions:
                    1. If you do not get real-time data try to access some public API (e.g., OpenWeatherMap, Wikipedia).
                Task: {task}
            """

            prompt_template = create_prompt_template(
                template_string=prompt,
                sys_prompt="You are a capable AI agent that can execute diverse tasks."
            )

            task_result = invoke_langchain(prompt_template, {
                "task": task,
                "llm": "openai",
                "llm_model": "gpt-4o-mini",
                "temperature": 1
            }).content

            results.append({"task": task, "output": task_result.strip()})

        self.state.update("results", results)
        return self.state.get_all()
