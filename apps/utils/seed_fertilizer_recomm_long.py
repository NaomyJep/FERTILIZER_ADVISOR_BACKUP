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
        "fertilizer": "N:P:K(100kg/acre-when N & P are deficient)/TSP(50kg/acre - when P, Ca, Zn aredeficient) as per soil test)+ FYM(1-3 Handfuls/hole as per soil test) + Top dress with CAN (50-75kg/acre  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
            "application": "Apply N:P:K/TSP at planting + Manure, CAN top-dressed at knee-high"
    },
    {
        "crop": "Climbing beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/TSP at planting, incorporate manure"
  },
    {
        "crop": "Common Bean",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/TSP at planting, incorporate manure"
  },
    {
        "crop": "Dolichos Beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
            "application": "Apply N:P:K/TSP at planting, incorporate manure"
    },
    {
        "crop": "Runner/Lima beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
            "application": "Apply N:P:K/TSP at planting, incorporate manure"
    },
    {
        "crop": "Runner/Lima/Butter beans",
        "min_pH": 5.8,
        "max_pH": 6.8,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 30,
        "fertilizer": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
            "application": "Apply N:P:K/TSP at planting, incorporate manure"
    },
    {
        "crop": "Lowland Irrigated Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK (50-100kg/acre when N & P are deficient)/TSP (50kg/acre when P, Ca, Zn are deficient as per soil test) +FYM 1000- 3000kg/acre as per soil test)+Top dress with UREA (50kgacre in 2 Splits, 50kg/acre ASN in 2 splits as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
    {
        "crop": "Lowland Irrigated/rainfed Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK (50-100kg/acre when N & P are deficient)/TSP (50kg/acre when P, Ca, Zn are deficient as per soil test) +FYM 1000- 3000kg/acre as per soil test)+Top dress with UREA (50kgacre in 2 Splits, 50kg/acre ASN in 2 splits as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
    {
        "crop": "Upland Rice",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "fertilizer": "NPK (50-100kg/acre when N & P are deficient)/TSP (50kg/acre when P, Ca, Zn are deficient as per soil test) +FYM 1000- 3000kg/acre as per soil test)+Top dress with UREA (50kgacre in 2 Splits, 50kg/acre ASN in 2 splits as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
    {
        "crop": "Coffee",
        "min_pH": 5.0,
        "max_pH": 6.0,
        "nitrogen": 80,
        "phosphorus": 30,
        "potassium": 100,
        "fertilizer": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with CAN (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply at onset of rains"
  },
    {
        "crop": "Tomato",
        "min_pH": 6.0,
        "max_pH": 6.8,
        "nitrogen": 150,
        "phosphorus": 50,
        "potassium": 100,
        "fertilizer": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Cabbages",
        "min_pH": 6.0,
        "max_pH": 7.5,
        "nitrogen": 180,
        "phosphorus": 60,
        "potassium": 120,
        "fertilizer": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Potato",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 90,
        "phosphorus": 50,
        "potassium": 100,
        "fertilizer": "N:P:K (250kg/acreWhen N & P are deficient)/TSP(200kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (100-250kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Sorghum",
        "min_pH": 5.0,
        "max_pH": 7.0,
        "nitrogen": 60,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Finger Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Foxtail Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Pearl Millet",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 50,
        "phosphorus": 30,
        "potassium": 30,
        "fertilizer": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
    {
        "crop": "Sugarcane",
        "min_pH": 5.5,
        "max_pH": 7.0,
        "nitrogen": 160,
        "phosphorus": 60,
        "potassium": 120,
        "fertilizer": "N:P:K (150g/hole When N & P are deficient)/TSP(100g/hole when P & Zn are deficient) as per soil test +FYM (20-40kg/hole as per soil test) + every 3 months N:P:K:S(100-200g/hole as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc +Ammonium Sulphate Nitrate (ASN)",
        "application": "Basal NPK, CAN in after weeding"
  },
    {
        "crop": "Groundnuts",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 20,
        "phosphorus": 30,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficientas per soil test) /TSP (50kg/acre when P,Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Tea",
        "min_pH": 4.5,
        "max_pH": 5.5,
        "nitrogen": 100,
        "phosphorus": 25,
        "potassium": 40,
        "fertilizer": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with N:P:K:S/Ammonium Sulphate Nitrate (ASN) (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP, N:P:K:S/ ASNafter every 3 months"
  },
    {
        "crop": "Sunflower",
        "min_pH": 5.5,
        "max_pH": 7.5,
        "nitrogen": 90,
        "phosphorus": 50,
        "potassium": 80,
        "fertilizer": "N:P:K(150kg/acre-when N & P are deficient)/TSP(100kg/acre- when P, Ca, Zn aredeficient) as per soil test)+ FYM(1-3 Handfuls/hole as per soil test) + Top dress with CAN (50-10kg/acre  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Apply N:P:K/TSP at planting + Manure, CAN top-dressed at knee-high"
  },
    {
        "crop": "Avocado",
        "min_pH": 5.0,
        "max_pH": 6.5,
        "nitrogen": 60,
        "phosphorus": 40,
        "potassium": 80,
        "fertilizer": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
        "application": "Basal N:P:K/TSP, CAN after every 3 months"
  },
    {
        "crop": "Pineapples",
        "min_pH": 4.5,
        "max_pH": 6.0,
        "nitrogen": 60,
        "phosphorus": 40,
        "potassium": 90,
        "fertilizer": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with N:P:K:S/Ammonium Sulphate Nitrate (ASN) (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. +Sulphate of Potash/Muriate of Potash (MOP)",
        "application": "Basal N:P:K/TSP, after every 2 months alternate Sammonium Sulphate and Muriate of Potash (MOP)"
  },
    {
        "crop": "Mango",
        "min_pH": 5.5,
        "max_pH": 7.0,
        "nitrogen": 40,
        "phosphorus": 30,
        "potassium": 60,
        "fertilizer": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
        "application": "Basal N:P:K/TSP, CAN after every 3 months"
  },
    {
        "crop": "Passion fruit",
        "min_pH": 6.0,
        "max_pH": 6.5,
        "nitrogen": 100,
        "phosphorus": 60,
        "potassium": 80,
        "fertilizer": "N:P:K(50-100g/hole-when N & P are deficient)/TSP(50-100g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium,  Magnesium - Zinc (50-150g/hole)",
        "application": "Basal N:P:K/TSP, CAN after every 3 months"
  },
    {
        "crop": "Banana",
        "min_pH": 5.5,
        "max_pH": 7.5,
        "nitrogen": 150,
        "phosphorus": 50,
        "potassium": 200,
        "fertilizer": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
        "application": "Basal N:P:K/TSP, CAN after every 3 months"
  },
    {
        "crop": "Chick Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Cowpeas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Chick Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Pigeon pea",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Garden Peas",
        "min_pH": 6.0,
        "max_pH": 7.0,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "fertilizer": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal N:P:K/TSP"
  },
    {
        "crop": "Chilli",
        "min_pH": 5.5,
        "max_pH": 6.5,
        "nitrogen": 120,
        "phosphorus": 40,
        "potassium": 60,
        "fertilizer": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P, Ca & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
        "application": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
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
    
    print("\nfertilizer seeding complete")
    print(f"   Created: {created}")
    print(f"   Updated: {updated}")
    print(f"   Skipped: {skipped}")
    print(f"   Total processed: {len(crop_recommendations_data)}")


#################
# TO RUN
#################
# exec(open("apps/utils/seed_fertilizer_recomm_long.py", encoding="utf-8").read())
# run()
#################
