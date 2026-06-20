
def should_escalate(query):

    escalation_keywords = [
        "refund",
        "legal",
        "lawsuit",
        "complaint",
        "chargeback",
        "cancel subscription"
    ]

    query = query.lower()

    for keyword in escalation_keywords:
        if keyword in query:
            return True

    return False
