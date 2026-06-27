from approval import approval_check
from approval import human_approval


state = {

    "query":
    "I need a refund for my annual subscription.",


    "approval_required": False,


    "approved": True

}


approval_check(state)

print()

print("Approval Required :")

print(state["approval_required"])


print()

print("Approved :")

print(state["approved"])



human_approval(state)


print()

print("Final Status")

print(state)