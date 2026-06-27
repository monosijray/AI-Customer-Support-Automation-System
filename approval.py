# approval.py

HIGH_RISK_KEYWORDS = [

    "refund",

    "cancel subscription",

    "subscription cancellation",

    "account closure",

    "close my account",

    "compensation",

    "escalate",

    "management"

]


def approval_check(state):

    query = state["query"].lower()


    state["approval_required"] = False
    state["approved"] = True


    for keyword in HIGH_RISK_KEYWORDS:

        if keyword in query:

            state["approval_required"] = True
            state["approved"] = False

            break


    return state



def human_approval(state):

    if not state["approval_required"]:
        return state


    print("\n==============================")
    print(" HUMAN SUPERVISOR REVIEW ")
    print("==============================")

    print("\nCustomer Query:\n")
    print(state["query"])


    decision = input(
        "\nApprove request? (y/n): "
    ).strip().lower()


    state["approved"] = decision == "y"


    return state