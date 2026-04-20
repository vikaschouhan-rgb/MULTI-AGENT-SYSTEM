def supervisor_node(state):

    # print("Supervisor analyzing request")

    # Just pass state forward
    return state


def supervisor_router(state):

    user_input = state["messages"][-1].lower()

    if "error" in user_input or "code" in user_input:
        return "coding_agent"

    elif "explain" in user_input or "what" in user_input:
        return "research_agent"

    else:
        return "general_agent"