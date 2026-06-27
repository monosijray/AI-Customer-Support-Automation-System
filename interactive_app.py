from langchain_ollama import ChatOllama

from rag import retrieve
from memory import save_memory, recall_memory


llm = ChatOllama(

    model="qwen2.5:3b"

)


print("=" * 60)
print("ABC TECHNOLOGIES AI SUPPORT ASSISTANT")
print("=" * 60)
print("Type 'exit' to quit")
print()


customer_name = input(

    "Customer Name : "

)


while True:

    print()

    query = input(

        "Customer Query : "

    )

    query_lower = query.lower()


    if query_lower == "exit":

        print()

        print(

            "Goodbye!"

        )

        break

    if any(word in query_lower for word in ["payment", "refund", "invoice", "billing"]):
        department = "Billing"
    elif any(word in query_lower for word in ["password", "account", "profile"]):
        department = "Account"
    elif any(word in query_lower for word in ["error", "crash", "install", "login", "configuration"]):
        department = "Technical Support"
    else:
        department = "Sales"


    if "previous support issue" in query_lower:

        previous = recall_memory(

            customer_name

        )


        print()

        print(

            "AI Response:\n"

        )

        print(

            previous

        )

        continue


    docs = retrieve(

        query

    )


    context = "\n\n".join(

        docs

    )


    prompt = f"""
You are an AI Customer Support Assistant for ABC Technologies.

You are working in the {department} department.

Customer Name:
{customer_name}

Customer Query:
{query}

Knowledge Base:
{context}

Instructions:

- Answer ONLY using the provided knowledge base.
- Keep the response professional, concise, and easy to read.
- DO NOT repeat the customer's query.
- DO NOT explain your reasoning.
- DO NOT include headings such as "Customer Query", "Response", or "Additional Information".
- DO NOT mention the knowledge base.
- Use bullet points only when listing steps.
- End with a polite closing sentence.

Format your response like this:

Hello <Customer Name>,

<Short answer>

If steps are needed:
• Step 1
• Step 2
• Step 3

Thank you for contacting ABC Technologies.

If the knowledge base does not contain enough information, politely state that the information is unavailable and recommend contacting the appropriate department.
"""


    response = llm.invoke(

        prompt

    )


    save_memory(

        customer_name,

        query

    )


    print()

    print(

        "AI Response:\n"

    )


    print(

        response.content

    )
