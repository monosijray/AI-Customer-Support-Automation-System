# agents.py

def classify_intent(state):

    query = state["query"].lower()


    # Memory Queries
    if "previous support issue" in query:
        intent = "Memory"


    # Sales Queries
    elif any(word in query for word in [
        "price",
        "pricing",
        "plan",
        "subscription",
        "software cost"
    ]):
        intent = "Sales"


    # Billing Queries
    elif any(word in query for word in [
        "refund",
        "invoice",
        "payment",
        "billing"
    ]):
        intent = "Billing"


    # Account Queries
    elif any(word in query for word in [
        "password",
        "profile",
        "activate",
        "deactivate",
        "account"
    ]):
        intent = "Account"


    # Technical Queries
    elif any(word in query for word in [
        "crash",
        "error",
        "login",
        "configuration",
        "upload"
    ]):
        intent = "Technical"


    else:
        intent = "General"


    state["intent"] = intent

    return state

def sales_agent(state):

    state["response"] = (
        "Sales Support is handling your request."
    )

    return state




def billing_agent(state):

    state["response"] = (
        "Billing Support is handling your request."
    )

    return state




def technical_agent(state):

    state["response"] = (
        "Technical Support is handling your request."
    )

    return state




def account_agent(state):

    state["response"] = (
        "Account Support is handling your request."
    )

    return state

def route(state):

    return state["intent"]