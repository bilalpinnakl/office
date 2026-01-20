# tools.py
from utils.kbloader import load_kb
from utils.kbparser import extract_category

KB_TEXT = load_kb()

CATEGORY_KEYWORDS = {
    "FAST FOOD": ["burger", "fast food", "non veg"],
    "BBQ": ["bbq", "grilled", "tikka", "boti"],
    "PIZZA": ["pizza", "cheese", "veg"],
    "FRIES": ["fries", "potato"],
    "DESSERT": ["dessert", "sweet", "ice cream"],
    "COMBO DEALS": ["combo", "deal", "package"],
    "ADDONS": ["addon", "drink", "coke", "pepsi"],
}

def get_menu_tool(query: str):
    query = query.lower()
    category = None

    # Direct category match
    for cat in CATEGORY_KEYWORDS:
        if cat.lower() in query:
            category = cat
            break

    # Keyword match
    if not category:
        for cat, keywords in CATEGORY_KEYWORDS.items():
            if any(k in query for k in keywords):
                category = cat
                break

    if not category:
        return {
            "available_categories": list(CATEGORY_KEYWORDS.keys())
        }

    data = extract_category(KB_TEXT, category)

    return {
        "category": category,
        "menu": data or f"No items found for {category}"
    }
