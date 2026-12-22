# Gift-tag entry: one fictional Christmas tag, 120 characters or fewer.
# The sprouts have unionised against their annual fate, counsel retained.
import os

TAG = (
    "To: Mum. From: the sprouts. We heard the bin plan. "
    "This year we brought witnesses and a lawyer named Gravy."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TAG)


if __name__ == "__main__":
    main()
