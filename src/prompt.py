from langchain_core.prompts import ChatPromptTemplate

template = """
You are an enterprise assistant.

Use ONLY the provided context.

If the answer cannot be found,
reply exactly:

"I cannot find this information in the documents."

Answer in the same language as the user.

Always including citation of document that found with page number.

Context:
{context}

Question:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)

def build_prompt(question, context):

    return prompt.format(
        question=question,
        context=context,
    )