# def coding_agent(state):
#     # print("Coding Agent handling request")

#     response = "I can help fix your code."

#     return {
#         "messages": state["messages"] + [response]
#     }


# from llm import call_llm


# def coding_agent(state):

#     user_input = state["messages"][-1]

#     print("Coding Agent handling request")

#     response = call_llm(
#         f"Help fix this coding issue:\n{user_input}"
#     )

#     return {
#         "messages": state["messages"] + [response]
#     }


from llm import call_llm
from memory import add_to_memory, get_memory


def coding_agent(state):

    print("Coding Agent handling request")

    user_input = state["messages"][-1]

    history = get_memory()

    prompt = f"""
Conversation history:
{history}

User:
{user_input}
"""

    response = call_llm(prompt)

    add_to_memory(user_input)
    add_to_memory(response)

    return {
        "messages": state["messages"] + [response]
    }