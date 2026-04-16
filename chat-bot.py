import ollama

def chat(model, question):
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response["message"]["content"]


def main():
    models = ["qwen3.5:4b", "nemotron-3-nano:4b"]

    question = "Що таке штучний інтелект?"

    with open("chat_results.txt", "w", encoding="utf-8") as f:
        for model in models:
            print(f"\nMODEL: {model}")
            answer = chat(model, question)

            print(answer)

            f.write(f"===== {model} =====\n")
            f.write(answer + "\n\n")

    print("\nРезультати збережено у chat_results.txt")


if __name__ == "__main__":
    main()