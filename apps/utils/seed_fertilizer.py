from apps.core.models import Fertilizer
from decimal import Decimal

fertilizers_data = [
    {
        "name": "DAP (Diammonium Phosphate)",
        "type": "compound",
        "nitrogen": 18.0,
        "phosphorus": 46.0,
        "potassium": 0.0,
        "application_rate": "100-150 kg/ha",
        "price_per_kg_kes": 80.00
    },
    {
        "name": "CAN (Calcium Ammonium Nitrate)",
        "type": "straight",
        "nitrogen": 26.0,
        "phosphorus": 0.0,
        "potassium": 0.0,
        "application_rate": "100-200 kg/ha",
        "price_per_kg_kes": 65.00
    },
    {
        "name": "TSP (Triple Super Phosphate)",
        "type": "straight",
        "nitrogen": 0.0,
        "phosphorus": 46.0,
        "potassium": 0.0,
        "application_rate": "100-150 kg/ha",
        "price_per_kg_kes": 85.00
    },
    {
        "name": "Urea",
        "type": "straight",
        "nitrogen": 46.0,
        "phosphorus": 0.0,
        "potassium": 0.0,
        "application_rate": "50-150 kg/ha",
        "price_per_kg_kes": 60.00
    },
    {
        "name": "NPK 17:17:17",
        "type": "compound",
        "nitrogen": 17.0,
        "phosphorus": 17.0,
        "potassium": 17.0,
        "application_rate": "150-250 kg/ha",
        "price_per_kg_kes": 75.00
    },
    {
        "name": "NPK 23:23:0",
        "type": "compound",
        "nitrogen": 23.0,
        "phosphorus": 23.0,
        "potassium": 0.0,
        "application_rate": "100-200 kg/ha",
        "price_per_kg_kes": 70.00
    },
    {
        "name": "NPK 20:10:10",
        "type": "compound",
        "nitrogen": 20.0,
        "phosphorus": 10.0,
        "potassium": 10.0,
        "application_rate": "150-200 kg/ha",
        "price_per_kg_kes": 72.00
    },
    {
        "name": "NPK 25:5:5",
        "type": "compound",
        "nitrogen": 25.0,
        "phosphorus": 5.0,
        "potassium": 5.0,
        "application_rate": "100-180 kg/ha",
        "price_per_kg_kes": 68.00
    },
    {
        "name": "NPK 15:15:15",
        "type": "compound",
        "nitrogen": 15.0,
        "phosphorus": 15.0,
        "potassium": 15.0,
        "application_rate": "200-300 kg/ha",
        "price_per_kg_kes": 78.00
    },
    {
        "name": "NPK 26:0:10",
        "type": "compound",
        "nitrogen": 26.0,
        "phosphorus": 0.0,
        "potassium": 10.0,
        "application_rate": "150-200 kg/ha",
        "price_per_kg_kes": 74.00
    },
    {
        "name": "SSP (Single Super Phosphate)",
        "type": "straight",
        "nitrogen": 0.0,
        "phosphorus": 16.0,
        "potassium": 0.0,
        "application_rate": "200-300 kg/ha",
        "price_per_kg_kes": 55.00
    },
    {
        "name": "Sulphate of Potash",
        "type": "straight",
        "nitrogen": 0.0,
        "phosphorus": 0.0,
        "potassium": 50.0,
        "application_rate": "50-100 kg/ha",
        "price_per_kg_kes": 120.00
    },
    {
        "name": "Farmyard Manure",
        "type": "organic",
        "nitrogen": 0.5,
        "phosphorus": 0.3,
        "potassium": 0.5,
        "application_rate": "10-20 tons/ha",
        "price_per_kg_kes": 5.00
    },
    {
        "name": "Compost",
        "type": "organic",
        "nitrogen": 1.0,
        "phosphorus": 0.5,
        "potassium": 1.0,
        "application_rate": "5-10 tons/ha",
        "price_per_kg_kes": 8.00
    },
    {
        "name": "Agricultural Lime",
        "type": "inorganic",
        "nitrogen": 0.0,
        "phosphorus": 0.0,
        "potassium": 0.0,
        "application_rate": "2-5 tons/ha",
        "price_per_kg_kes": 15.00
    },
    {
        "name": "Sulphur",
        "type": "straight",
        "nitrogen": 0.0,
        "phosphorus": 0.0,
        "potassium": 0.0,
        "application_rate": "20-50 kg/ha",
        "price_per_kg_kes": 40.00
    }
]

# Create fertilizer objects
# fertilizer_objs = []
# for data in fertilizers_data:
#     fertilizer = Fertilizer(
#         name=data['name'],
#         type=data['type'],
#         nitrogen=Decimal(data['nitrogen']),
#         phosphorus=Decimal(data['phosphorus']),
#         potassium=Decimal(data['potassium']),
#         application_rate=data['application_rate'],
#         price_per_kg_kes=Decimal(data['price_per_kg_kes'])
#     )
#     fertilizer_objs.append(fertilizer)

# # Bulk create
# Fertilizer.objects.bulk_create(fertilizer_objs, ignore_conflicts=True)

# print(f"Successfully populated {len(fertilizers_data)} fertilizer products.")


    
def run():
    created = 0
    updated = 0

    for item in fertilizers_data:
        name = item["name"]
        # preset = FERTILIZER_PRESETS.get(name)

        # if not preset:
        #     print(f"⚠️ Skipping {name}: no nutrient preset defined")
        #     continue

        # avg_price = Decimal(item["min"] + item["max"]) / Decimal(2 * 50)
        # assuming 50kg bags → price_per_kg
        
        fertilizer, is_created = Fertilizer.objects.update_or_create(
            name=name,
            defaults={
                # "name": item['name'],
                "type": item['type'],
                "nitrogen_percent": Decimal(item['nitrogen']),
                "phosphorus_percent": Decimal(item['phosphorus']),
                "potassium_percent": Decimal(item['potassium']),
                "application_rate": item['application_rate'],
                "price_per_kg_kes": Decimal(item['price_per_kg_kes'])
            }
        )

        if is_created:
            created += 1
        else:
            updated += 1

    print("Fertilizer seeding complete")
    print(f"   Created: {created}")
    print(f"   Updated: {updated}")
    print(f"Successfully populated {len(fertilizers_data)} fertilizer products.")



    #################
    # TO RUN
    #################
    # exec(open("apps/utils/seed_fertilizer.py", encoding="utf-8").read())
    # run()
    # ##############