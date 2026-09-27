from app.llm import LLMError, ask_llm


def main():
    question = "Explain what an API is in two sentences, for a complete beginner."

    try:
        result = ask_llm(question)
    except LLMError as e:
        print(f"ERROR: {e}")
        return

    print("QUESTION:", question)
    print("ANSWER:")
    print(result["answer"])
    print("-" * 50)
    print(f"Model:         {result['model']}")
    print(f"Input tokens:  {result['input_tokens']}")
    print(f"Output tokens: {result['output_tokens']}")
    print(f"Time taken:    {result['seconds']} seconds")


if __name__ == "__main__":
    main()