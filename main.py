import os

# One office joke, 147 characters against a 280 gate: setup earns the twist
# (many hats = same hat, rebranded urgent), in a real coworker's voice.
def get_line() -> str:
    return (
        "My manager says I wear many hats here, but I've checked the rack: "
        "it's the same hat every time, just with 'urgent' embroidered in a "
        "different font."
    )


LINE = get_line()


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
