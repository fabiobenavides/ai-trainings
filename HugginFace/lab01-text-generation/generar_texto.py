import argparse

from transformers import pipeline


def main():
    parser = argparse.ArgumentParser(description="Genera dos continuaciones con GPT-2.")
    parser.add_argument("prompt", nargs="?", default="What if the ocean could speak?")
    prompt = parser.parse_args().prompt

    generador = pipeline("text-generation", model="gpt2")
    resultados = generador(
        prompt,
        max_new_tokens=10,
        num_return_sequences=2,
        do_sample=True,
        pad_token_id=generador.tokenizer.eos_token_id,
    )
    for numero, resultado in enumerate(resultados, start=1):
        print(f"{numero}. {resultado['generated_text']}")


if __name__ == "__main__":
    main()
