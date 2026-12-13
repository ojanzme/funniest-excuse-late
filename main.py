from pathlib import Path

ENTRY = "Sorry I'm late — my GPS rerouted me through a time zone that doesn't exist yet, and the paperwork took forever."

def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
