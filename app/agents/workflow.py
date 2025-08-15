from langgraph.graph import StateGraph
from app.agents.state import AgentState
from app.agents.agent_one import AgentOne
from app.agents.agent_two import AgentTwo
from app.tools.weather_tool import WeatherTool
from app.tools.wiki_tool import WikiTool

def build_workflow():
    """
    LangGraph workflow: AgentOne(plan) -> AgentTwo(execute) -> AgentOne(aggregate)
    """
    graph = StateGraph(dict)  # Graph state type must be dict

    # --- Node 1: Plan subtasks ---
    def plan_node(state_dict: dict):
        state = AgentState()
        state._state = state_dict  # populate state from incoming dict
        agent_one = AgentOne(state)
        agent_one.plan_subtasks()
        return state.get_all()  # return dict

    # --- Node 2: Execute subtasks ---
    def execute_node(state_dict: dict):
        state = AgentState()
        state._state = state_dict
        tools = [WeatherTool(), WikiTool()]
        agent_two = AgentTwo(state, tools=tools)
        agent_two.execute_subtasks()
        return state.get_all()

    # --- Node 3: Aggregate final answer ---
    def aggregate_node(state_dict: dict):
        state = AgentState()
        state._state = state_dict
        agent_one = AgentOne(state)
        agent_one.aggregate_results()
        return state.get_all()

    # Add nodes
    graph.add_node("plan_subtasks", plan_node)
    graph.add_node("execute_subtasks", execute_node)
    graph.add_node("aggregate_results", aggregate_node)

    # Connect edges
    graph.set_entry_point("plan_subtasks")
    graph.add_edge("plan_subtasks", "execute_subtasks")
    graph.add_edge("execute_subtasks", "aggregate_results")
    graph.set_finish_point("aggregate_results")

    return graph.compile()


def run_workflow(user_query: str):
    """
    Run workflow with a plain dict state
    """
    initial_state = {"user_query": user_query}  # pass dict, not AgentState
    workflow = build_workflow()
    final_state = workflow.invoke(initial_state)
    return final_state  # already dict
