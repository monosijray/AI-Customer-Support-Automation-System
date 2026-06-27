# supervisor.py

def supervisor_agent(state):

    response = state.get("response", "")

    docs = state.get("retrieved_docs", [])

    approval_required = state.get("approval_required", False)

    approved = state.get("approved", True)


    # If approval was needed but denied
    if approval_required and not approved:

        state["response"] = (
            "Your request requires supervisor approval "
            "and was not approved at this time."
        )

        return state


    # Build context section
    context = ""

    if docs:

        context = docs[0]


    final_response = f"""

ABC Technologies Support


{response}


Relevant Information


{context}


Thank you for contacting ABC Technologies.

"""


    state["response"] = final_response


    return state