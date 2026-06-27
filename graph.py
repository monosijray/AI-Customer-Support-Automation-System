from langgraph.graph import StateGraph
from langgraph.graph import START, END

from state import CustomerState

from agents import (
    classify_intent,
    sales_agent,
    billing_agent,
    technical_agent,
    account_agent
)

from approval import (
    approval_check,
    human_approval
)

from supervisor import supervisor_agent

from rag import retrieve

from memory import (
    save_memory,
    recall_memory
)

#-------------------------------------------------------------------
#RAG NODE
#-------------------------------------------------------------------

def rag_node(state):

    docs = retrieve(
        state["query"]
    )

    state["retrieved_docs"] = docs

    return state

#-------------------------------------------------------------------
#MEMORY NODE
#-------------------------------------------------------------------

def memory_node(state):

    if state["intent"] == "Memory":

        previous = recall_memory(
            state["customer_name"]
        )

        state["response"] = (

            f"Your previous support issue was:\n\n"

            f"{previous}"

        )

        return state


    save_memory(

        state["customer_name"],

        state["query"]

    )


    return state

#-------------------------------------------------------------------
#ROUTER
#-------------------------------------------------------------------

def router(state):

    return state["intent"]

#-------------------------------------------------------------------
#BUILD GRAPH
#-------------------------------------------------------------------

builder = StateGraph(CustomerState)

#-------------------------------------------------------------------
#ADD NODE
#-------------------------------------------------------------------

builder.add_node(

    "classifier",

    classify_intent

)


builder.add_node(

    "sales",

    sales_agent

)


builder.add_node(

    "billing",

    billing_agent

)


builder.add_node(

    "technical",

    technical_agent

)


builder.add_node(

    "account",

    account_agent

)


builder.add_node(

    "rag",

    rag_node

)


builder.add_node(

    "approval",

    approval_check

)


builder.add_node(

    "human",

    human_approval

)


builder.add_node(

    "supervisor",

    supervisor_agent

)


builder.add_node(

    "memory",

    memory_node

)

#-------------------------------------------------------------------
#ENTRY NODE
#-------------------------------------------------------------------

builder.add_edge(

    START,

    "classifier"

)

#-------------------------------------------------------------------
#CONDITIONAL ROUTING
#-------------------------------------------------------------------

builder.add_conditional_edges(

    "classifier",

    router,

    {


        "Sales":

        "sales",



        "Billing":

        "billing",



        "Technical":

        "technical",



        "Account":

        "account",



        "Memory":

        "memory"

    }

)

#-------------------------------------------------------------------
#DEPARTMENTAL FLOW
#-------------------------------------------------------------------

#SALES
builder.add_edge(

    "sales",

    "rag"

)

#BILLING
builder.add_edge(

    "billing",

    "rag"

)

#TECHNICAL
builder.add_edge(

    "technical",

    "rag"

)

#ACCOUNT
builder.add_edge(

    "account",

    "rag"

)


builder.add_edge(

    "rag",

    "approval"

)



builder.add_edge(

    "approval",

    "human"

)



builder.add_edge(

    "human",

    "supervisor"

)



builder.add_edge(

    "supervisor",

    "memory"

)

#-------------------------------------------------------------------
#END NODES
#-------------------------------------------------------------------

builder.add_edge(

    "memory",

    END

)

# Compile graph
graph = builder.compile()

# -------------------------------------------------------------------
# TEST GRAPH
# -------------------------------------------------------------------

if __name__ == "__main__":

    state = {

        "customer_name": "David",

        "query": "I need a refund for my annual subscription.",

        "intent": "",

        "retrieved_docs": [],

        "approval_required": False,

        "approved": True,

        "history": "",

        "response": ""

    }

    result = graph.invoke(state)

    print("\nFinal Response:\n")
    print(result["response"])