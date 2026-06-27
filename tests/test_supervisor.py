from supervisor import supervisor_agent

state = {

    "query": "I need a refund for my annual subscription.",

    "response": "Billing Support is handling your request.",

    "approval_required": True,

    "approved": True,

    "retrieved_docs": [

        "Refund requests are reviewed on a case-by-case basis.\n"
        "All refund requests require approval from a human supervisor."

    ]

}

result = supervisor_agent(state)

print(result["response"])