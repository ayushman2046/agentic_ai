# app/agents/agent_one.py
from app.langchain.invoke_langchain import create_prompt_template, invoke_langchain

class AgentOne:
    def __init__(self, state):
        """
        AgentOne handles both:
        - Planning subtasks from user query
        - Aggregating results into a final answer
        """
        self.state = state

    def plan_subtasks(self):
        """Break user query into subtasks."""
        user_query = self.state.get("user_query")
        if not user_query:
            raise ValueError("No user query found in state.")

        system_prompt = "You are a helpful assistant that breaks queries into few subtask so that it is easy to handle but do not make it more complex."
        prompt = """Break the following query into small few subtasks and just return the substasks nothing else and task should not be unnecessarily many more.
        
        Instruction:
            1. Do not unnecessarily break into many subtasks, keep minimum tasks which are different and not overlapping.
        
        :\n\nQuery: {user_query}"""

        prompt_template = create_prompt_template(
            template_string=prompt,
            sys_prompt=system_prompt,
        )

        input_vars = {
            "user_query": user_query,
            "temperature": 1
        }

        subtasks_str = invoke_langchain(prompt_template, input_vars).content

        print("value is here", subtasks_str)

        # Convert to clean list
        subtask_list = [
            task.strip().lstrip("0123456789. ")
            for task in subtasks_str.split("\n")
            if task.strip()
        ]

        self.state.update("subtasks", subtask_list)
        return self.state.get_all()


    def aggregate_results(self):
        """Aggregate AgentTwo's results into a final answer."""
        user_query = self.state.get("user_query")
        results = self.state.get("results", [])

        final = []
        for i in results:
            final.append(i['output'])

        sys_prompt = "You are a helpful assistant that combines subtask results into a final answer."
        prompt = """
        Subtask results:
        {final}
        Intruction:
            1. Provide a concise, clear final answer.
            2. Keep it in a single paragraph.
        """

        prompt_template = create_prompt_template(
            template_string=prompt,
            sys_prompt=sys_prompt
        )

        input_vars = {
            "user_query": user_query,
            "final": final,
            "temperature": 1
        }

        final_answer = invoke_langchain(prompt_template, input_vars).content
        self.state.update("final_answer", final_answer.strip())
        return self.state.get_all()  
