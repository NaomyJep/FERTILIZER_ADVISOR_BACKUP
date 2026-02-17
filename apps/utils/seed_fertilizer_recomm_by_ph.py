import json
from decimal import Decimal
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction

# Assuming these models are imported properly in your Django app
# from .models import Crop, Ward, SoilTest, Fertilizer, FertilizerRecommendation

recommendation_data = [
  {
    "Crop": "Maize",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 120,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "N:P:K(100kg/acre-when N & P are deficient)/TSP(50kg/acre - when P, Ca, Zn aredeficient) as per soil test)+ FYM(1-3 Handfuls/hole as per soil test) + Top dress with CAN (50-75kg/acre  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply N:P:K/TSP at planting + Manure, CAN top-dressed at knee-high"
  },
  {
    "Crop": "Maize",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 120,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (100kg/acre)+Manure (1-3 handfuls as per soil test) +CAN (50-75kg/acre as per soil test) If  Potassium, Magnesium, Calcium & Zinc deficiency exists, use N:P:K Blend with Magnesium, Potassium, Zinc and Calcium",
    "Application Advice": "Apply Ag. Lime 1 month before planting/Granulated lime at planting N:P:K +Manure, CAN top dressing at knee-high"
  },
  {
    "Crop": "Maize",
    "Min_pH": ">7",
    "Max_pH": 8.5,
    "N (kg/ha)": 120,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "DAP (50kg/acre) + Manure (1-3 handfuls as per soil test)+UREA (50kg/acre)",
    "Application Advice": "Apply DAP + Manure, UREA top dressing at knee-high"
  },
  {
    "Crop": "Maize",
    "Min_pH": ">8.5",
    "Max_pH": "",
    "N (kg/ha)": 120,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Gypsum (Na>2me%)apply(500-2000kg/acre as per soil test) +Manure (1-3 handfuls as per soil test) + DAP (50kg/acre)+ UREA (50kg/acre)",
    "Application Advice": "Apply Gypsum 2 month before planting, at planting DAP + Manure"
  },
  {
    "Crop": "Beans",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 20,
    "P (kg/ha)": 40,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "N:P:K (100-50kg/acre when N &P are deficient) /TSP (50kg/acre when P Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply N:P:K/TSP at planting, incorporate manure"
  },
  {
    "Crop": "Beans",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 20,
    "P (kg/ha)": 40,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (50-100kg/acre when N & P are deficient)/TSP (50kg/acre as per soil test- when P, Ca, Zn are deficient) as per soil test)+Manure (1-3 handfuls as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply Lime 1 month before planting, at planting N:P:K + Manure"
  },
  {
    "Crop": "Beans",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 20,
    "P (kg/ha)": 40,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "DAP (50kg/acre) + Manure (1-3 handfuls as per soil test)",
    "Application Advice": "Apply DAP at planting + Manure (1-3 handfuls as per soil)"
  },
  {
    "Crop": "Rice",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 100,
    "P (kg/ha)": 40,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "NPK (50-100kg/acre when N & P are deficient)/TSP (50kg/acre when P, Ca, Zn are deficient as per soil test) +FYM 1000- 3000kg/acre as per soil test)+Top dress with UREA (50kgacre in 2 Splits, 50kg/acre ASN in 2 splits as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
  {
    "Crop": "Rice",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 100,
    "P (kg/ha)": 40,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (100kg/acre when N & P are deficient)/TSP (50kg/acre when P, Ca, Zn are deficient as per soil test) +(1000-3000kg/acre FYM) + Top dress UREA (50kg/acre in 2 splits)",
    "Application Advice": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
  {
    "Crop": "Rice",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 100,
    "P (kg/ha)": 40,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "DAP(50kg/acre) +(1000-3000kg/acre FYM as per soil test) + Top dressing UREA (50kg/acre as per soil test)",
    "Application Advice": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
  {
    "Crop": "Rice",
    "Min_pH": "",
    "Max_pH": ">8.5",
    "N (kg/ha)": 100,
    "P (kg/ha)": 40,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Gypsum (Na >2me% ) apply (500-2000kg/acre as per soil test)+Manure (1000-3000kg/acre handfuls as per soil test) + DAP (50kg/acre)+ UREA (50kg/acre)",
    "Application Advice": "Apply N:P:K/ TSP at planting. Top dress with 2 equal splits of CAN/UREA/ASN"
  },
  {
    "Crop": "Coffee",
    "Min_pH": 5,
    "Max_pH": 7,
    "N (kg/ha)": 80,
    "P (kg/ha)": 30,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with CAN (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply at onset of rains"
  },
  {
    "Crop": "Coffee",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 80,
    "P (kg/ha)": 30,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (150-300g/hole), (100g-250g/hole as per soil test) + N:P:K (100-300g/hole)+Manure (20-40kg/hole as per soil test) +CAN (150g/hole as per soil test) If  Potassium, Magnesium, Calcium & Zinc deficiency exists, use N:P:K Blend with Magnesium, Potassium, Zinc and Calcium",
    "Application Advice": "Apply at onset of rains"
  },
  {
    "Crop": "Tomato",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Tomato",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (5Okg/acre- when N & P are deficient)/ TSP 50kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (50-75kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Tomato",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "DAP (50kg/acre as per soil test) + FYM (1-3 Handfuls asper soil test) +Top dressing UREA(50-75 kg/acre as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Tomato",
    "Min_pH": ">8.5",
    "Max_pH": "",
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "Gypsum (Na>2me%) (500-200kg/acre as per soil test) + DAP (50kg/acre as per soil test) +FYM (1-3 Handfuls as per soil test) + Top dressing UREA as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Cabbage",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 180,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Cabbage",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 180,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (5Okg/acre- when N & P are deficient)/ TSP 50kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (50-75kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP/ CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Cabbage",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 180,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "DAP (50kg/acre as per soil test) + FYM (1-3 Handfuls asper soil test) +Top dressing UREA(50-75 kg/acre as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Cabbage",
    "Min_pH": ">8.5",
    "Max_pH": "",
    "N (kg/ha)": 180,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "Gypsum (Na>2me%) (500-200kg/acre as per soil test) + DAP (50kg/acre as per soil test) +FYM (1-3 Handfuls as per soil test) + Top dressing UREA as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Irish Potato",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 90,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "N:P:K (250kg/acreWhen N & P are deficient)/TSP(200kg/acre when P & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (100-250kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Irish Potato",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 90,
    "P (kg/ha)": 50,
    "K (kg/ha)": 100,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (25Okg/acre- when N & P are deficient)/ TSP 200kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (100-250kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Sorghum",
    "Min_pH": 5,
    "Max_pH": 7,
    "N (kg/ha)": 60,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Sorghum",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 60,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (10Okg/acre- when N & P are deficient)/ TSP 50kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (50kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Sorghum",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 60,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "DAP (50kg/acre as per soil test) + FYM (1-3 Handfuls asper soil test) +Top dressing UREA(50kg/acre as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Millet",
    "Min_pH": 5,
    "Max_pH": 6.5,
    "N (kg/ha)": 50,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "N:P:K (100kg/acreWhen N & P are deficient)/TSP(50kg/acre when P & Zn are deficient) as per soil test +FYM (1-3 handfuls as per soil test) + top dressing (50kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Millet",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 50,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (10Okg/acre- when N & P are deficient)/ TSP 50kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (50kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Millet",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 50,
    "P (kg/ha)": 30,
    "K (kg/ha)": 30,
    "Fertilizer Recommendation": "DAP (50kg/acre as per soil test) + FYM (1-3 Handfuls asper soil test) +Top dressing UREA(50kg/acre as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  },
  {
    "Crop": "Sugarcane",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 160,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "N:P:K (150g/hole When N & P are deficient)/TSP(100g/hole when P & Zn are deficient) as per soil test +FYM (20-40kg/hole as per soil test) + every 3 months N:P:K:S(100-200g/hole as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc +Ammonium Sulphate Nitrate (ASN)",
    "Application Advice": "Basal NPK, CAN in after weeding"
  },
  {
    "Crop": "Sugarcane",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 160,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (15Okg/acre- when N & P are deficient)/ TSP 100kg/acre - when P, Ca & Zn are deficient) + FYM (1000-3000kg/acre as per soil test) + Top dressing  (CAN (100-150kg/acre as per soil test). If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in after weeding"
  },
  {
    "Crop": "Sugarcane",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 160,
    "P (kg/ha)": 60,
    "K (kg/ha)": 120,
    "Fertilizer Recommendation": "DAP (150kg/acre as per soil test) + FYM (1000-3000kg/acre asper soil test) +Top dressing UREA(100- 150kg/acre as per soil test)",
    "Application Advice": "Basal DAP, CAN in after weeding"
  },
  {
    "Crop": "Groundnuts",
    "Min_pH": 5.5,
    "Max_pH": 6.5,
    "N (kg/ha)": 20,
    "P (kg/ha)": 30,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "N:P:K (50-100kg/acre when N&P are deficientas per soil test) /TSP (50kg/acre when P,Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP"
  },
  {
    "Crop": "Groundnuts",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 20,
    "P (kg/ha)": 30,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (50-100kg/acre when N&P are deficientas per soil test)/TSP (50kg/acre when P, Ca, Zn are deficientas per soil test+Manure (1-3 handfuls as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP"
  },
  {
    "Crop": "Groundnuts",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 20,
    "P (kg/ha)": 30,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "DAP (50kg/acre) + Manure (1-3 handfuls as per soil test)",
    "Application Advice": "Basal DAP"
  },
  {
    "Crop": "Tea",
    "Min_pH": 4.5,
    "Max_pH": 5.5,
    "N (kg/ha)": 100,
    "P (kg/ha)": 25,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with N:P:K:S/Ammonium Sulphate Nitrate (ASN) (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP, N:P:K:S/ ASNafter every 3 months"
  },
  {
    "Crop": "Tea",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 100,
    "P (kg/ha)": 25,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "N:P:K(200g/shrub-when N & P are deficient)+ FYM(20-40kgkg/shrub as per soil test) + every 3 months apply Ammonium Sulphate Nitrate (ASN)/ N:P:K:S (150-250g/shrub  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP, N:P:K:S/ ASNafter every 3 months"
  },
  {
    "Crop": "Sunflower",
    "Min_pH": 5.5,
    "Max_pH": 7.5,
    "N (kg/ha)": 90,
    "P (kg/ha)": 50,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "N:P:K(150kg/acre-when N & P are deficient)/TSP(100kg/acre- when P, Ca, Zn aredeficient) as per soil test)+ FYM(1-3 Handfuls/hole as per soil test) + Top dress with CAN (50-10kg/acre  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Apply N:P:K/TSP at planting + Manure, CAN top-dressed at knee-high"
  },
  {
    "Crop": "Sunflower",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 90,
    "P (kg/ha)": 50,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (150kg/acre)+Manure (1-3 handfuls as per soil test) +CAN (50-100kg/acre as per soil test) If  Potassium, Magnesium, Calcium & Zinc deficiency exists, use N:P:K Blend with Magnesium, Potassium, Zinc and Calcium",
    "Application Advice": "Apply N:P:K/TSP at planting + Manure, CAN top-dressed at knee-high"
  },
  {
    "Crop": "Sunflower",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 90,
    "P (kg/ha)": 50,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "DAP (50-100kg/acre) + Manure (1-3 handfuls as per soil test)+UREA (50kg/acre)",
    "Application Advice": "Apply DAP at planting + Manure, UREA top-dressed at knee-high"
  },
  {
    "Crop": "Avocado",
    "Min_pH": 5,
    "Max_pH": 6.5,
    "N (kg/ha)": 60,
    "P (kg/ha)": 40,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Avocado",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 60,
    "P (kg/ha)": 40,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (150-300g/hole),N:P:K(100-250g/-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (150-250g/hole as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. (150-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Pineapple",
    "Min_pH": 4.5,
    "Max_pH": 6,
    "N (kg/ha)": 60,
    "P (kg/ha)": 40,
    "K (kg/ha)": 90,
    "Fertilizer Recommendation": "N:P:K(200g/hole-when N & P are deficient)/TSP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with N:P:K:S/Ammonium Sulphate Nitrate (ASN) (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. +Sulphate of Potash/Muriate of Potash (MOP)",
    "Application Advice": "Basal N:P:K/TSP, after every 2 months alternate Sammonium Sulphate and Muriate of Potash (MOP)"
  },
  {
    "Crop": "Pineapple",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 60,
    "P (kg/ha)": 40,
    "K (kg/ha)": 90,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (100-250g/hole),N:P:K(50-100g/-when N & P are deficient)/TSP(50-100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(10-20kg/hole as per soil test) + Top dress with CAN (50-100g/hole as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. (150-250g/hole) +Sulphate of Potash/ Muriate of Potash",
    "Application Advice": "Basal N:P:K/TSP, after every 2 months alternate Sammonium Sulphate and Muriate of Potash (MOP)"
  },
  {
    "Crop": "Pineapple",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 60,
    "P (kg/ha)": 40,
    "K (kg/ha)": 90,
    "Fertilizer Recommendation": "DAP(200g/hole-when N & P are deficient)/DAP(100g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20kg/hole as per soil test) + Top dress with N:P:K:S/Ammonium Sulphate Nitrate (ASN) (150g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. +Sulphate of Potash/Muriate of Potash (MOP)",
    "Application Advice": "Basal DAP, after every 2 months alternate Sammonium Sulphate and Muriate of Potash (MOP)"
  },
  {
    "Crop": "Mango",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 40,
    "P (kg/ha)": 30,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Mango",
    "Min_pH": ">5.5",
    "Max_pH": "",
    "N (kg/ha)": 40,
    "P (kg/ha)": 30,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (150-300g/hole),N:P:K(100-250g/-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (150-250g/hole as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. (150-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Mango",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 40,
    "P (kg/ha)": 30,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "DAP (150-200g/hole as per soil test) + FYM (20-40kg/hole asper soil test) + After every 3 months UREA(100- 250g/hole as per soil test)",
    "Application Advice": "Basal DAP, UREA after every 3 months"
  },
  {
    "Crop": "Passion Fruit",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 100,
    "P (kg/ha)": 60,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "N:P:K(50-100g/hole-when N & P are deficient)/TSP(50-100g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium,  Magnesium - Zinc (50-150g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Passion Fruit",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 100,
    "P (kg/ha)": 60,
    "K (kg/ha)": 80,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (50-150g/hole),N:P:K(50-150g/-when N & P are deficient)/TSP(50-150g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(10-20kg/hole as per soil test) + every 3 months CAN (50-150g/hole as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. (50-150g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Passion Fruit",
    "Min_pH": 7,
    "Max_pH": "",
    "N (kg/ha)": 8.5,
    "P (kg/ha)": 60,
    "K (kg/ha)": "",
    "Fertilizer Recommendation": "DAP (50-100g/hole as per soil test) + FYM (10-20kg/hole as per soil test) + After every 3 months UREA(50-75g/hole as per soil test)",
    "Application Advice": "Basal DAP, UREA after every 3 months"
  },
  {
    "Crop": "Banana",
    "Min_pH": 5.5,
    "Max_pH": 7.5,
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 200,
    "Fertilizer Recommendation": "N:P:K(100-250g/hole-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn are deficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (100-250g/hole  as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium - Zinc (100-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Banana",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 150,
    "P (kg/ha)": 50,
    "K (kg/ha)": 200,
    "Fertilizer Recommendation": "Ag Lime/ Dolomitic Lime (150-300g/hole),N:P:K(100-250g/-when N & P are deficient)/TSP(100-250g/hole - when P, Ca, Zn aredeficient) as per soil test)+ FYM(20-40kg/hole as per soil test) + Top dress with CAN (150-250g/hole as per soil test). If Potassium, Calcium, Magnesium,Zn deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc. (150-250g/hole)",
    "Application Advice": "Basal N:P:K/TSP, CAN after every 3 months"
  },
  {
    "Crop": "Peas",
    "Min_pH": 6,
    "Max_pH": 7,
    "N (kg/ha)": 30,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "N:P:K (50-100kg/acre when N&P are deficient asper soil test) /TSP (50kg/acre when P, Ca, Zn are deficient as per soil test)+ Manure (1-3 handfuls as per soil test).If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP"
  },
  {
    "Crop": "Peas",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 30,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) + N:P:K (50-100kg/acre when N&P are deficientas per soil test)/TSP (50kg/acre when P, Ca, Zn are deficientas per soil test+Manure (1-3 handfuls as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal N:P:K/TSP"
  },
  {
    "Crop": "Peas",
    "Min_pH": 7,
    "Max_pH": "",
    "N (kg/ha)": 8.5,
    "P (kg/ha)": 60,
    "K (kg/ha)": 40,
    "Fertilizer Recommendation": "DAP (50-100kg/acre as per soil test) + Manure (1-3 handfuls as per soil test)",
    "Application Advice": "Basal DAP"
  },
  {
    "Crop": "Chili",
    "Min_pH": 5.5,
    "Max_pH": 7,
    "N (kg/ha)": 120,
    "P (kg/ha)": 40,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "N:P:K (50kg/acreWhen N & P are deficient)/TSP(50kg/acre when P, Ca & Zn are deficient) asper soil test +FYM (1-3 handfuls as per soil test) + top dressing (50-75kg/acre as per soil test) If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Chili",
    "Min_pH": "<5.5",
    "Max_pH": "",
    "N (kg/ha)": 120,
    "P (kg/ha)": 40,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "Lime (100-800kg/acre as per soil test) N:P:K (50kg/acre- when N & P are deficient)/ TSP 50kg/acre - when P, Ca & Zn are deficient) + FYM (1-3 handfuls as per soil test) + Top dressing  (CAN (50-75kg/acre as per soil test. If Potassium, Calcium, Magnesium,Zinc deficiency exists, use N:P:K Blend with Potassium, Calcium, Magnesium, Zinc.",
    "Application Advice": "Basal NPK/TSP, CAN in 2 splits after transplanting"
  },
  {
    "Crop": "Chili",
    "Min_pH": 7,
    "Max_pH": 8.5,
    "N (kg/ha)": 120,
    "P (kg/ha)": 40,
    "K (kg/ha)": 60,
    "Fertilizer Recommendation": "DAP (50kg/acre as per soil test) + FYM (1-3 Handfuls asper soil test) +Top dressing UREA(50-75 kg/acre as per soil test)",
    "Application Advice": "Basal DAP, UREA in 2 splits after transplanting"
  }
]

# Helper function to calculate suitability scores based on pH match
def calculate_suitability_scores(soil_ph, min_ph, max_ph):
    """
    Calculate suitability scores based on pH compatibility
    Returns: suitability_score, climate_match, soil_compatibility, seasonal_fit
    """
    try:
        # Convert pH values to float if possible
        soil_ph_float = float(soil_ph) if soil_ph else 7.0
        min_ph_float = float(min_ph) if str(min_ph).replace('<', '').replace('>', '').strip() else 0
        max_ph_float = float(max_ph) if str(max_ph).replace('<', '').replace('>', '').strip() else 14
        
        # Calculate soil compatibility based on pH range
        if str(min_ph).startswith('<') and soil_ph_float < min_ph_float:
            soil_compatibility = 80
        elif str(max_ph).startswith('>') and soil_ph_float > max_ph_float:
            soil_compatibility = 80
        elif min_ph_float <= soil_ph_float <= max_ph_float:
            soil_compatibility = 95
        elif min_ph_float - 0.5 <= soil_ph_float <= max_ph_float + 0.5:
            soil_compatibility = 75
        elif min_ph_float - 1 <= soil_ph_float <= max_ph_float + 1:
            soil_compatibility = 60
        else:
            soil_compatibility = 40
        
        # Other scores (simplified for this example)
        climate_match = 85  # Could be based on crop-climate zone matching
        seasonal_fit = 90   # Could be based on current season
        
        # Overall suitability score (weighted average)
        suitability_score = int((soil_compatibility * 0.5 + climate_match * 0.3 + seasonal_fit * 0.2))
        
        return suitability_score, climate_match, soil_compatibility, seasonal_fit
        
    except (ValueError, TypeError):
        # Default scores if pH values can't be parsed
        return 75, 80, 70, 80

# Helper function to estimate cost based on fertilizer type and area
def estimate_cost(fertilizer_recommendation, area_ha=1):
    """
    Very basic cost estimation based on fertilizer type
    In production, this would be more sophisticated
    """
    recommendation = fertilizer_recommendation.lower()
    
    if 'lime' in recommendation or 'gypsum' in recommendation:
        # Soil amendments are typically more expensive
        base_cost = Decimal('15000.00')
    elif 'manure' in recommendation and 'npk' not in recommendation:
        # Organic manure only
        base_cost = Decimal('5000.00')
    elif 'npk' in recommendation and 'urea' in recommendation:
        # Multiple fertilizers
        base_cost = Decimal('12000.00')
    elif 'dap' in recommendation:
        # DAP fertilizer
        base_cost = Decimal('8000.00')
    elif 'urea' in recommendation:
        # Urea only
        base_cost = Decimal('6000.00')
    elif 'npk' in recommendation:
        # NPK only
        base_cost = Decimal('10000.00')
    else:
        base_cost = Decimal('7000.00')
    
    # Adjust for area (assuming 1 hectare)
    return base_cost * Decimal(str(area_ha))

def run():
    created = 0
    updated = 0
    skipped = 0
    
    print(f"Starting fertilizer recommendation seeding for {len(recommendation_data)} records...")
    
    with transaction.atomic():
        for idx, item in enumerate(recommendation_data, 1):
            crop_name = item.get("Crop", "")
            if not crop_name:
                print(f"  Skipping record {idx}: No crop specified")
                skipped += 1
                continue
            
            try:
                # Get the crop object
                crop = Crop.objects.get(name=crop_name)
            except Crop.DoesNotExist:
                print(f"  Skipping {crop_name}: Crop not found in database")
                skipped += 1
                continue
            
            # Create a unique identifier for this recommendation
            # This could be based on crop + pH range + fertilizer type
            recommendation_text = item.get("Fertilizer Recommendation", "")
            
            # Extract main fertilizer type from recommendation
            fertilizer_type = "NPK Blend"
            if 'lime' in recommendation_text.lower():
                fertilizer_type = "Agricultural Lime"
            elif 'gypsum' in recommendation_text.lower():
                fertilizer_type = "Gypsum"
            elif 'dap' in recommendation_text.lower():
                fertilizer_type = "DAP"
            elif 'urea' in recommendation_text.lower():
                fertilizer_type = "Urea"
            elif 'can' in recommendation_text.lower():
                fertilizer_type = "CAN"
            elif 'tsp' in recommendation_text.lower():
                fertilizer_type = "TSP"
            
            try:
                # Get or create fertilizer object
                fertilizer, fert_created = Fertilizer.objects.get_or_create(
                    name=fertilizer_type,
                    defaults={
                        'type': 'Inorganic' if fertilizer_type not in ['Agricultural Lime', 'Gypsum', 'Manure'] else 'Soil Amendment',
                        'nitrogen_percent': Decimal('0'),
                        'phosphorus_percent': Decimal('0'),
                        'potassium_percent': Decimal('0'),
                        'application_rate': 'As per soil test',
                        'price_per_kg_kes': Decimal('50.00')
                    }
                )
                
                # For demonstration, using first ward and soil test
                # In production, you'd want to match these properly
                try:
                    ward = Ward.objects.first()
                except Ward.DoesNotExist:
                    print("  No wards found in database. Please seed wards first.")
                    return
                
                try:
                    soil_test = SoilTest.objects.first()
                except SoilTest.DoesNotExist:
                    soil_test = None
                
                # Get pH from soil test or use default
                soil_ph = 6.5  # Default
                if soil_test and hasattr(soil_test, 'ph_level'):
                    soil_ph = soil_test.ph_level
                
                # Calculate suitability scores
                min_ph = item.get("Min_pH", "")
                max_ph = item.get("Max_pH", "")
                suitability_score, climate_match, soil_compatibility, seasonal_fit = calculate_suitability_scores(
                    soil_ph, min_ph, max_ph
                )
                
                # Estimate cost (simplified)
                estimated_cost_kes = estimate_cost(recommendation_text)
                
                # Create reasoning text
                reasoning = f"""
                Crop: {crop_name}
                Optimal pH range: {min_ph} - {max_ph}
                Nutrient requirements: N={item.get('N (kg/ha)', 'N/A')} kg/ha, P={item.get('P (kg/ha)', 'N/A')} kg/ha, K={item.get('K (kg/ha)', 'N/A')} kg/ha
                Soil pH: {soil_ph}
                Recommendation based on: {fertilizer_type} application
                """
                
                # Create recommendation
                recommendation, rec_created = FertilizerRecommendation.objects.update_or_create(
                    crop=crop,
                    ward=ward,
                    recommended_fertilizer=fertilizer,
                    defaults={
                        'soil_test': soil_test,
                        'application_rate': 'Varies based on soil test results',
                        'application_timing': item.get("Application Advice", "Apply as recommended"),
                        'estimated_cost_kes': estimated_cost_kes,
                        'expected_yield_increase': '15-30%',
                        'roi': '2.5-3.5',
                        'environmental_notes': 'Follow recommended rates to minimize environmental impact',
                        'reasoning': reasoning.strip(),
                        'suitability_score': suitability_score,
                        'climate_match': climate_match,
                        'soil_compatibility': soil_compatibility,
                        'seasonal_fit': seasonal_fit,
                        'saved': False
                    }
                )
                
                if rec_created:
                    created += 1
                    print(f"  Created recommendation for {crop_name} (pH: {min_ph}-{max_ph})")
                else:
                    updated += 1
                    print(f"  Updated recommendation for {crop_name} (pH: {min_ph}-{max_ph})")
                    
            except Exception as e:
                print(f"  Error processing {crop_name}: {str(e)}")
                skipped += 1
    
    print("\nFertilizer recommendation seeding complete")
    print(f"   Created: {created}")
    print(f"   Updated: {updated}")
    print(f"   Skipped: {skipped}")
    print(f"   Total processed: {len(recommendation_data)}")


#################
# TO RUN
#################
# exec(open("apps/utils/seed_fertilizer_recomm_by_ph.py", encoding="utf-8").read())
# run()
#################