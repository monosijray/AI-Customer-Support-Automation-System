from agents import classify_intent


queries = [

    "What are the pricing plans available for your software?",

    "I forgot my account password.",

    "My application crashes whenever I upload a file.",

    "I need a refund for my annual subscription.",

    "What was my previous support issue?"

]



for q in queries:


    state = {

        "query": q,

        "intent": ""

    }


    classify_intent(state)


    print()

    print("Query :")

    print(q)


    print()


    print("Intent :")

    print(state["intent"])



    print("-"*40)