def general_agent(state):
    print("General Agent handling request")

    response = "Hello! How can I help?"

    return {
        "messages": state["messages"] + [response]
    }