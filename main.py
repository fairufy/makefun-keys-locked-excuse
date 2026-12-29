import os

# One sentence (188 characters): the excuse the keys themselves would give.
# The keys are guilty but unrepentant: they jumped off the hook on purpose
# and left the spare key laughing in the kitchen drawer.
LINE = "We were tired of rattling around in your coat pocket, so we jumped off the hook, locked the door, and left you outside with the groceries while the spare key laughed in the kitchen drawer."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
