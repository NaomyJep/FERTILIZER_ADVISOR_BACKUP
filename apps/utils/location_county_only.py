from apps.core.models import County  

counties_data = [
    {"name": "Mombasa", "code": "001"},
    {"name": "Kwale", "code": "002"},
    {"name": "Kilifi", "code": "003"},
    {"name": "Tana River", "code": "004"},
    {"name": "Lamu", "code": "005"},
    {"name": "Taita-Taveta", "code": "006"},
    {"name": "Garissa", "code": "007"},
    {"name": "Wajir", "code": "008"},
    {"name": "Mandera", "code": "009"},
    {"name": "Marsabit", "code": "010"},
    {"name": "Isiolo", "code": "011"},
    {"name": "Meru", "code": "012"},
    {"name": "Tharaka-Nithi", "code": "013"},
    {"name": "Embu", "code": "014"},
    {"name": "Kitui", "code": "015"},
    {"name": "Machakos", "code": "016"},
    {"name": "Makueni", "code": "017"},
    {"name": "Nyandarua", "code": "018"},
    {"name": "Nyeri", "code": "019"},
    {"name": "Kirinyaga", "code": "020"},
    {"name": "Murang'a", "code": "021"},
    {"name": "Kiambu", "code": "022"},
    {"name": "Turkana", "code": "023"},
    {"name": "West Pokot", "code": "024"},
    {"name": "Samburu", "code": "025"},
    {"name": "Trans Nzoia", "code": "026"},
    {"name": "Uasin Gishu", "code": "027"},
    {"name": "Elgeyo-Marakwet", "code": "028"},
    {"name": "Nandi", "code": "029"},
    {"name": "Baringo", "code": "030"},
    {"name": "Laikipia", "code": "031"},
    {"name": "Nakuru", "code": "032"},
    {"name": "Narok", "code": "033"},
    {"name": "Kajiado", "code": "034"},
    {"name": "Kericho", "code": "035"},
    {"name": "Bomet", "code": "036"},
    {"name": "Kakamega", "code": "037"},
    {"name": "Vihiga", "code": "038"},
    {"name": "Bungoma", "code": "039"},
    {"name": "Busia", "code": "040"},
    {"name": "Siaya", "code": "041"},
    {"name": "Kisumu", "code": "042"},
    {"name": "Homa Bay", "code": "043"},
    {"name": "Migori", "code": "044"},
    {"name": "Kisii", "code": "045"},
    {"name": "Nyamira", "code": "046"},
    {"name": "Nairobi", "code": "047"}
]

counties_no_code_data = [
    {"name": "Mombasa", "code": "001"},
    {"name": "Kwale", "code": "002"},
    {"name": "Kilifi", "code": "003"},
    {"name": "Tana River", "code": "004"},
    {"name": "Lamu", "code": "005"},
    {"name": "Taita-Taveta", "code": "006"},
    {"name": "Garissa", "code": "007"},
    {"name": "Wajir", "code": "008"},
    {"name": "Mandera", "code": "009"},
    {"name": "Marsabit", "code": "010"},
    {"name": "Isiolo", "code": "011"},
    {"name": "Meru", "code": "012"},
    {"name": "Tharaka-Nithi", "code": "013"},
    {"name": "Embu", "code": "014"},
    {"name": "Kitui", "code": "015"},
    {"name": "Machakos", "code": "016"},
    {"name": "Makueni", "code": "017"},
    {"name": "Nyandarua", "code": "018"},
    {"name": "Nyeri", "code": "019"},
    {"name": "Kirinyaga", "code": "020"},
    {"name": "Murang'a", "code": "021"},
    {"name": "Kiambu", "code": "022"},
    {"name": "Turkana", "code": "023"},
    {"name": "West Pokot", "code": "024"},
    {"name": "Samburu", "code": "025"},
    {"name": "Trans Nzoia", "code": "026"},
    {"name": "Uasin Gishu", "code": "027"},
    {"name": "Elgeyo-Marakwet", "code": "028"},
    {"name": "Nandi", "code": "029"},
    {"name": "Baringo", "code": "030"},
    {"name": "Laikipia", "code": "031"},
    {"name": "Nakuru", "code": "032"},
    {"name": "Narok", "code": "033"},
    {"name": "Kajiado", "code": "034"},
    {"name": "Kericho", "code": "035"},
    {"name": "Bomet", "code": "036"},
    {"name": "Kakamega", "code": "037"},
    {"name": "Vihiga", "code": "038"},
    {"name": "Bungoma", "code": "039"},
    {"name": "Busia", "code": "040"},
    {"name": "Siaya", "code": "041"},
    {"name": "Kisumu", "code": "042"},
    {"name": "Homa Bay", "code": "043"},
    {"name": "Migori", "code": "044"},
    {"name": "Kisii", "code": "045"},
    {"name": "Nyamira", "code": "046"},
    {"name": "Nairobi", "code": "047"}
]

# county_objs = [County(name=c['name'], code=c['code']) for c in counties_data]
# County.objects.bulk_create(county_objs, ignore_conflicts=True)

# print(f"Successfully populated {len(counties_data)} counties.")


####################
### RUN IN SHELL ###
####################

# -----------------------------
# Runner
# -----------------------------
from apps.core.models import County

def run():
    county_cache = {}
    created = 0

    for item in counties_no_code_data:
        # --------------------
        # County
        # --------------------
        county_name = item["name"]

        county = county_cache.get(county_name)
        print(county)
        if not county:
            county, _ = County.objects.update_or_create(
                name=county_name.capitalize(),
                defaults={
                    "code": item["code"]
                }
            )
            county_cache[county_name] = county

            if _:
                created += 1
                print(f"Created county: {county_name}")

    print(f"Location seeding complete. New counties created: {len(county_cache.keys())}")


    #################
    # TO RUN
    #################
    # exec(open("apps/utils/location_county_only.py").read())
    # run()
    # ##############