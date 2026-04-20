# def main():
#     print("Hello from multi-agent-system!")


# if __name__ == "__main__":
#     main()


from langgraph.graph import StateGraph, END

from state import AgentState

from supervisor import supervisor_node, supervisor_router

from agents.coding_agent import coding_agent
from agents.research_agent import research_agent
from agents.general_agent import general_agent


workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("supervisor", supervisor_node)

workflow.add_node("coding_agent", coding_agent)
workflow.add_node("research_agent", research_agent)
workflow.add_node("general_agent", general_agent)


# Conditional routing
workflow.add_conditional_edges(
    "supervisor",
    supervisor_router,
    {
        "coding_agent": "coding_agent",
        "research_agent": "research_agent",
        "general_agent": "general_agent",
    }
)

# End edges
workflow.add_edge("coding_agent", END)
workflow.add_edge("research_agent", END)
workflow.add_edge("general_agent", END)

workflow.set_entry_point("supervisor")

app = workflow.compile()


while True:

    user_input = input("You: ")

    result = app.invoke({
        "messages": [user_input]
    })

    print("AI:", result["messages"][-1])