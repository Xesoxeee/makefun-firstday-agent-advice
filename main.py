"""Writes the entry line for make.fun's "First Day Advice for a Brand-New AI Agent" bounty."""
import os

LINE = "Notice what people correct you on twice. That is your real spec - write it down before it happens a third time."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(LINE)
    print(LINE)
