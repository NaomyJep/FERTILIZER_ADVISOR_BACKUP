import csv
import io
from django.utils.text import slugify
from django.db import transaction
from decimal import Decimal
from apps.core.models import (
    County, SubCounty, Ward, DistributionCentre, 
    Fertilizer, CentreFertilizerStock
) 

distribution_centres_data = [
  {
    "No": 1,
    "County": "Nakuru",
    "Sub-County": "Njoro",
    "Ward": "Njoro",
    "Organization": "NCPB",
    "DistributionCentreName": "NCPB Njoro Depot",
    "Latitude": -0.3352,
    "Longitude": 35.9446,
    "Government/Private": "Government",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4500
  },
  {
    "No": 2,
    "County": "Nakuru",
    "Sub-County": "Njoro",
    "Ward": "Njoro",
    "Organization": "NCPB",
    "DistributionCentreName": "NCPB Njoro Depot",
    "Latitude": -0.3352,
    "Longitude": 35.9446,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2000,
    "PriceMax": 4500
  },
  {
    "No": 3,
    "County": "Nakuru",
    "Sub-County": "Njoro",
    "Ward": "Njoro",
    "Organization": "NCPB",
    "DistributionCentreName": "NCPB Njoro Depot",
    "Latitude": -0.3352,
    "Longitude": 35.9446,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4500
  },
  {
    "No": 4,
    "County": "Nakuru",
    "Sub-County": "Molo",
    "Ward": "Molo",
    "Organization": "County Govt",
    "DistributionCentreName": "Molo Input Store",
    "Latitude": -0.2503,
    "Longitude": 35.7364,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 5,
    "County": "Nakuru",
    "Sub-County": "Molo",
    "Ward": "Molo",
    "Organization": "County Govt",
    "DistributionCentreName": "Molo Input Store",
    "Latitude": -0.2503,
    "Longitude": 35.7364,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 6,
    "County": "Nakuru",
    "Sub-County": "Naivasha",
    "Ward": "Viwandani",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Naivasha",
    "Latitude": -0.7167,
    "Longitude": 36.4323,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 7,
    "County": "Nakuru",
    "Sub-County": "Naivasha",
    "Ward": "Viwandani",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Naivasha",
    "Latitude": -0.7167,
    "Longitude": 36.4323,
    "Government/Private": "Private",
    "FertilizerType": "Urea",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 8,
    "County": "Uasin Gishu",
    "Sub-County": "Turbo",
    "Ward": "Kapsaos",
    "Organization": "NCPB",
    "DistributionCentreName": "Turbo Fertilizer Depot",
    "Latitude": 0.5618,
    "Longitude": 35.0432,
    "Government/Private": "Government",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4300
  },
  {
    "No": 9,
    "County": "Uasin Gishu",
    "Sub-County": "Turbo",
    "Ward": "Kapsaos",
    "Organization": "NCPB",
    "DistributionCentreName": "Turbo Fertilizer Depot",
    "Latitude": 0.5618,
    "Longitude": 35.0432,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4300
  },
  {
    "No": 10,
    "County": "Uasin Gishu",
    "Sub-County": "Soy",
    "Ward": "Soy",
    "Organization": "County Govt",
    "DistributionCentreName": "Soy Input Centre",
    "Latitude": 0.6784,
    "Longitude": 35.1211,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 11,
    "County": "Uasin Gishu",
    "Sub-County": "Soy",
    "Ward": "Soy",
    "Organization": "County Govt",
    "DistributionCentreName": "Soy Input Centre",
    "Latitude": 0.6784,
    "Longitude": 35.1211,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 12,
    "County": "Uasin Gishu",
    "Sub-County": "Eldoret East",
    "Ward": "Langas",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Eldoret",
    "Latitude": 0.5204,
    "Longitude": 35.2698,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5100
  },
  {
    "No": 13,
    "County": "Uasin Gishu",
    "Sub-County": "Eldoret East",
    "Ward": "Langas",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Eldoret",
    "Latitude": 0.5204,
    "Longitude": 35.2698,
    "Government/Private": "Private",
    "FertilizerType": "Urea",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5100
  },
  {
    "No": 14,
    "County": "Trans Nzoia",
    "Sub-County": "Kiminini",
    "Ward": "Kiminini",
    "Organization": "NCPB",
    "DistributionCentreName": "NCPB Kitale",
    "Latitude": 1.0157,
    "Longitude": 35.0062,
    "Government/Private": "Government",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4600
  },
  {
    "No": 15,
    "County": "Trans Nzoia",
    "Sub-County": "Kiminini",
    "Ward": "Kiminini",
    "Organization": "NCPB",
    "DistributionCentreName": "NCPB Kitale",
    "Latitude": 1.0157,
    "Longitude": 35.0062,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2500,
    "PriceMax": 4600
  },
  {
    "No": 16,
    "County": "Trans Nzoia",
    "Sub-County": "Endebess",
    "Ward": "Endebess",
    "Organization": "County Govt",
    "DistributionCentreName": "Endebess Input Store",
    "Latitude": 1.0734,
    "Longitude": 34.9918,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 17,
    "County": "Trans Nzoia",
    "Sub-County": "Endebess",
    "Ward": "Endebess",
    "Organization": "County Govt",
    "DistributionCentreName": "Endebess Input Store",
    "Latitude": 1.0734,
    "Longitude": 34.9918,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 18,
    "County": "Bungoma",
    "Sub-County": "Kanduyi",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Bungoma Input Centre",
    "Latitude": 0.5695,
    "Longitude": 34.5584,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4900
  },
  {
    "No": 19,
    "County": "Bungoma",
    "Sub-County": "Kanduyi",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Bungoma Input Centre",
    "Latitude": 0.5695,
    "Longitude": 34.5584,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4900
  },
  {
    "No": 20,
    "County": "Bungoma",
    "Sub-County": "Webuye East",
    "Ward": "Mihuu",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Webuye",
    "Latitude": 0.6002,
    "Longitude": 34.7719,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 21,
    "County": "Bungoma",
    "Sub-County": "Webuye East",
    "Ward": "Mihuu",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Webuye",
    "Latitude": 0.6002,
    "Longitude": 34.7719,
    "Government/Private": "Private",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 22,
    "County": "Kakamega",
    "Sub-County": "Lurambi",
    "Ward": "Butsotso East",
    "Organization": "County Govt",
    "DistributionCentreName": "Kakamega Agro Store",
    "Latitude": 0.2843,
    "Longitude": 34.7519,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4900
  },
  {
    "No": 23,
    "County": "Kakamega",
    "Sub-County": "Lurambi",
    "Ward": "Butsotso East",
    "Organization": "County Govt",
    "DistributionCentreName": "Kakamega Agro Store",
    "Latitude": 0.2843,
    "Longitude": 34.7519,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4900
  },
  {
    "No": 24,
    "County": "Kakamega",
    "Sub-County": "Mumias East",
    "Ward": "Malaha",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Mumias Farmers Agrovet",
    "Latitude": 0.3417,
    "Longitude": 34.4863,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3800,
    "PriceMax": 6200
  },
  {
    "No": 25,
    "County": "Kakamega",
    "Sub-County": "Mumias East",
    "Ward": "Malaha",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Mumias Farmers Agrovet",
    "Latitude": 0.3417,
    "Longitude": 34.4863,
    "Government/Private": "Private",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3800,
    "PriceMax": 6200
  },
  {
    "No": 26,
    "County": "Busia",
    "Sub-County": "Busia Town",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Busia Input Depot",
    "Latitude": 0.4608,
    "Longitude": 34.1115,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 27,
    "County": "Busia",
    "Sub-County": "Busia Town",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Busia Input Depot",
    "Latitude": 0.4608,
    "Longitude": 34.1115,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 28,
    "County": "Busia",
    "Sub-County": "Teso North",
    "Ward": "Malaba",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Malaba Agrovet",
    "Latitude": 0.6352,
    "Longitude": 34.2726,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4000,
    "PriceMax": 6500
  },
  {
    "No": 29,
    "County": "Siaya",
    "Sub-County": "Bondo",
    "Ward": "Central",
    "Organization": "County Govt",
    "DistributionCentreName": "Bondo Fertilizer Store",
    "Latitude": 0.2363,
    "Longitude": 34.2782,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5000
  },
  {
    "No": 30,
    "County": "Siaya",
    "Sub-County": "Bondo",
    "Ward": "Central",
    "Organization": "County Govt",
    "DistributionCentreName": "Bondo Fertilizer Store",
    "Latitude": 0.2363,
    "Longitude": 34.2782,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5000
  },
  {
    "No": 31,
    "County": "Kisumu",
    "Sub-County": "Kisumu East",
    "Ward": "Kolwa East",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Kolwa Agrovet",
    "Latitude": -0.0917,
    "Longitude": 34.768,
    "Government/Private": "Private",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4200,
    "PriceMax": 6800
  },
  {
    "No": 32,
    "County": "Kisumu",
    "Sub-County": "Kisumu East",
    "Ward": "Kolwa East",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Kolwa Agrovet",
    "Latitude": -0.0917,
    "Longitude": 34.768,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4200,
    "PriceMax": 6800
  },
  {
    "No": 33,
    "County": "Kisumu",
    "Sub-County": "Nyando",
    "Ward": "Awasi",
    "Organization": "County Govt",
    "DistributionCentreName": "Awasi Input Centre",
    "Latitude": -0.1844,
    "Longitude": 34.9486,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4800
  },
  {
    "No": 34,
    "County": "Migori",
    "Sub-County": "Rongo",
    "Ward": "North Kamagambo",
    "Organization": "Cooperative",
    "DistributionCentreName": "Rongo Coop Store",
    "Latitude": -0.7536,
    "Longitude": 34.6094,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3600,
    "PriceMax": 6000
  },
  {
    "No": 35,
    "County": "Migori",
    "Sub-County": "Rongo",
    "Ward": "North Kamagambo",
    "Organization": "Cooperative",
    "DistributionCentreName": "Rongo Coop Store",
    "Latitude": -0.7536,
    "Longitude": 34.6094,
    "Government/Private": "Private",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3600,
    "PriceMax": 6000
  },
  {
    "No": 36,
    "County": "Migori",
    "Sub-County": "Kuria West",
    "Ward": "Masaba",
    "Organization": "County Govt",
    "DistributionCentreName": "Masaba Input Store",
    "Latitude": -1.1554,
    "Longitude": 34.5072,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 37,
    "County": "Migori",
    "Sub-County": "Kuria West",
    "Ward": "Masaba",
    "Organization": "County Govt",
    "DistributionCentreName": "Masaba Input Store",
    "Latitude": -1.1554,
    "Longitude": 34.5072,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 38,
    "County": "Homa Bay",
    "Sub-County": "Ndhiwa",
    "Ward": "Kwabwai",
    "Organization": "County Govt",
    "DistributionCentreName": "Ndhiwa Agro Store",
    "Latitude": -0.9053,
    "Longitude": 34.4281,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4900
  },
  {
    "No": 39,
    "County": "Nyeri",
    "Sub-County": "Tetu",
    "Ward": "Dedan Kimathi",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Nyeri",
    "Latitude": -0.4167,
    "Longitude": 36.9514,
    "Government/Private": "Private",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2900,
    "PriceMax": 5500
  },
  {
    "No": 40,
    "County": "Nyeri",
    "Sub-County": "Tetu",
    "Ward": "Dedan Kimathi",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Nyeri",
    "Latitude": -0.4167,
    "Longitude": 36.9514,
    "Government/Private": "Private",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2900,
    "PriceMax": 5500
  },
  {
    "No": 41,
    "County": "Nyeri",
    "Sub-County": "Mathira East",
    "Ward": "Ruguru",
    "Organization": "County Govt",
    "DistributionCentreName": "Karatina Input Centre",
    "Latitude": -0.4812,
    "Longitude": 37.1263,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 42,
    "County": "Nyeri",
    "Sub-County": "Mathira East",
    "Ward": "Ruguru",
    "Organization": "County Govt",
    "DistributionCentreName": "Karatina Input Centre",
    "Latitude": -0.4812,
    "Longitude": 37.1263,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 43,
    "County": "Kirinyaga",
    "Sub-County": "Mwea East",
    "Ward": "Tebere",
    "Organization": "Minjingu",
    "DistributionCentreName": "Minjingu Tebere",
    "Latitude": -0.6623,
    "Longitude": 37.3035,
    "Government/Private": "Private",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3800,
    "PriceMax": 6200
  },
  {
    "No": 44,
    "County": "Kirinyaga",
    "Sub-County": "Mwea East",
    "Ward": "Tebere",
    "Organization": "Minjingu",
    "DistributionCentreName": "Minjingu Tebere",
    "Latitude": -0.6623,
    "Longitude": 37.3035,
    "Government/Private": "Private",
    "FertilizerType": "Phosphate",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3800,
    "PriceMax": 6200
  },
  {
    "No": 45,
    "County": "Kirinyaga",
    "Sub-County": "Kirinyaga Central",
    "Ward": "Kerugoya",
    "Organization": "County Govt",
    "DistributionCentreName": "Kerugoya Input Store",
    "Latitude": -0.4996,
    "Longitude": 37.2803,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 46,
    "County": "Embu",
    "Sub-County": "Manyatta",
    "Ward": "Ruguru",
    "Organization": "Yara",
    "DistributionCentreName": "Yara Embu",
    "Latitude": -0.5397,
    "Longitude": 37.4571,
    "Government/Private": "Private",
    "FertilizerType": "YaraMila",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4200,
    "PriceMax": 6800
  },
  {
    "No": 47,
    "County": "Embu",
    "Sub-County": "Runyenjes",
    "Ward": "Kyeni North",
    "Organization": "County Govt",
    "DistributionCentreName": "Runyenjes Input Store",
    "Latitude": -0.4236,
    "Longitude": 37.5487,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4900
  },
  {
    "No": 48,
    "County": "Meru",
    "Sub-County": "Imenti North",
    "Ward": "Municipality",
    "Organization": "MEA",
    "DistributionCentreName": "MEA Meru",
    "Latitude": 0.047,
    "Longitude": 37.6556,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3600,
    "PriceMax": 6000
  },
  {
    "No": 49,
    "County": "Meru",
    "Sub-County": "Imenti North",
    "Ward": "Municipality",
    "Organization": "MEA",
    "DistributionCentreName": "MEA Meru",
    "Latitude": 0.047,
    "Longitude": 37.6556,
    "Government/Private": "Private",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 3600,
    "PriceMax": 6000
  },
  {
    "No": 50,
    "County": "Meru",
    "Sub-County": "Tigania West",
    "Ward": "Athwana",
    "Organization": "County Govt",
    "DistributionCentreName": "Tigania Input Store",
    "Latitude": 0.2651,
    "Longitude": 37.8022,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4800
  },
  {
    "No": 51,
    "County": "Tharaka Nithi",
    "Sub-County": "Chuka",
    "Ward": "Magumoni",
    "Organization": "County Govt",
    "DistributionCentreName": "Chuka Input Store",
    "Latitude": -0.3332,
    "Longitude": 37.6421,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 52,
    "County": "Machakos",
    "Sub-County": "Machakos Town",
    "Ward": "Mua",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Machakos",
    "Latitude": -1.5177,
    "Longitude": 37.2634,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 53,
    "County": "Machakos",
    "Sub-County": "Machakos Town",
    "Ward": "Mua",
    "Organization": "KFA",
    "DistributionCentreName": "KFA Machakos",
    "Latitude": -1.5177,
    "Longitude": 37.2634,
    "Government/Private": "Private",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 54,
    "County": "Machakos",
    "Sub-County": "Masinga",
    "Ward": "Ekalakala",
    "Organization": "County Govt",
    "DistributionCentreName": "Ekalakala Input Store",
    "Latitude": -1.3054,
    "Longitude": 37.4882,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 55,
    "County": "Kitui",
    "Sub-County": "Kitui Central",
    "Ward": "Miambani",
    "Organization": "County Govt",
    "DistributionCentreName": "Kitui Input Store",
    "Latitude": -1.3741,
    "Longitude": 38.0106,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 56,
    "County": "Kitui",
    "Sub-County": "Kitui Central",
    "Ward": "Miambani",
    "Organization": "County Govt",
    "DistributionCentreName": "Kitui Input Store",
    "Latitude": -1.3741,
    "Longitude": 38.0106,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 57,
    "County": "Makueni",
    "Sub-County": "Wote",
    "Ward": "Muvau",
    "Organization": "County Govt",
    "DistributionCentreName": "Wote Agro Store",
    "Latitude": -1.7879,
    "Longitude": 37.6312,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 58,
    "County": "Kajiado",
    "Sub-County": "Kajiado North",
    "Ward": "Ngong",
    "Organization": "Private Agrovet",
    "DistributionCentreName": "Ngong Agrovet",
    "Latitude": -1.3667,
    "Longitude": 36.6439,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4200,
    "PriceMax": 6800
  },
  {
    "No": 59,
    "County": "Narok",
    "Sub-County": "Narok North",
    "Ward": "Olokurto",
    "Organization": "OCP Africa",
    "DistributionCentreName": "OCP Narok Hub",
    "Latitude": -1.0911,
    "Longitude": 35.8711,
    "Government/Private": "Private",
    "FertilizerType": "NPK Blends",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 3000,
    "PriceMax": 5800
  },
  {
    "No": 60,
    "County": "Bomet",
    "Sub-County": "Bomet Central",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Bomet Input Store",
    "Latitude": -0.7844,
    "Longitude": 35.3429,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 61,
    "County": "Kericho",
    "Sub-County": "Belgut",
    "Ward": "Chaik",
    "Organization": "County Govt",
    "DistributionCentreName": "Belgut Agro Store",
    "Latitude": -0.1987,
    "Longitude": 35.4774,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 62,
    "County": "Nandi",
    "Sub-County": "Nandi hills",
    "Ward": "Chemelil",
    "Organization": "County Govt",
    "DistributionCentreName": "Nandi hills Input Store",
    "Latitude": 0.1032,
    "Longitude": 35.1841,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4700
  },
  {
    "No": 63,
    "County": "Laikipia",
    "Sub-County": "Laikipia East",
    "Ward": "Nanyuki",
    "Organization": "Amiran",
    "DistributionCentreName": "Amiran Nanyuki",
    "Latitude": 0.0104,
    "Longitude": 37.0736,
    "Government/Private": "Private",
    "FertilizerType": "Specialty Fertilizers",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 5000,
    "PriceMax": 9500
  },
  {
    "No": 64,
    "County": "Isiolo",
    "Sub-County": "Isiolo Central",
    "Ward": "Wabera",
    "Organization": "County Govt",
    "DistributionCentreName": "Isiolo Input Store",
    "Latitude": 0.3546,
    "Longitude": 37.5822,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4900
  },
  {
    "No": 65,
    "County": "Marsabit",
    "Sub-County": "Saku",
    "Ward": "Township",
    "Organization": "County Govt",
    "DistributionCentreName": "Marsabit Input Store",
    "Latitude": 2.3347,
    "Longitude": 37.994,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5000
  },
  {
    "No": 66,
    "County": "Turkana",
    "Sub-County": "Turkana Central",
    "Ward": "Kanamkemer",
    "Organization": "County Govt",
    "DistributionCentreName": "Lodwar Input Store",
    "Latitude": 3.1191,
    "Longitude": 35.5964,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 67,
    "County": "West Pokot",
    "Sub-County": "Kapenguria",
    "Ward": "Riwo",
    "Organization": "County Govt",
    "DistributionCentreName": "Kapenguria Agro Store",
    "Latitude": 1.2417,
    "Longitude": 35.1119,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2600,
    "PriceMax": 4800
  },
  {
    "No": 68,
    "County": "Samburu",
    "Sub-County": "Samburu East",
    "Ward": "Waso",
    "Organization": "County Govt",
    "DistributionCentreName": "Maralal Input Store",
    "Latitude": 1.0969,
    "Longitude": 36.698,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2800,
    "PriceMax": 5200
  },
  {
    "No": 69,
    "County": "Kilifi",
    "Sub-County": "Kilifi South",
    "Ward": "Shimo la Tewa",
    "Organization": "County Govt",
    "DistributionCentreName": "Kilifi Input Store",
    "Latitude": -3.6423,
    "Longitude": 39.8492,
    "Government/Private": "Government",
    "FertilizerType": "NPK",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5000
  },
  {
    "No": 70,
    "County": "Kwale",
    "Sub-County": "Matuga",
    "Ward": "Waa Ngombeni",
    "Organization": "County Govt",
    "DistributionCentreName": "Waa Input Store",
    "Latitude": -4.1796,
    "Longitude": 39.4561,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 4900
  },
  {
    "No": 71,
    "County": "Taita Taveta",
    "Sub-County": "Voi",
    "Ward": "Kaloleni",
    "Organization": "County Govt",
    "DistributionCentreName": "Voi Agro Store",
    "Latitude": -3.3965,
    "Longitude": 38.5566,
    "Government/Private": "Government",
    "FertilizerType": "CAN",
    "HasSubsidizedFertilizer": "Yes",
    "PriceMin": 2700,
    "PriceMax": 5000
  },
  {
    "No": 72,
    "County": "Mombasa",
    "Sub-County": "Changamwe",
    "Ward": "Airport",
    "Organization": "Private Distributor",
    "DistributionCentreName": "Mombasa Fertilizer Hub",
    "Latitude": -4.035,
    "Longitude": 39.6366,
    "Government/Private": "Private",
    "FertilizerType": "DAP",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4500,
    "PriceMax": 7200
  },
  {
    "No": 73,
    "County": "Mombasa",
    "Sub-County": "Changamwe",
    "Ward": "Airport",
    "Organization": "Private Distributor",
    "DistributionCentreName": "Mombasa Fertilizer Hub",
    "Latitude": -4.035,
    "Longitude": 39.6366,
    "Government/Private": "Private",
    "FertilizerType": "Urea",
    "HasSubsidizedFertilizer": "No",
    "PriceMin": 4500,
    "PriceMax": 7200
  }
]


def run():
    """
    Seed distribution centres from the provided JSON data
    """
    created_count = 0
    updated_count = 0
    skipped_count = 0
    skipped_county_count = 0
    skipped_subcounty_count = 0
    skipped_ward_count = 0
    
    # First, let's create a mapping of county names from your data to the standardized county names
    county_name_mapping = {
        'Trans Nzoia': 'Trans Nzoia',
        'Uasin Gishu': 'Uasin Gishu',
        'Taita Taveta': 'Taita-Taveta',
        'Tharaka Nithi': 'Tharaka-Nithi',
        'Elgeyo-Marakwet': 'Elgeyo-Marakwet',
        "Murang'a": "Murang'a"
    }
    
    for item in distribution_centres_data:
        try:
            # --------------------
            # Map county name
            # --------------------
            county_name = item['County']
            
            # Apply mapping if needed
            standardized_county_name = county_name_mapping.get(county_name, county_name)
            
            # Handle "Taita Taveta" vs "Taita-Taveta"
            if county_name == 'Taita Taveta':
                standardized_county_name = 'Taita-Taveta'
            elif county_name == 'Tharaka Nithi':
                standardized_county_name = 'Tharaka-Nithi'
            elif county_name == 'Elgeyo-Marakwet':
                standardized_county_name = 'Elgeyo-Marakwet'
            
            # Try to find the county
            try:
                county = County.objects.get(name__iexact=standardized_county_name)
            except County.DoesNotExist:
                # Try alternative name formats
                try:
                    county = County.objects.get(name__icontains=county_name)
                except County.DoesNotExist:
                    print(f"County not found: {county_name} (tried: {standardized_county_name})")
                    skipped_county_count += 1
                    continue
            
            # --------------------
            # Handle SubCounty
            # --------------------
            # sub_county_name = item['Sub-County']
            # sub_county, sub_created = SubCounty.objects.get_or_create(
            #     name=sub_county_name,
            #     county=county,
            #     defaults={'code': f"{county.code}_{sub_county_name.replace(' ', '_').upper()}"}
            # )
            sub_county_name = item['Sub-County']

            try:
                sub_county = SubCounty.objects.get(name__iexact=item['Sub-County'], county=county)
            except SubCounty.DoesNotExist:
                print(f"SubCounty not found: {sub_county_name}")
                skipped_subcounty_count += 1
                continue
        
            # --------------------
            # Handle Ward
            # --------------------
            ward_name = item['Ward']
            # ward, ward_created = Ward.objects.get_or_create(
            #     name=ward_name,
            #     sub_county=sub_county,
            #     defaults={'code': f"{sub_county.code}_{ward_name.replace(' ', '_').upper()}"}
            # )
            try:
                ward = Ward.objects.get(name__iexact=item['Ward'], sub_county=sub_county)
            except Ward.DoesNotExist:
                print(f"Ward not found: {ward_name}")
                skipped_ward_count += 1
                continue
            
            # --------------------
            # Map centre_type from Organization
            # --------------------
            organization = item['Organization']
            centre_type_map = {
                'NCPB': 'ncpb',
                'County Govt': 'ncpb',  # County stores act like NCPB depots
                'KFA': 'cooperative',
                'Cooperative': 'cooperative',
                'Private Agrovet': 'agrovet',
                'Private Distributor': 'private',
                'Minjingu': 'private',
                'MEA': 'private',
                'Yara': 'private',
                'Amiran': 'private',
                'OCP Africa': 'private'
            }
            
            centre_type = centre_type_map.get(organization, 'private')
            
            # --------------------
            # Map HasSubsidizedFertilizer to services
            # --------------------
            services = []
            if item['HasSubsidizedFertilizer'] == 'Yes':
                services.append('subsidized_fertilizer')
            
            # Add generic services based on organization type
            if centre_type == 'ncpb':
                services.extend(['government_subsidy', 'bulk_purchase'])
            elif centre_type == 'agrovet':
                services.extend(['retail_sales', 'agronomy_advice'])
            elif centre_type == 'cooperative':
                services.extend(['member_discounts', 'credit_schemes'])
            
            # --------------------
            # Create or update DistributionCentre
            # --------------------
            # First, check if a centre with this name already exists in this location
            existing_centre = DistributionCentre.objects.filter(
                name=item['DistributionCentreName'],
                county=county,
                sub_county=sub_county
            ).first()
            
            if existing_centre:
                # Update existing centre
                existing_centre.centre_type = centre_type
                existing_centre.ward = ward
                existing_centre.address = f"{sub_county_name}, {county_name}"
                existing_centre.latitude = item['Latitude']
                existing_centre.longitude = item['Longitude']
                existing_centre.services = services
                existing_centre.save()
                updated_count += 1
                print(f"Updated: {existing_centre.name}")
            else:
                # Create new centre
                DistributionCentre.objects.create(
                    name=item['DistributionCentreName'],
                    centre_type=centre_type,
                    county=county,
                    sub_county=sub_county,
                    ward=ward,
                    address=f"{sub_county_name}, {county_name}",
                    latitude=item['Latitude'],
                    longitude=item['Longitude'],
                    services=services
                )
                created_count += 1
                print(f"Created: {item['DistributionCentreName']}")
                
        except Exception as e:
            print(f"Error processing {item.get('DistributionCentreName', 'Unknown')}: {str(e)}")
            skipped_count += 1
            continue
    
    # Print summary
    print("\n" + "="*50)
    print("SEEDING SUMMARY")
    print("="*50)
    print(f"Total records in data: {len(data)}")
    print(f"Created: {created_count}")
    print(f"Updated: {updated_count}")
    print(f"Skipped: {skipped_count}")
    print(f"Successfully processed: {created_count + updated_count}")
    print("="*50)


####################
### RUN IN SHELL ###
####################

# exec(open("apps/utils/seed_fertilizer_distr_centres.py", encoding='utf-8').read())
# run()