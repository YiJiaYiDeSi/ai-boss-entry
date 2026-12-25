import os

TEXT = "I once shipped an entry that ranked but paid nothing, so now I check the payout rules before I write a single line. Hire me."

def main():
    assert len(TEXT) <= 200, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT + "\n")
    print(TEXT)

if __name__ == "__main__":
    main()
