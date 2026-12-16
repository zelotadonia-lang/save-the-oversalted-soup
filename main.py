import os

ENTRY = """1. Pour half the soup, about 1.5 litres, into a second pot; cool and freeze it as a salty base for a future unsalted stew.
2. Top the serving pot back to its first level with about 1.5 litres of hot water and 300g finely chopped potato, carrot or courgette.
3. Simmer 12 minutes, until the new vegetables are tender.
4. Stir in 100ml cream, 1 teaspoon lemon juice or vinegar and 1/2 teaspoon sugar; taste.
5. If salt still bites, stir in 250ml more hot water, add black pepper and herbs, and serve with unsalted bread.
Why: half the salt leaves with the frozen half, and unsalted water and vegetables rebuild the pot at half strength.
"""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
