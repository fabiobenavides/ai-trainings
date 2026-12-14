from collections import Counter

from datasets import load_dataset


DOOR_CATEGORY_ID = 3
WINDOW_CATEGORY_ID = 8


def main():
    plans = load_dataset("phungpx/cubicassa5k-coco", split="train", streaming=True)
    plan = next(iter(plans))
    width, height = plan["image"].size
    annotations = plan["annotations"]
    counts = Counter(annotations["category_id"])

    print(f"File: {plan['file_name']}")
    print(f"Dimensions: {width} x {height} pixels")
    print(f"Annotations: {len(annotations['id'])}")
    print(f"Doors: {counts[DOOR_CATEGORY_ID]}")
    print(f"Windows: {counts[WINDOW_CATEGORY_ID]}")


if __name__ == "__main__":
    main()
