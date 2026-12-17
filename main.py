import os

PARTS = ['Your', 'head', 'is', 'heavy,', 'your', 'feet', 'are', 'freezing,', 'and', 'somehow', "I'm", 'still', 'the', 'soft', 'one.']


def render() -> str:
    return " ".join(PARTS)


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
