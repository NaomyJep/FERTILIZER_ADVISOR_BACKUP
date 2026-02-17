from django.utils.text import slugify
from apps.core.models import County, SubCounty, Ward

# -----------------------------
# Helpers
# -----------------------------
def county_id(name):
    return slugify(name).replace('-', '_')

def subcounty_id(name, county_name):
    return f"{slugify(county_name)}_{slugify(name)}".replace('-', '_')

def ward_id(name, subcounty_name):
    return f"{slugify(subcounty_name)}_{slugify(name)}".replace('-', '_')

# -----------------------------
# Data :remember latitude and 
# longitude shouldnt be none
# -----------------------------
data = [
  {"subCounty": "Subukia", "county": "Nakuru"},
  {"subCounty": "Njoro", "county": "Nakuru"},
  {"subCounty": "Njoro", "county": "Nakuru"},
  {"subCounty": "Molo", "county": "Nakuru"},
  {"subCounty": "Molo", "county": "Nakuru"},
  {"subCounty": "Naivasha", "county": "Nakuru"},
  {"subCounty": "Naivasha", "county": "Nakuru"},
  {"subCounty": "Gilgil", "county": "Nakuru"},
  {"subCounty": "Nakuru Town East", "county": "Nakuru"},
  {"subCounty": "Nakuru Town West", "county": "Nakuru"},
  {"subCounty": "Bahati", "county": "Nakuru"},
  {"subCounty": "Kuresoi South", "county": "Nakuru"},

  {"subCounty": "Luanda", "county": "Vihiga"},
  {"subCounty": "Luanda", "county": "Vihiga"},
  {"subCounty": "Emuhaya", "county": "Vihiga"},
  {"subCounty": "Hamisi", "county": "Vihiga"},
  {"subCounty": "Sabatia", "county": "Vihiga"},

  {"subCounty": "Tinderet", "county": "Nandi"},
  {"subCounty": "Kapsabet", "county": "Nandi"},
  {"subCounty": "Nandi Hills", "county": "Nandi"},
  {"subCounty": "Aldai", "county": "Nandi"},
  {"subCounty": "Chesumei", "county": "Nandi"},
  {"subCounty": "Mosop", "county": "Nandi"},

  {"subCounty": "Moiben", "county": "Uasin Gishu"},
  {"subCounty": "Moiben", "county": "Uasin Gishu"},
  {"subCounty": "Kapsaret", "county": "Uasin Gishu"},
  {"subCounty": "Kapsaret", "county": "Uasin Gishu"},
  {"subCounty": "Turbo", "county": "Uasin Gishu"},
  {"subCounty": "Ainabkoi", "county": "Uasin Gishu"},
  {"subCounty": "Soy", "county": "Uasin Gishu"},
  {"subCounty": "Sotik", "county": "Bomet"},
  {"subCounty": "Bomet Central", "county": "Bomet"},
  {"subCounty": "Bomet East", "county": "Bomet"},
  {"subCounty": "Chepalungu", "county": "Bomet"},
  {"subCounty": "Konoin", "county": "Bomet"},

  {"subCounty": "Laikipia East", "county": "Laikipia"},
  {"subCounty": "Laikipia East", "county": "Laikipia"},
  {"subCounty": "Laikipia North", "county": "Laikipia"},
  {"subCounty": "Laikipia West", "county": "Laikipia"},

  {"subCounty": "Mwea", "county": "Kirinyaga"},
  {"subCounty": "Kirinyaga Central", "county": "Kirinyaga"},
  {"subCounty": "Gichugu", "county": "Kirinyaga"},
  {"subCounty": "Ndia", "county": "Kirinyaga"},

  {"subCounty": "Githunguri", "county": "Kiambu"},
  {"subCounty": "Ruiru", "county": "Kiambu"},
  {"subCounty": "Thika Town", "county": "Kiambu"},
  {"subCounty": "Limuru", "county": "Kiambu"},
  {"subCounty": "Kikuyu", "county": "Kiambu"},
  {"subCounty": "Kabete", "county": "Kiambu"},
  {"subCounty": "Gatundu South", "county": "Kiambu"},
  {"subCounty": "Gatundu North", "county": "Kiambu"},
  {"subCounty": "Juja", "county": "Kiambu"},
  {"subCounty": "Kiambaa", "county": "Kiambu"},
  {"subCounty": "Lari", "county": "Kiambu"},

  {"subCounty": "Kitale", "county": "Trans-Nzoia"},
  {"subCounty": "Endebess", "county": "Trans-Nzoia"},
  {"subCounty": "Kwanza", "county": "Trans-Nzoia"},
  {"subCounty": "Saboti", "county": "Trans-Nzoia"},
  {"subCounty": "Cherangany", "county": "Trans-Nzoia"},

  {"subCounty": "Bungoma Central", "county": "Bungoma"},
  {"subCounty": "Webuye East", "county": "Bungoma"},
  {"subCounty": "Webuye West", "county": "Bungoma"},
  {"subCounty": "Kimilili", "county": "Bungoma"},
  {"subCounty": "Kanduyi", "county": "Bungoma"},
  {"subCounty": "Mt Elgon", "county": "Bungoma"},
  {"subCounty": "Tongaren", "county": "Bungoma"},
  {"subCounty": "Kakamega Central", "county": "Kakamega"},
  {"subCounty": "Lurambi", "county": "Kakamega"},
  {"subCounty": "Navakholo", "county": "Kakamega"},
  {"subCounty": "Likuyani", "county": "Kakamega"},
  {"subCounty": "Malava", "county": "Kakamega"},
  {"subCounty": "Butere", "county": "Kakamega"},
  {"subCounty": "Mumias East", "county": "Kakamega"},
  {"subCounty": "Mumias West", "county": "Kakamega"},
  {"subCounty": "Kisumu Central", "county": "Kisumu"},
  {"subCounty": "Kisumu East", "county": "Kisumu"},
  {"subCounty": "Kisumu West", "county": "Kisumu"},
  {"subCounty": "Nyakach", "county": "Kisumu"},
  {"subCounty": "Muhoroni", "county": "Kisumu"},
  {"subCounty": "Nyando", "county": "Kisumu"},

  {"subCounty": "Kericho", "county": "Kericho"},
  {"subCounty": "Ainamoi", "county": "Kericho"},
  {"subCounty": "Bureti", "county": "Kericho"},
  {"subCounty": "Belgut", "county": "Kericho"},
  {"subCounty": "Sigowet/Soin", "county": "Kericho"},
  {"subCounty": "Kipkelion East", "county": "Kericho"},
  {"subCounty": "Kipkelion West", "county": "Kericho"},
  {"subCounty": "Nyeri Central", "county": "Nyeri"},
  {"subCounty": "Mathira East", "county": "Nyeri"},
  {"subCounty": "Mathira West", "county": "Nyeri"},
  {"subCounty": "Othaya", "county": "Nyeri"},
  {"subCounty": "Tetu", "county": "Nyeri"},
  {"subCounty": "Kieni East", "county": "Nyeri"},
  {"subCounty": "Kieni West", "county": "Nyeri"},
  {"subCounty": "Mukurweini", "county": "Nyeri"},

  {"subCounty": "Westlands", "county": "Nairobi"},
  {"subCounty": "Dagoretti North", "county": "Nairobi"},
  {"subCounty": "Dagoretti South", "county": "Nairobi"},
  {"subCounty": "Langata", "county": "Nairobi"},
  {"subCounty": "Kibra", "county": "Nairobi"},
  {"subCounty": "Roysambu", "county": "Nairobi"},
  {"subCounty": "Kasarani", "county": "Nairobi"},
  {"subCounty": "Ruaraka", "county": "Nairobi"},
  {"subCounty": "Embakasi South", "county": "Nairobi"},
  {"subCounty": "Embakasi North", "county": "Nairobi"},
  {"subCounty": "Embakasi Central", "county": "Nairobi"},
  {"subCounty": "Embakasi East", "county": "Nairobi"},
  {"subCounty": "Embakasi West", "county": "Nairobi"},
  {"subCounty": "Makadara", "county": "Nairobi"},
  {"subCounty": "Kamukunji", "county": "Nairobi"},
  {"subCounty": "Starehe", "county": "Nairobi"},
  {"subCounty": "Mathare", "county": "Nairobi"},

  {"subCounty": "Imenti North", "county": "Meru"},
  {"subCounty": "Imenti Central", "county": "Meru"},
  {"subCounty": "Imenti South", "county": "Meru"},
  {"subCounty": "Buuri", "county": "Meru"},
  {"subCounty": "Igembe South", "county": "Meru"},
  {"subCounty": "Igembe Central", "county": "Meru"},
  {"subCounty": "Igembe North", "county": "Meru"},
  {"subCounty": "Tigania West", "county": "Meru"},
  {"subCounty": "Tigania East", "county": "Meru"},

  {"subCounty": "Manyatta", "county": "Embu"},
  {"subCounty": "Runyenjes", "county": "Embu"},
  {"subCounty": "Mbeere South", "county": "Embu"},
  {"subCounty": "Mbeere North", "county": "Embu"},

  {"subCounty": "Machakos Town", "county": "Machakos"},
  {"subCounty": "Mavoko", "county": "Machakos"},
  {"subCounty": "Kangundo", "county": "Machakos"},
  {"subCounty": "Matungulu", "county": "Machakos"},
  {"subCounty": "Kathiani", "county": "Machakos"},
  {"subCounty": "Yatta", "county": "Machakos"},
  {"subCounty": "Masinga", "county": "Machakos"},
  {"subCounty": "Mwala", "county": "Machakos"},

  {"subCounty": "Makueni", "county": "Makueni"},
  {"subCounty": "Mbooni", "county": "Makueni"},
  {"subCounty": "Kilome", "county": "Makueni"},
  {"subCounty": "Kaiti", "county": "Makueni"},
  {"subCounty": "Kibwezi West", "county": "Makueni"},
  {"subCounty": "Kibwezi East", "county": "Makueni"},

  {"subCounty": "Kitui Central", "county": "Kitui"},
  {"subCounty": "Kitui South", "county": "Kitui"},
  {"subCounty": "Kitui East", "county": "Kitui"},
  {"subCounty": "Kitui West", "county": "Kitui"},
  {"subCounty": "Mwingi North", "county": "Kitui"},
  {"subCounty": "Mwingi Central", "county": "Kitui"},
  {"subCounty": "Mwingi West", "county": "Kitui"},

  {"subCounty": "Murang'a", "county": "Murang'a"},
  {"subCounty": "Kangema", "county": "Murang'a"},
  {"subCounty": "Mathioya", "county": "Murang'a"},
  {"subCounty": "Kahuro", "county": "Murang'a"},
  {"subCounty": "Maragua", "county": "Murang'a"},
  {"subCounty": "Kandara", "county": "Murang'a"},
  {"subCounty": "Gatanga", "county": "Murang'a"},
  {"subCounty": "Kigumo", "county": "Murang'a"},

  {"subCounty": "Ol Kalou", "county": "Nyandarua"},
  {"subCounty": "Ol Joro Orok", "county": "Nyandarua"},
  {"subCounty": "Ndaragwa", "county": "Nyandarua"},
  {"subCounty": "Kipipiri", "county": "Nyandarua"},
  {"subCounty": "Kinangop", "county": "Nyandarua"},

  {"subCounty": "Kajiado Central", "county": "Kajiado"},
  {"subCounty": "Kajiado North", "county": "Kajiado"},
  {"subCounty": "Kajiado East", "county": "Kajiado"},
  {"subCounty": "Kajiado West", "county": "Kajiado"},
  {"subCounty": "Loitokitok", "county": "Kajiado"},
  {"subCounty": "Kajiado East", "county": "Kajiado"},

  {"subCounty": "Narok Town", "county": "Narok"},
  {"subCounty": "Narok North", "county": "Narok"},
  {"subCounty": "Narok East", "county": "Narok"},
  {"subCounty": "Narok South", "county": "Narok"},
  {"subCounty": "Narok West", "county": "Narok"},
  {"subCounty": "Trans Mara East", "county": "Narok"},
  {"subCounty": "Trans Mara West", "county": "Narok"},

  {"subCounty": "Kisii Central", "county": "Kisii"},
  {"subCounty": "Kitutu Chache South", "county": "Kisii"},
  {"subCounty": "Kitutu Chache North", "county": "Kisii"},
  {"subCounty": "Nyaribari Masaba", "county": "Kisii"},
  {"subCounty": "Nyaribari Chache", "county": "Kisii"},
  {"subCounty": "Bomachoge Borabu", "county": "Kisii"},
  {"subCounty": "Bomachoge Chache", "county": "Kisii"},
  {"subCounty": "South Mugirango", "county": "Kisii"},
  {"subCounty": "Bonchari", "county": "Kisii"},

  {"subCounty": "Nyamira North", "county": "Nyamira"},
  {"subCounty": "Manga", "county": "Nyamira"},
  {"subCounty": "Masaba North", "county": "Nyamira"},
  {"subCounty": "Borabu", "county": "Nyamira"},

  {"subCounty": "Alego Usonga", "county": "Siaya"},
  {"subCounty": "Gem", "county": "Siaya"},
  {"subCounty": "Ugenya", "county": "Siaya"},
  {"subCounty": "Ugunja", "county": "Siaya"},
  {"subCounty": "Bondo", "county": "Siaya"},
  {"subCounty": "Rarieda", "county": "Siaya"},

  {"subCounty": "Homa Bay Town", "county": "Homa Bay"},
  {"subCounty": "Rachuonyo North", "county": "Homa Bay"},
  {"subCounty": "Rachuonyo East", "county": "Homa Bay"},
  {"subCounty": "Rachuonyo South", "county": "Homa Bay"},
  {"subCounty": "Rangwe", "county": "Homa Bay"},
  {"subCounty": "Suba North", "county": "Homa Bay"},
  {"subCounty": "Suba South", "county": "Homa Bay"},
  {"subCounty": "Ndhiwa", "county": "Homa Bay"},
  {"subCounty": "Mbita", "county": "Homa Bay"},

  {"subCounty": "Suna East", "county": "Migori"},
  {"subCounty": "Suna West", "county": "Migori"},
  {"subCounty": "Awendo", "county": "Migori"},
  {"subCounty": "Rongo", "county": "Migori"},
  {"subCounty": "Uriri", "county": "Migori"},
  {"subCounty": "Nyatike", "county": "Migori"},
  {"subCounty": "Kuria West", "county": "Migori"},
  {"subCounty": "Kuria East", "county": "Migori"},

  {"subCounty": "Mvita", "county": "Mombasa"},
  {"subCounty": "Changamwe", "county": "Mombasa"},
  {"subCounty": "Jomvu", "county": "Mombasa"},
  {"subCounty": "Kisauni", "county": "Mombasa"},
  {"subCounty": "Likoni", "county": "Mombasa"},
  {"subCounty": "Nyali", "county": "Mombasa"},

  {"subCounty": "Kilifi North", "county": "Kilifi"},
  {"subCounty": "Kilifi South", "county": "Kilifi"},
  {"subCounty": "Malindi", "county": "Kilifi"},
  {"subCounty": "Magarini", "county": "Kilifi"},
  {"subCounty": "Ganze", "county": "Kilifi"},
  {"subCounty": "Rabai", "county": "Kilifi"},
  {"subCounty": "Kaloleni", "county": "Kilifi"},

  {"subCounty": "Matuga", "county": "Kwale"},
  {"subCounty": "Msambweni", "county": "Kwale"},
  {"subCounty": "Lunga Lunga", "county": "Kwale"},
  {"subCounty": "Kinango", "county": "Kwale"},

  {"subCounty": "Wundanyi", "county": "Taita-Taveta"},
  {"subCounty": "Voi", "county": "Taita-Taveta"},
  {"subCounty": "Taveta", "county": "Taita-Taveta"},
  {"subCounty": "Mwatate", "county": "Taita-Taveta"},

  {"subCounty": "Lamu East", "county": "Lamu"},
  {"subCounty": "Lamu West", "county": "Lamu"},

  {"subCounty": "Galole", "county": "Tana River"},
  {"subCounty": "Garsen", "county": "Tana River"},
  {"subCounty": "Bura", "county": "Tana River"},

  {"subCounty": "Garissa Township", "county": "Garissa"},
  {"subCounty": "Balambala", "county": "Garissa"},
  {"subCounty": "Dadaab", "county": "Garissa"},
  {"subCounty": "Lagdera", "county": "Garissa"},
  {"subCounty": "Fafi", "county": "Garissa"},
  {"subCounty": "Ijara", "county": "Garissa"},

  {"subCounty": "Wajir East", "county": "Wajir"},
  {"subCounty": "Wajir North", "county": "Wajir"},
  {"subCounty": "Wajir South", "county": "Wajir"},
  {"subCounty": "Wajir West", "county": "Wajir"},
  {"subCounty": "Eldas", "county": "Wajir"},
  {"subCounty": "Tarbaj", "county": "Wajir"},

  {"subCounty": "Mandera East", "county": "Mandera"},
  {"subCounty": "Mandera North", "county": "Mandera"},
  {"subCounty": "Mandera South", "county": "Mandera"},
  {"subCounty": "Mandera West", "county": "Mandera"},
  {"subCounty": "Banissa", "county": "Mandera"},
  {"subCounty": "Lafey", "county": "Mandera"},

  {"subCounty": "Saku", "county": "Marsabit"},
  {"subCounty": "North Horr", "county": "Marsabit"},
  {"subCounty": "Laisamis", "county": "Marsabit"},
  {"subCounty": "Moyale", "county": "Marsabit"},

  {"subCounty": "Isiolo", "county": "Isiolo"},
  {"subCounty": "Garbatulla", "county": "Isiolo"},
  {"subCounty": "Merti", "county": "Isiolo"},

  {"subCounty": "Samburu Central", "county": "Samburu"},
  {"subCounty": "Samburu North", "county": "Samburu"},
  {"subCounty": "Samburu East", "county": "Samburu"},

  {"subCounty": "Turkana Central", "county": "Turkana"},
  {"subCounty": "Turkana North", "county": "Turkana"},
  {"subCounty": "Turkana South", "county": "Turkana"},
  {"subCounty": "Turkana East", "county": "Turkana"},
  {"subCounty": "Turkana West", "county": "Turkana"},
  {"subCounty": "Loima", "county": "Turkana"},

  {"subCounty": "West Pokot", "county": "West Pokot"},
  {"subCounty": "Pokot South", "county": "West Pokot"},
  {"subCounty": "Pokot North", "county": "West Pokot"},
  {"subCounty": "Pokot Central", "county": "West Pokot"},

  {"subCounty": "Keiyo North", "county": "Elgeyo-Marakwet"},
  {"subCounty": "Keiyo South", "county": "Elgeyo-Marakwet"},
  {"subCounty": "Marakwet East", "county": "Elgeyo-Marakwet"},
  {"subCounty": "Marakwet West", "county": "Elgeyo-Marakwet"},

  {"subCounty": "Baringo Central", "county": "Baringo"},
  {"subCounty": "Baringo North", "county": "Baringo"},
  {"subCounty": "Baringo South", "county": "Baringo"},
  {"subCounty": "Koibatek", "county": "Baringo"},
  {"subCounty": "Mogotio", "county": "Baringo"},
  {"subCounty": "Tiaty", "county": "Baringo"},

  {"subCounty": "Busia", "county": "Busia"},
  {"subCounty": "Teso North", "county": "Busia"},
  {"subCounty": "Teso South", "county": "Busia"},
  {"subCounty": "Nambale", "county": "Busia"},
  {"subCounty": "Butula", "county": "Busia"},
  {"subCounty": "Samia", "county": "Busia"},
  {"subCounty": "Budalangi", "county": "Busia"},

  {"subCounty": "Chuka/Igambangombe", "county": "Tharaka-Nithi"},
  {"subCounty": "Tharaka North", "county": "Tharaka-Nithi"},
  {"subCounty": "Tharaka South", "county": "Tharaka-Nithi"},
  {"subCounty": "Maara", "county": "Tharaka-Nithi"},
]

# -----------------------------
# Runner
# -----------------------------
from apps.core.models import County, SubCounty, Ward
from decimal import Decimal

def run():
    for item in data:
        county_name = item["county"].strip()
        subcounty_name = item["subCounty"].strip()

        # 1. Get or create county
        county, _ = County.objects.get_or_create(
            name=county_name
        )

        # 2. Get or create subcounty linked to county
        subcounty, created = SubCounty.objects.get_or_create(
            name=subcounty_name,
            county=county
        )

        status = "CREATED" if created else "EXISTS"
        print(f"{status}: {subcounty.name} → {county.name}")


    #################
    # TO RUN
    #################
    # exec(open("location_subcounty_to_county.py").read())
    # run()
    # ##############