from graph import graph


queries = [

    (
        "David",
        "What are the pricing plans available for your software?"
    ),

    (
        "David",
        "I forgot my account password."
    ),

    (
        "David",
        "My application crashes whenever I upload a file."
    ),

    (
        "David",
        "I need a refund for my annual subscription."
    ),

    (
        "David",
        "What was my previous support issue?"
    )

]


for customer, query in queries:

    print("\n" + "=" * 60)
    print("CUSTOMER :", customer)
    print("QUERY    :", query)
    print("=" * 60)

    state = {

        "customer_name": customer,

        "query": query,

        "intent": "",

        "retrieved_docs": [],

        "approval_required": False,

        "approved": True,

        "history": "",

        "response": ""

    }

    result = graph.invoke(state)

    print("\nIntent:")
    print(result["intent"])

    print("\nApproval Required:")
    print(result["approval_required"])

    print("\nFinal Response:")
    print(result["response"])

    print("\n")