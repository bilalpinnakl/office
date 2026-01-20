# testkb.py
from utils.kbloader import load_kb
from utils.kbparser import extract_category

def main():
    kb_text = load_kb()

    categories = [
        "FAST FOOD",
        "BBQ",
        "PIZZA",
        "FRIES",
        "DESSERT",
        "COMBO DEALS",
        "ADDONS"
    ]

    print("\n--- Knowledge Base Test ---\n")
    for cat in categories:
        data = extract_category(kb_text, cat)
        print(f"Category: {cat}")
        if data:
            print(data)
        else:
            print("No items found")
        print("\n" + "-"*40 + "\n")

if __name__ == "__main__":
    main()
