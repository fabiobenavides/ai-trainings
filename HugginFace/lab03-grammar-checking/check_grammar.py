import argparse

from transformers import pipeline


def main():
    parser = argparse.ArgumentParser(description="Check the grammar of an English sentence.")
    parser.add_argument("sentence", nargs="?", default="I will walk dog")
    sentence = parser.parse_args().sentence

    grammar_checker = pipeline(
        task="text-classification",
        model="abdulmatinomotoso/English_Grammar_Checker",
    )
    output = grammar_checker(sentence)
    print(output)


if __name__ == "__main__":
    main()
