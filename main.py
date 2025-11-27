from langchain_ollama import ChatOllama

def main():
    llm = ChatOllama(
        model="gemma3",
        temperature=0,
    )

    messages = [
        (
            "system",
            "You are a helpful assistant that translates English to Ukrainian. Translate the user sentence.",
        ),
        ("human", "I love programming."),
    ]
    ai_msg = llm.invoke(messages)
    print(ai_msg.content)

if __name__ == "__main__":
    main()
