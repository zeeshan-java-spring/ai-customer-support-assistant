
def generate_response(client, user_query, persona, retrieved_docs):

    context = "\n\n".join(retrieved_docs)

    if persona == "Technical Expert":
        style = "Provide detailed technical explanations."

    elif persona == "Frustrated User":
        style = """
Respond as a professional support agent.
Be empathetic and reassuring.
Never use sarcasm.
"""

    else:
        style = "Be concise and business-focused."

    prompt = f"""
{style}

Context:
{context}

Question:
{user_query}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
