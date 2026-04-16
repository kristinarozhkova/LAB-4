import ollama

IMAGE_PATH = "image.jpg"

def multimodal(model, prompt, image_path):
    response = ollama.chat(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [image_path]
            }
        ]
    )
    return response["message"]["content"]


def main():
    models = ["qwen3.5:4b", "nemotron-3-nano:4b"]

    prompt = "Опиши що ти бачиш на зображенні"

    with open("multimodal_results.txt", "w", encoding="utf-8") as f:
        for model in models:
            print(f"\nMODEL: {model}")
            answer = multimodal(model, prompt, IMAGE_PATH)

            print(answer)

            f.write(f"===== {model} =====\n")
            f.write(answer + "\n\n")

    print("\nРезультати збережено у multimodal_results.txt")


if __name__ == "__main__":
    main()