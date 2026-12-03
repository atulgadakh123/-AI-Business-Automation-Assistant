
import ollama


def chatbot_response(question: str):

    try:
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "system",
                    "content": """
                    You are an AI Business Assistant.
                    Answer business-related and course-related
                    questions clearly and simply.
                    """
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        return f"Error: {str(e)}"
