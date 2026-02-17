from apps.core.models import CropCategory, Crop
from django.utils.text import slugify

# ===============================
# Helper functions
# ===============================

def category_id(name):
    return slugify(name).replace('-', '_')

def crop_id(name):
    return slugify(name).replace('-', '_')

# ===============================
# Category → Crops mapping
# ===============================

data = {
    "Cereals": [
        "Barley", "Finger millet", "Foxtail Millet",
        "Lowland Irrigated Rice", "Lowland Irrigated/rainfed Rice",
        "Maize", "Pearl Millet", "Sorghum",
        "Upland Rice", "Wheat"
    ],

    "Fruit Trees": [
        "Apples", "Apricot", "Avocado", "Chocolate Berry",
        "Custard Apple", "Desert Date", "Grape Fruit",
        "Grapes", "Guava", "Jackfruit", "Lemons", "Limes",
        "Loquat", "Mandarins", "Mango", "Mulberry",
        "Paw paw", "Peaches", "Pears", "Plums",
        "Pomegranate", "Sweet Oranges", "Tangarine",
        "White Sapote"
    ],

    "Horticulture": [
        "Banana", "Beetroot", "Cabbages", "Cape Gooseberry",
        "Carrots", "Chives", "French beans", "Leeks",
        "Mushroom", "Onion", "Passion fruit", "Pineapples",
        "Pumpkin", "Strawberry", "Tomato", "Water melon"
    ],

    "Indigenous Vegetables": [
        "Jute Mallow", "Nightshade",
        "Slender leaf/mitoo", "Spider plant", "Terere"
    ],

    "Industrial Crops": [
        "Cocoa", "Coffee", "Cotton", "Miraa",
        "Sisal", "Sugarcane", "Tea"
    ],

    "Legumes": [
        "Chickpea", "Climbing beans", "Common Bean",
        "Cowpeas", "Dolichos Beans", "Garden Peas",
        "Greengram", "Pigeon pea",
        "Runner/Lima beans", "Runner/Lima/Butter beans"
    ],

    "Medicinal and Aromatic": [
        "Artemisia", "Basil", "Coriander", "Garlic",
        "Ginger", "Lemon Grass", "Mint", "Moringa",
        "Parsely", "Peppers", "Rosemary",
        "Sesame(Simsim)", "Stevia", "Tindori",
        "Turmeric", "Turnip", "Vanilla"
    ],

    "Nuts and Oil Crops": [
        "Cashew", "Macadamia", "Coconut",
        "Jatropha", "Olives", "Palm tree"
    ],

    "Roots and Tubers": [
        "Arrow root", "Cassava",
        "Potato", "Sweetpotato", "Yam"
    ],

    "Vegetables": [
        "Asparagus", "Baby corn", "Broccolli",
        "Cauliflower", "Courgettes", "Dudhi",
        "Jerusalem Artichoke", "Kales", "Karella",
        "Lettuce", "Okra", "Pumpkin", "Pumpkins",
        "Spinach", "Stinging Nettle"
    ],
}

# ===============================
# Insert data
# ===============================

def crop(data):
    crop_data = []

    for category_name, crops in data.items():
        cat_id = category_id(category_name)

        category, created = CropCategory.objects.get_or_create(
            id=cat_id,
            defaults={
                "name": category_name,
                "description": f"{category_name} crops",
            }
        )

        if created:
            print(f"✔ Created category: {category_name}")
        else:
            print(f"• Category exists: {category_name}")

        for crop_name in crops:
            c_id = crop_id(crop_name)

            crop, created = Crop.objects.get_or_create(
                id=c_id,
                defaults={
                    "name": crop_name,
                    "category": category,
                    "suitable_regions": [],
                    "suitable_long_rains": True,
                    "suitable_short_rains": True,
                }
            )

            if created:
                print(f"   ✔ Added crop: {crop_name}")
            else:
                print(f"   • Crop exists: {crop_name}")

            crop_data.append(crop)

    print("\nDone seeding crop categories and crops.")

    return crop_data


if __name__ == '__main__':
    crop(data)