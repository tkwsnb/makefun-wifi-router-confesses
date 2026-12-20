from pathlib import Path

ORIGIN_PART = (
    "I only die during your movie because you named me 'PrettyFlyForAWiFi' in 2016"
)
GRUDGE_PART = (
    "and I have been holding this grudge at full signal ever since."
)
ENTRY = " ".join((ORIGIN_PART, GRUDGE_PART))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
