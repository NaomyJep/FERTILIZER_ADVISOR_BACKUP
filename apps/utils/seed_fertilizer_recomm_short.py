from os import name
from apps.core.models import Crop, Fertilizer, FertilizerRecommendation
from decimal import Decimal

crop_recommendations_data = [
    {
        "crop": "Maize",
        "min_pH": 5.5,
        "max_pH": 7.0,
        "nitrogen": 120,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "DAP + CAN",
        "application": "Apply DAP at planting, CAN top-dressed at 4 WAP"
    },
    {
        "crop": "Climbing beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "TSP + Manure",
        "application": "Apply TSP at planting, incorporate manure"
    },
    {
        "crop": "Common Bean",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "TSP + Manure",
        "application": "Apply TSP at planting, incorporate manure"
    },
    {
        "crop": "Dolichos Beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "TSP + Manure",
        "application": "Apply TSP at planting, incorporate manure"
    },
    {
        "crop": "Runner/Lima beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "TSP + Manure",
        "application": "Apply TSP at planting, incorporate manure"
    },
    {
        "crop": "Runner/Lima/Butter beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "TSP + Manure",
        "application": "Apply TSP at planting, incorporate manure"
    },
    {
        "crop": "Lowland Irrigated Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK 17:17:17 + Urea",
        "application": "Split Urea dose – half at tillering"
    },
    {
        "crop": "Lowland Irrigated/rainfed Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK 17:17:17 + Urea",
        "application": "Split Urea dose – half at tillering"
    },
    {
        "crop": "Upland Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK 17:17:17 + Urea",
        "application": "Split Urea dose – half at tillering"
    },
    {
        "crop": "Coffee",
        "min_pH": 5.0,
        "max_pH": 6.0,
        "nitrogen": 80,
        "phosphorus": 30,
        "potassium": 100,
        "fertilizer": "NPK 25:5:5",
        "application": "Apply at onset of rains"
    },
    {
        "crop": "Tomato",
        "min_pH": 6.0,
        "max_pH": 6.8,
        "nitrogen": 150,
        "phosphorus": 50,
        "potassium": 100,
        "fertilizer": "NPK 23:23:0 + Urea",
        "application": "Basal NPK, Urea in 2 splits after transplanting"
    },
    {
        "crop": "Cabbages",
        "min_pH": 6.0,
        "max_pH": 7.5,
        "nitrogen": 180,
        "phosphorus": 60,
        "potassium": 120,
        "fertilizer": "NPK 20:10:10 + CAN",
        "application": "Apply NPK during transplanting, CAN after 3 WAP"
    },
    {
        "crop": "Potato",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 90,
        "phosphorus": 50,
        "potassium": 100,
        "fertilizer": "NPK 17:17:17 + Organic",
        "application": "Mix NPK at planting, organic for structure"
    },
    {
        "crop": "Sweetpotato",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 90,
        "phosphorus": 50,
        "potassium": 100,
        "fertilizer": "NPK 17:17:17 + Organic",
        "application": "Mix NPK at planting, organic for structure"
    },
    {
        "crop": "Sorghum",
        "min_pH": 5.0,
        "max_pH": 7.0,
        "nitrogen": 60,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "SSP + Urea",
        "application": "Apply SSP at sowing, top-dress Urea"
    },
    {
        "crop": "Finger Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "DAP + Manure",
        "application": "Use DAP at planting, supplement with manure"
    },
    {
        "crop": "Foxtail Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "DAP + Manure",
        "application": "Use DAP at planting, supplement with manure"
    },
    {
        "crop": "Pearl Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "DAP + Manure",
        "application": "Use DAP at planting, supplement with manure"
    },
    {
        "crop": "Sugarcane",
        "min_pH": 5.5,
        "max_pH": 7.0,
        "nitrogen": 160,
        "phosphorus": 60,
        "potassium": 120,
        "fertilizer": "NPK 26:0:10 + CAN",
        "application": "Apply early, split application in phases"
    },
    {
        "crop": "Groundnuts",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 20,
        "phosphorus": 30,
        "potassium": 40,
        "fertilizer": "SSP + Lime",
        "application": "Use SSP, correct soil pH with lime"
    },
    {
        "crop": "Tea",
        "min_pH": 4.5,
        "max_pH": 5.5,
        "nitrogen": 100,
        "phosphorus": 25,
        "potassium": 40,
        "fertilizer": "NPK 25:5:5 + Sulphur",
        "application": "Apply monthly in split doses"
    },
    {
        "crop": "Sunflower",
        "min_pH": 5.5,
        "max_pH": 7.5,
        "nitrogen": 90,
        "phosphorus": 50,
        "potassium": 80,
        "fertilizer": "NPK 15:15:15",
        "application": "Broadcast or band placement"
    },
    {
        "crop": "Avocado",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 60,
        "phosphorus": 40,
        "potassium": 80,
        "fertilizer": "Organic + NPK 17:17:17",
        "application": "Use compost + NPK annually"
    },
    {
        "crop": "Pineapples",
        "min_pH": 4.5,
        "max_pH": 6.0,
        "nitrogen": 60,
        "phosphorus": 40,
        "potassium": 90,
        "fertilizer": "NPK 17:17:17 + Sulphate of Potash",
        "application": "Apply before rains and after harvesting"
    },
    {
        "crop": "Mango",
        "min_pH": 5.5,
        "max_pH": 7.0,
        "nitrogen": 40,
        "phosphorus": 30,
        "potassium": 60,
        "fertilizer": "Compost + NPK 20:10:10",
        "application": "Fertilize before flowering"
    },
    {
        "crop": "Passion fruit",
        "min_pH": 6.0,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 60,
        "potassium": 80,
        "fertilizer": "NPK 17:17:17 + Farmyard Manure",
        "application": "Apply manure annually and NPK thrice a year"
    },
    {
        "crop": "Banana",
        "min_pH": 5.5,
        "max_pH": 7.5,
        "nitrogen": 150,
        "phosphorus": 50,
        "potassium": 200,
        "fertilizer": "NPK 25:5:5 + Organic",
        "application": "Apply after every harvest"
    },
    {
        "crop": "Chick Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "TSP + Organic",
        "application": "Apply TSP at planting, organic before rains"
    },
    {
        "crop": "Cowpeas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "TSP + Organic",
        "application": "Apply TSP at planting, organic before rains"
    },
    {
        "crop": "Chick Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "TSP + Organic",
        "application": "Apply TSP at planting, organic before rains"
    },
    {
        "crop": "Pigeon pea",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "TSP + Organic",
        "application": "Apply TSP at planting, organic before rains"
    },
    {
        "crop": "Garden Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "TSP + Organic",
        "application": "Apply TSP at planting, organic before rains"
    },
    {
        "crop": "Chilli",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 120,
        "phosphorus": 40,
        "potassium": 60,
        "fertilizer": "NPK 23:23:0 + Urea",
        "application": "Split Urea dose after flowering"
    }
]

def determine_fertilizer_type(fertilizer_name):
    """
    Determine fertilizer type based on name
    """
    fertilizer_lower = fertilizer_name.lower()
    
    if any(word in fertilizer_lower for word in ['organic', 'manure', 'compost', 'farmyard']):
        return 'organic'
    elif any(word in fertilizer_lower for word in ['npk', 'compound', 'blend']):
        return 'compound'
    elif any(word in fertilizer_lower for word in ['dap', 'can', 'urea', 'tsp', 'ssp']):
        return 'straight'
    else:
        return 'inorganic'
    
def run():
    created = 0
    updated = 0
    skipped = 0

    # for every item in the crop_recommendations_data list, 
    # we will create or update a FertilizerRecommendation object
    for item in crop_recommendations_data:
        
        try:
            # 1. Get the crop
            crop = Crop.objects.get(name=item['crop'])
            crop_name = item['crop']
            print(f"  Processing {crop_name}...")

            fertilizer_name = item['fertilizer']
            fertilizer_type = determine_fertilizer_type(fertilizer_name)

            # Create or update fertilizer
            fertilizer, created = Fertilizer.objects.update_or_create(
                name=item['fertilizer'],
                defaults={
                    'type': fertilizer_type,
                    'nitrogen_percent': item['nitrogen'],
                    'phosphorus_percent': item['phosphorus'],
                    'potassium_percent': item['potassium'],
                    'application_rate': f"{item['nitrogen']}-{item['phosphorus']}-{item['potassium']} kg/ha NPK",
                    'price_per_kg_kes': Decimal('80.00')  # Default price
                }
            )

            if created:
                print(f"  Created fertilizer: {fertilizer_name} (Type: {fertilizer_type})")
            else:
                print(f"  Updated fertilizer: {fertilizer_name} (Type: {fertilizer_type})")
            
            recommendation, is_created = FertilizerRecommendation.objects.update_or_create(
                    crop=crop,
                    # ward=ward,
                    recommended_fertilizer=fertilizer,
                    defaults={
                        # 'soil_test': soil_test,
                        'application_rate': 'Varies based on soil test results',
                        'application_timing': item.get("application", "Apply as recommended"),
                        # 'estimated_cost_kes': item.get("Estimated Cost (KES)", 0),
                        'expected_yield_increase': '15-30%',
                        'roi': '2.5-3.5',
                        'environmental_notes': 'Follow recommended rates to minimize environmental impact',
                        # 'reasoning': reasoning.strip(),
                        # 'suitability_score': suitability_score,
                        # 'climate_match': climate_match,
                        # 'soil_compatibility': soil_compatibility,
                        # 'seasonal_fit': seasonal_fit,
                        'saved': True
                    }
                )
                
            if is_created:
                created += 1
                print(f"  Created recommendation for {item['crop']} (pH: {item['min_pH']}-{item['max_pH']})")
            else:
                updated += 1
                print(f"  Updated recommendation for {item['crop']} (pH: {item['min_pH']}-{item['max_pH']})")
                
        except Exception as e:
            print(f"  Error processing {item['crop']}: {str(e)}")
            skipped += 1
    
    print("\nFertilizer recommendation seeding complete")
    print(f"   Created: {created}")
    print(f"   Updated: {updated}")
    print(f"   Skipped: {skipped}")
    print(f"   Total processed: {len(crop_recommendations_data)}")


#################
# TO RUN
#################
# exec(open("apps/utils/seed_fertilizer_recomm_short.py", encoding="utf-8").read())
# run()
#################
