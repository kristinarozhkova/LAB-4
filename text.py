import ollama

def generate(model, prompt):
    response = ollama.generate(
        model=model,
        prompt=prompt
    )
    return response["response"]


def main():
    models = ["qwen3.5:4b", "nemotron-3-nano:4b"]

    prompt = "Поясни простими словами що таке машинне навчання"

    with open("generate_results.txt", "w", encoding="utf-8") as f:
        for model in models:
            print(f"\nMODEL: {model}")
            answer = generate(model, prompt)

            print(answer)

            f.write(f"===== {model} =====\n")
            f.write(answer + "\n\n")

    print("\nРезультати збережено у generate_results.txt")


if __name__ == "__main__":
    main()