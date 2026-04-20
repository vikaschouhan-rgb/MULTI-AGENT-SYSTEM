def research_agent(state):
    print("Research Agent handling request")

    response = "Here is the explanation you requested."

    return {
        "messages": state["messages"] + [response]
    }