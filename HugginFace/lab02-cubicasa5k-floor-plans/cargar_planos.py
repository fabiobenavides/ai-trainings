from datasets import load_dataset


def main():
    planos = load_dataset("phungpx/cubicassa5k-coco", split="train", streaming=True)
    plano = next(iter(planos))
    ancho, alto = plano["image"].size

    print(f"Archivo: {plano['file_name']}")
    print(f"Dimensiones: {ancho} × {alto} píxeles")
    print(f"Anotaciones: {len(plano['annotations']['id'])}")


if __name__ == "__main__":
    main()
