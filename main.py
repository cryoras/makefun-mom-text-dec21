import os

# The joke turns on a contact name a mom would really save, not a generic gag.
# Her sign-off sells the new-to-texting voice while the accusation lands the laugh.
# At 114 characters the line stays inside the 120-character gate with room to spare.
TEXT = "I learned contacts. You're saved as 'Kevin Who Never Calls,' so even your 'hi' arrives as an accusation. Love, Mom"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
