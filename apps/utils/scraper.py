
from your_app.models import County

# The raw data string
data = """47  West-Pokot
46  Vihiga
45  Siaya
44  Nyamira
43  Kisii
42  Migori
41  Kisumu
40  Kericho
39  Kajiado
38  Narok
37  Nakuru
36  Laikipia
35  Baringo
34  Nandi
33  Uasin-Gishu
32  Trans-Nzoia
31  Samburu
30  Kakamega
29  Turkana
28  Kiambu
27  Muranga
26  Kirinyaga
25  Nyeri
24  Nyandarua
23  Makueni
22  Kitui
21  Tharaka-Nithi
20  Meru
19  Isiolo
18  Marsabit
17  Mandera
16  Wajir
15  Taita-Taveta
14  Lamu
13  Tana-River
12  Kilifi
11  Kwale
10  Mombasa
9 Nairobi
8 Homa-Bay
7 Garissa
6 Embu
5 Elgeyo-Marakwet
4 Busia
3 Bungoma
2 Bomet
1 Machakos"""

#################################################################################################

def populate_counties():
    lines = data.strip().split('\n')
    counties_to_create = []

    for line in lines:
        # Split by tab
        parts = line.split('\t')
        if len(parts) == 2:
            c_id, c_name = parts
            counties_to_create.append(
                County(id=int(c_id), name=c_name)
            )

    # Use bulk_create for better performance
    County.objects.bulk_create(counties_to_create)
    print(f"Successfully added {len(counties_to_create)} counties.")

populate_counties()

#################################################################################################

counties_data=[
  {
    "name": "Subukia Ward",
    "subCounty": "Subukia",
    "county": "Nakuru",
    "latitude": "-0.0076",
    "longitude": "36.2031"
  },
  {
    "name": "Mauche Ward",
    "subCounty": "Njoro",
    "county": "Nakuru",
    "latitude": "-0.3422",
    "longitude": "35.9486"
  },
  {
    "name": "Njoro Ward",
    "subCounty": "Njoro",
    "county": "Nakuru",
    "latitude": "-0.3333",
    "longitude": "35.9500"
  },
  {
    "name": "Molo Ward",
    "subCounty": "Molo",
    "county": "Nakuru",
    "latitude": "-0.2500",
    "longitude": "35.7333"
  },
  {
    "name": "Elburgon Ward",
    "subCounty": "Molo",
    "county": "Nakuru",
    "latitude": "-0.2667",
    "longitude": "35.7167"
  },
  {
    "name": "Naivasha East Ward",
    "subCounty": "Naivasha",
    "county": "Nakuru",
    "latitude": "-0.7167",
    "longitude": "36.4333"
  },
  {
    "name": "Naivasha Central Ward",
    "subCounty": "Naivasha",
    "county": "Nakuru",
    "latitude": "-0.7180",
    "longitude": "36.4310"
  },
  {
    "name": "Gilgil Ward",
    "subCounty": "Gilgil",
    "county": "Nakuru",
    "latitude": "-0.4953",
    "longitude": "36.3189"
  },
  {
    "name": "Nakuru Town East Ward",
    "subCounty": "Nakuru Town East",
    "county": "Nakuru",
    "latitude": "-0.2833",
    "longitude": " 36.0667"
  },
  {
    "name": "Nakuru Town West Ward",
    "subCounty": "Nakuru Town West",
    "county": "Nakuru",
    "latitude": "-0.2900",
    "longitude": " 36.0600"
  },
  {
    "name": "Bahati Ward",
    "subCounty": "Bahati",
    "county": "Nakuru",
    "latitude": "-0.1333",
    "longitude": " 36.1167"
  },
  {
    "name": "Kuresoi South Ward",
    "subCounty": "Kuresoi South",
    "county": "Nakuru",
    "latitude": "-0.3500",
    "longitude": "35.6500"
  },
  {
    "name": "Luanda South Ward",
    "subCounty": "Luanda",
    "county": "Vihiga",
    "latitude": "-0.0122",
    "longitude": "34.5631"
  },
  {
    "name": "Luanda East Ward",
    "subCounty": "Luanda",
    "county": "Vihiga",
    "latitude": "-0.0100",
    "longitude": "34.5700"
  },
  {
    "name": "Emuhaya Ward",
    "subCounty": "Emuhaya",
    "county": "Vihiga",
    "latitude": "0.0167",
    "longitude": "34.6000"
  },
  {
    "name": "Hamisi Ward",
    "subCounty": "Hamisi",
    "county": "Vihiga",
    "latitude": "0.0500",
    "longitude": "34.7833"
  },
  {
    "name": "Sabatia Ward",
    "subCounty": "Sabatia",
    "county": "Vihiga",
    "latitude": "0.1000",
    "longitude": "34.7500"
  },
  {
    "name": "Chemelil/Chemase Ward",
    "subCounty": "Tinderet",
    "county": "Nandi",
    "latitude": "-0.0156",
    "longitude": "35.0394"
  },
  {
    "name": "Kapsabet Ward",
    "subCounty": "Kapsabet",
    "county": "Nandi",
    "latitude": "0.2006",
    "longitude": "35.1003"
  },
  {
    "name": "Nandi Hills Ward",
    "subCounty": "Nandi Hills",
    "county": "Nandi",
    "latitude": "0.0500",
    "longitude": "35.1833"
  },
  {
    "name": "Aldai Ward",
    "subCounty": "Aldai",
    "county": "Nandi",
    "latitude": "0.1167",
    "longitude": "35.0167"
  },
  {
    "name": "Chesumei Ward",
    "subCounty": "Chesumei",
    "county": "Nandi",
    "latitude": "0.3000",
    "longitude": "35.1167"
  },
  {
    "name": "Mosop Ward",
    "subCounty": "Mosop",
    "county": "Nandi",
    "latitude": "0.4500",
    "longitude": "35.0500"
  },
  {
    "name": "Eldoret East Ward",
    "subCounty": "Moiben",
    "county": "Uasin Gishu",
    "latitude": "0.5143",
    "longitude": "35.2698"
  },
  {
    "name": "Chepkoilel Ward",
    "subCounty": "Moiben",
    "county": "Uasin Gishu",
    "latitude": "0.5617",
    "longitude": "35.3246"
  },
  {
    "name": "Kapsoya Ward",
    "subCounty": "Kapsaret",
    "county": "Uasin Gishu",
    "latitude": "0.5000",
    "longitude": "35.2500"
  },
  {
    "name": "Langas Ward",
    "subCounty": "Kapsaret",
    "county": "Uasin Gishu",
    "latitude": "0.4833",
    "longitude": "35.2667"
  },
  {
    "name": "Turbo Ward",
    "subCounty": "Turbo",
    "county": "Uasin Gishu",
    "latitude": "0.6333",
    "longitude": "35.0667"
  },
  {
    "name": "Ainabkoi Ward",
    "subCounty": "Ainabkoi",
    "county": "Uasin Gishu",
    "latitude": "0.3833",
    "longitude": "35.4333"
  },
  {
    "name": "Soy Ward",
    "subCounty": "Soy",
    "county": "Uasin Gishu",
    "latitude": "0.7000",
    "longitude": " 35.1167"
  },
  {
    "name": "Sotik Ward",
    "subCounty": "Sotik",
    "county": "Bomet",
    "latitude": "-0.6818",
    "longitude": "35.1141"
  },
  {
    "name": "Bomet Central Ward",
    "subCounty": "Bomet Central",
    "county": "Bomet",
    "latitude": "-0.7833",
    "longitude": "35.3333"
  },
  {
    "name": "Bomet East Ward",
    "subCounty": "Bomet East",
    "county": "Bomet",
    "latitude": "-0.7500",
    "longitude": "35.4000"
  },
  {
    "name": "Chepalungu Ward",
    "subCounty": "Chepalungu",
    "county": "Bomet",
    "latitude": "-0.9000",
    "longitude": "35.2000"
  },
  {
    "name": "Konoin Ward",
    "subCounty": "Konoin",
    "county": "Bomet",
    "latitude": "-0.6000",
    "longitude": "35.3500"
  },
  {
    "name": "Kabazi Ward",
    "subCounty": "Laikipia East",
    "county": "Laikipia",
    "latitude": "0.0156",
    "longitude": "36.8761"
  },
  {
    "name": "Nanyuki Ward",
    "subCounty": "Laikipia East",
    "county": "Laikipia",
    "latitude": "0.0167",
    "longitude": "37.0667"
  },
  {
    "name": "Rumuruti Ward",
    "subCounty": "Laikipia North",
    "county": "Laikipia",
    "latitude": "0.2667",
    "longitude": "36.5333"
  },
  {
    "name": "Nyahururu Ward",
    "subCounty": "Laikipia West",
    "county": "Laikipia",
    "latitude": "0.0333",
    "longitude": "36.3667"
  },
  {
    "name": "Mwea Ward",
    "subCounty": "Mwea",
    "county": "Kirinyaga",
    "latitude": "-0.6590",
    "longitude": "37.3537"
  },
  {
    "name": "Kerugoya Ward",
    "subCounty": "Kirinyaga Central",
    "county": "Kirinyaga",
    "latitude": "-0.4989",
    "longitude": "37.2833"
  },
  {
    "name": "Gichugu Ward",
    "subCounty": "Gichugu",
    "county": "Kirinyaga",
    "latitude": "-0.4500",
    "longitude": "37.3333"
  },
  {
    "name": "Ndia Ward",
    "subCounty": "Ndia",
    "county": "Kirinyaga",
    "latitude": "-0.5000",
    "longitude": "37.2500"
  },
  {
    "name": "Githunguri Ward",
    "subCounty": "Githunguri",
    "county": "Kiambu",
    "latitude": "-1.0456",
    "longitude": "36.7891"
  },
  {
    "name": "Ruiru Ward",
    "subCounty": "Ruiru",
    "county": "Kiambu",
    "latitude": "-1.1489",
    "longitude": "36.9604"
  },
  {
    "name": "Thika Ward",
    "subCounty": "Thika Town",
    "county": "Kiambu",
    "latitude": "-1.0334",
    "longitude": "37.0693"
  },
  {
    "name": "Limuru Ward",
    "subCounty": "Limuru",
    "county": "Kiambu",
    "latitude": "-1.1061",
    "longitude": "36.6453"
  },
  {
    "name": "Kikuyu Ward",
    "subCounty": "Kikuyu",
    "county": "Kiambu",
    "latitude": "-1.2500",
    "longitude": "36.6833"
  },
  {
    "name": "Kabete Ward",
    "subCounty": "Kabete",
    "county": "Kiambu",
    "latitude": "-1.2500",
    "longitude": "36.7333"
  },
  {
    "name": "Gatundu South Ward",
    "subCounty": "Gatundu South",
    "county": "Kiambu",
    "latitude": "-1.0000",
    "longitude": "36.9333"
  },
  {
    "name": "Gatundu North Ward",
    "subCounty": "Gatundu North",
    "county": "Kiambu",
    "latitude": "-0.9500",
    "longitude": "36.9500"
  },
  {
    "name": "Juja Ward",
    "subCounty": "Juja",
    "county": "Kiambu",
    "latitude": "-1.1000",
    "longitude": "37.0167"
  },
  {
    "name": "Kiambaa Ward",
    "subCounty": "Kiambaa",
    "county": "Kiambu",
    "latitude": "-1.1833",
    "longitude": "36.8167"
  },
  {
    "name": "Lari Ward",
    "subCounty": "Lari",
    "county": "Kiambu",
    "latitude": "-1.1000",
    "longitude": "36.5833"
  },
  {
    "name": "Kitale Ward",
    "subCounty": "Kitale",
    "county": "Trans-Nzoia",
    "latitude": "1.0167",
    "longitude": "35.0000"
  },
  {
    "name": "Endebess Ward",
    "subCounty": "Endebess",
    "county": "Trans-Nzoia",
    "latitude": "1.0833",
    "longitude": "34.7833"
  },
  {
    "name": "Kwanza Ward",
    "subCounty": "Kwanza",
    "county": "Trans-Nzoia",
    "latitude": "0.8833",
    "longitude": "34.9500"
  },
  {
    "name": "Saboti Ward",
    "subCounty": "Saboti",
    "county": "Trans-Nzoia",
    "latitude": "1.0500",
    "longitude": "34.8500"
  },
  {
    "name": "Cherangany Ward",
    "subCounty": "Cherangany",
    "county": "Trans-Nzoia",
    "latitude": "1.0333",
    "longitude": "35.1333"
  },
  {
    "name": "Bungoma Central Ward",
    "subCounty": "Bungoma Central",
    "county": "Bungoma",
    "latitude": "0.5635",
    "longitude": "34.5606"
  },
  {
    "name": "Webuye East Ward",
    "subCounty": "Webuye East",
    "county": "Bungoma",
    "latitude": "0.5833",
    "longitude": "34.7667"
  },
  {
    "name": "Webuye West Ward",
    "subCounty": "Webuye West",
    "county": "Bungoma",
    "latitude": "0.6000",
    "longitude": "34.7333"
  },
  {
    "name": "Kimilili Ward",
    "subCounty": "Kimilili",
    "county": "Bungoma",
    "latitude": "0.7833",
    "longitude": "34.7167"
  },
  {
    "name": "Kanduyi Ward",
    "subCounty": "Kanduyi",
    "county": "Bungoma",
    "latitude": "0.5500",
    "longitude": "34.5833"
  },
  {
    "name": "Mt Elgon Ward",
    "subCounty": "Mt Elgon",
    "county": "Bungoma",
    "latitude": "0.9333",
    "longitude": "34.5333"
  },
  {
    "name": "Tongaren Ward",
    "subCounty": "Tongaren",
    "county": "Bungoma",
    "latitude": "0.7167",
    "longitude": "34.9000"
  },
  {
    "name": "Kakamega Central Ward",
    "subCounty": "Kakamega Central",
    "county": "Kakamega",
    "latitude": "0.2827",
    "longitude": "34.7519"
  },
  {
    "name": "Lurambi Ward",
    "subCounty": "Lurambi",
    "county": "Kakamega",
    "latitude": "0.2833",
    "longitude": "34.7500"
  },
  {
    "name": "Navakholo Ward",
    "subCounty": "Navakholo",
    "county": "Kakamega",
    "latitude": "0.3167",
    "longitude": "34.6000"
  },
  {
    "name": "Likuyani Ward",
    "subCounty": "Likuyani",
    "county": "Kakamega",
    "latitude": "0.4333",
    "longitude": "34.8500"
  },
  {
    "name": "Malava Ward",
    "subCounty": "Malava",
    "county": "Kakamega",
    "latitude": "0.4333",
    "longitude": "34.8167"
  },
  {
    "name": "Butere Ward",
    "subCounty": "Butere",
    "county": "Kakamega",
    "latitude": "0.2000",
    "longitude": "34.5000"
  },
  {
    "name": "Mumias East Ward",
    "subCounty": "Mumias East",
    "county": "Kakamega",
    "latitude": "0.3500",
    "longitude": "34.4833"
  },
  {
    "name": "Mumias West Ward",
    "subCounty": "Mumias West",
    "county": "Kakamega",
    "latitude": "-0.2892",
    "longitude": "-121.2999"
  },
  {
    "name": "Kisumu Central Ward",
    "subCounty": "Kisumu Central",
    "county": "Kisumu",
    "latitude": "-0.0917",
    "longitude": "34.7680"
  },
  {
    "name": "Kisumu East Ward",
    "subCounty": "Kisumu East",
    "county": "Kisumu",
    "latitude": "-0.0833",
    "longitude": "34.8000"
  },
  {
    "name": "Kisumu West Ward",
    "subCounty": "Kisumu West",
    "county": "Kisumu",
    "latitude": "-0.1000",
    "longitude": "34.7333"
  },
  {
    "name": "Nyakach Ward",
    "subCounty": "Nyakach",
    "county": "Kisumu",
    "latitude": "-0.2500",
    "longitude": "34.9167"
  },
  {
    "name": "Muhoroni Ward",
    "subCounty": "Muhoroni",
    "county": "Kisumu",
    "latitude": "-0.1500",
    "longitude": "35.2000"
  },
  {
    "name": "Nyando Ward",
    "subCounty": "Nyando",
    "county": "Kisumu",
    "latitude": "-0.1667",
    "longitude": "-121.2999"
  },
  {
    "name": "Kericho Ward",
    "subCounty": "Kericho",
    "county": "Kericho",
    "latitude": "-0.3689",
    "longitude": "35.2863"
  },
  {
    "name": "Ainamoi Ward",
    "subCounty": "Ainamoi",
    "county": "Kericho",
    "latitude": "-0.3500",
    "longitude": "35.3000"
  },
  {
    "name": "Bureti Ward",
    "subCounty": "Bureti",
    "county": "Kericho",
    "latitude": "-0.4500",
    "longitude": "35.2000"
  },
  {
    "name": "Belgut Ward",
    "subCounty": "Belgut",
    "county": "Kericho",
    "latitude": "-0.3000",
    "longitude": "35.3333"
  },
  {
    "name": "Sigowet/Soin Ward",
    "subCounty": "Sigowet/Soin",
    "county": "Kericho",
    "latitude": "-0.2167",
    "longitude": "-121.2999"
  },
  {
    "name": "Kipkelion East Ward",
    "subCounty": "Kipkelion East",
    "county": "Kericho",
    "latitude": "-0.2000",
    "longitude": "-121.2999"
  },
  {
    "name": "Kipkelion West Ward",
    "subCounty": "Kipkelion West",
    "county": "Kericho",
    "latitude": "-0.1833",
    "longitude": "-121.2999"
  },
  {
    "name": "Nyeri Town Ward",
    "subCounty": "Nyeri Central",
    "county": "Nyeri",
    "latitude": "-0.4197",
    "longitude": "36.9553"
  },
  {
    "name": "Mathira East Ward",
    "subCounty": "Mathira East",
    "county": "Nyeri",
    "latitude": "-0.4333",
    "longitude": "37.0500"
  },
  {
    "name": "Mathira West Ward",
    "subCounty": "Mathira West",
    "county": "Nyeri",
    "latitude": "-0.4500",
    "longitude": "37.0000"
  },
  {
    "name": "Othaya Ward",
    "subCounty": "Othaya",
    "county": "Nyeri",
    "latitude": "-0.5500",
    "longitude": "36.9333"
  },
  {
    "name": "Tetu Ward",
    "subCounty": "Tetu",
    "county": "Nyeri",
    "latitude": "-0.4667",
    "longitude": "36.9833"
  },
  {
    "name": "Kieni East Ward",
    "subCounty": "Kieni East",
    "county": "Nyeri",
    "latitude": "-0.3167",
    "longitude": "37.0500"
  },
  {
    "name": "Kieni West Ward",
    "subCounty": "Kieni West",
    "county": "Nyeri",
    "latitude": "-0.2833",
    "longitude": "36.9500"
  },
  {
    "name": "Mukurweini Ward",
    "subCounty": "Mukurweini",
    "county": "Nyeri",
    "latitude": "-0.5333",
    "longitude": "37.0167"
  },
  {
    "name": "Westlands Ward",
    "subCounty": "Westlands",
    "county": "Nairobi",
    "latitude": "-1.2500",
    "longitude": "36.8000"
  },
  {
    "name": "Dagoretti North Ward",
    "subCounty": "Dagoretti North",
    "county": "Nairobi",
    "latitude": "-1.2833",
    "longitude": "36.7333"
  },
  {
    "name": "Dagoretti South Ward",
    "subCounty": "Dagoretti South",
    "county": "Nairobi",
    "latitude": "-1.3000",
    "longitude": "36.7500"
  },
  {
    "name": "Langata Ward",
    "subCounty": "Langata",
    "county": "Nairobi",
    "latitude": "-1.3333",
    "longitude": "36.7500"
  },
  {
    "name": "Kibra Ward",
    "subCounty": "Kibra",
    "county": "Nairobi",
    "latitude": "-1.3167",
    "longitude": "36.7833"
  },
  {
    "name": "Roysambu Ward",
    "subCounty": "Roysambu",
    "county": "Nairobi",
    "latitude": "-1.2167",
    "longitude": "36.8833"
  },
  {
    "name": "Kasarani Ward",
    "subCounty": "Kasarani",
    "county": "Nairobi",
    "latitude": "-1.2167",
    "longitude": "36.9000"
  },
  {
    "name": "Ruaraka Ward",
    "subCounty": "Ruaraka",
    "county": "Nairobi",
    "latitude": "-1.2333",
    "longitude": "36.8667"
  },
  {
    "name": "Embakasi South Ward",
    "subCounty": "Embakasi South",
    "county": "Nairobi",
    "latitude": "-1.3333",
    "longitude": "36.9167"
  },
  {
    "name": "Embakasi North Ward",
    "subCounty": "Embakasi North",
    "county": "Nairobi",
    "latitude": "-1.2833",
    "longitude": "36.9333"
  },
  {
    "name": "Embakasi Central Ward",
    "subCounty": "Embakasi Central",
    "county": "Nairobi",
    "latitude": "-1.3000",
    "longitude": "36.9000"
  },
  {
    "name": "Embakasi East Ward",
    "subCounty": "Embakasi East",
    "county": "Nairobi",
    "latitude": "-1.2833",
    "longitude": "36.9500"
  },
  {
    "name": "Embakasi West Ward",
    "subCounty": "Embakasi West",
    "county": "Nairobi",
    "latitude": "-1.3000",
    "longitude": "36.8833"
  },
  {
    "name": "Makadara Ward",
    "subCounty": "Makadara",
    "county": "Nairobi",
    "latitude": "-1.3000",
    "longitude": "36.8500"
  },
  {
    "name": "Kamukunji Ward",
    "subCounty": "Kamukunji",
    "county": "Nairobi",
    "latitude": "-1.2833",
    "longitude": "36.8500"
  },
  {
    "name": "Starehe Ward",
    "subCounty": "Starehe",
    "county": "Nairobi",
    "latitude": "-1.2667",
    "longitude": "36.8333"
  },
  {
    "name": "Mathare Ward",
    "subCounty": "Mathare",
    "county": "Nairobi",
    "latitude": "-1.2667",
    "longitude": "36.8667"
  },
  {
    "name": "Meru Town Ward",
    "subCounty": "Imenti North",
    "county": "Meru",
    "latitude": "0.0500",
    "longitude": "37.6500"
  },
  {
    "name": "Imenti Central Ward",
    "subCounty": "Imenti Central",
    "county": "Meru",
    "latitude": "0.0167",
    "longitude": "37.6333"
  },
  {
    "name": "Imenti South Ward",
    "subCounty": "Imenti South",
    "county": "Meru",
    "latitude": "-0.0333",
    "longitude": "37.6000"
  },
  {
    "name": "Buuri Ward",
    "subCounty": "Buuri",
    "county": "Meru",
    "latitude": "0.1333",
    "longitude": "37.6500"
  },
  {
    "name": "Igembe South Ward",
    "subCounty": "Igembe South",
    "county": "Meru",
    "latitude": "0.0833",
    "longitude": "37.8333"
  },
  {
    "name": "Igembe Central Ward",
    "subCounty": "Igembe Central",
    "county": "Meru",
    "latitude": "0.1333",
    "longitude": "37.8500"
  },
  {
    "name": "Igembe North Ward",
    "subCounty": "Igembe North",
    "county": "Meru",
    "latitude": "0.2000",
    "longitude": "37.8833"
  },
  {
    "name": "Tigania West Ward",
    "subCounty": "Tigania West",
    "county": "Meru",
    "latitude": "0.1167",
    "longitude": "37.7667"
  },
  {
    "name": "Tigania East Ward",
    "subCounty": "Tigania East",
    "county": "Meru",
    "latitude": "0.1500",
    "longitude": "37.8167"
  },
  {
    "name": "Embu Town Ward",
    "subCounty": "Manyatta",
    "county": "Embu",
    "latitude": "-0.5333",
    "longitude": "37.4500"
  },
  {
    "name": "Runyenjes Ward",
    "subCounty": "Runyenjes",
    "county": "Embu",
    "latitude": "-0.4333",
    "longitude": "37.4333"
  },
  {
    "name": "Mbeere South Ward",
    "subCounty": "Mbeere South",
    "county": "Embu",
    "latitude": "-0.7000",
    "longitude": "37.6333"
  },
  {
    "name": "Mbeere North Ward",
    "subCounty": "Mbeere North",
    "county": "Embu",
    "latitude": "-0.5833",
    "longitude": "37.6000"
  },
  {
    "name": "Machakos Town Ward",
    "subCounty": "Machakos Town",
    "county": "Machakos",
    "latitude": "-1.5167",
    "longitude": "37.2667"
  },
  {
    "name": "Mavoko Ward",
    "subCounty": "Mavoko",
    "county": "Machakos",
    "latitude": "-1.4333",
    "longitude": "37.0167"
  },
  {
    "name": "Kangundo Ward",
    "subCounty": "Kangundo",
    "county": "Machakos",
    "latitude": "-1.2833",
    "longitude": "37.3833"
  },
  {
    "name": "Matungulu Ward",
    "subCounty": "Matungulu",
    "county": "Machakos",
    "latitude": "-1.2500",
    "longitude": "37.5000"
  },
  {
    "name": "Kathiani Ward",
    "subCounty": "Kathiani",
    "county": "Machakos",
    "latitude": "-1.4167",
    "longitude": "37.3500"
  },
  {
    "name": "Yatta Ward",
    "subCounty": "Yatta",
    "county": "Machakos",
    "latitude": "-1.2333",
    "longitude": "37.5667"
  },
  {
    "name": "Masinga Ward",
    "subCounty": "Masinga",
    "county": "Machakos",
    "latitude": "-1.0167",
    "longitude": "37.6333"
  },
  {
    "name": "Mwala Ward",
    "subCounty": "Mwala",
    "county": "Machakos",
    "latitude": "-1.3167",
    "longitude": "37.5333"
  },
  {
    "name": "Wote Ward",
    "subCounty": "Makueni",
    "county": "Makueni",
    "latitude": "-1.7833",
    "longitude": "37.6333"
  },
  {
    "name": "Mbooni Ward",
    "subCounty": "Mbooni",
    "county": "Makueni",
    "latitude": "-1.6500",
    "longitude": "37.5167"
  },
  {
    "name": "Kilome Ward",
    "subCounty": "Kilome",
    "county": "Makueni",
    "latitude": "-1.8167",
    "longitude": "37.6667"
  },
  {
    "name": "Kaiti Ward",
    "subCounty": "Kaiti",
    "county": "Makueni",
    "latitude": "-1.8500",
    "longitude": "37.5500"
  },
  {
    "name": "Kibwezi West Ward",
    "subCounty": "Kibwezi West",
    "county": "Makueni",
    "latitude": "-2.4000",
    "longitude": "37.9667"
  },
  {
    "name": "Kibwezi East Ward",
    "subCounty": "Kibwezi East",
    "county": "Makueni",
    "latitude": "-2.3500",
    "longitude": "38.0833"
  },
  {
    "name": "Kitui Central Ward",
    "subCounty": "Kitui Central",
    "county": "Kitui",
    "latitude": "-1.3667",
    "longitude": "38.0167"
  },
  {
    "name": "Kitui South Ward",
    "subCounty": "Kitui South",
    "county": "Kitui",
    "latitude": "-1.6000",
    "longitude": "38.0333"
  },
  {
    "name": "Kitui East Ward",
    "subCounty": "Kitui East",
    "county": "Kitui",
    "latitude": "-1.4500",
    "longitude": "38.2333"
  },
  {
    "name": "Kitui West Ward",
    "subCounty": "Kitui West",
    "county": "Kitui",
    "latitude": "-1.2500",
    "longitude": "37.9167"
  },
  {
    "name": "Mwingi North Ward",
    "subCounty": "Mwingi North",
    "county": "Kitui",
    "latitude": "-0.9167",
    "longitude": "38.1333"
  },
  {
    "name": "Mwingi Central Ward",
    "subCounty": "Mwingi Central",
    "county": "Kitui",
    "latitude": "-1.0667",
    "longitude": "38.0500"
  },
  {
    "name": "Mwingi West Ward",
    "subCounty": "Mwingi West",
    "county": "Kitui",
    "latitude": "-1.0167",
    "longitude": "37.8500"
  },
  {
    "name": "Murang'a Town Ward",
    "subCounty": "Murang'a",
    "county": "Murang'a",
    "latitude": "-0.7167",
    "longitude": "37.1500"
  },
  {
    "name": "Kangema Ward",
    "subCounty": "Kangema",
    "county": "Murang'a",
    "latitude": "-0.7000",
    "longitude": "37.0000"
  },
  {
    "name": "Mathioya Ward",
    "subCounty": "Mathioya",
    "county": "Murang'a",
    "latitude": "-0.6667",
    "longitude": "37.0333"
  },
  {
    "name": "Kahuro Ward",
    "subCounty": "Kahuro",
    "county": "Murang'a",
    "latitude": "-0.7333",
    "longitude": "37.1167"
  },
  {
    "name": "Maragua Ward",
    "subCounty": "Maragua",
    "county": "Murang'a",
    "latitude": "-0.8167",
    "longitude": "37.0500"
  },
  {
    "name": "Kandara Ward",
    "subCounty": "Kandara",
    "county": "Murang'a",
    "latitude": "-0.9167",
    "longitude": "37.0000"
  },
  {
    "name": "Gatanga Ward",
    "subCounty": "Gatanga",
    "county": "Murang'a",
    "latitude": "-0.9333",
    "longitude": "37.1167"
  },
  {
    "name": "Kigumo Ward",
    "subCounty": "Kigumo",
    "county": "Murang'a",
    "latitude": "-0.8000",
    "longitude": "36.9667"
  },
  {
    "name": "Ol Kalou Ward",
    "subCounty": "Ol Kalou",
    "county": "Nyandarua",
    "latitude": "-0.2667",
    "longitude": "36.3667"
  },
  {
    "name": "Ol Joro Orok Ward",
    "subCounty": "Ol Joro Orok",
    "county": "Nyandarua",
    "latitude": "-0.2000",
    "longitude": "36.3333"
  },
  {
    "name": "Ndaragwa Ward",
    "subCounty": "Ndaragwa",
    "county": "Nyandarua",
    "latitude": "0.0167",
    "longitude": "36.4333"
  },
  {
    "name": "Kipipiri Ward",
    "subCounty": "Kipipiri",
    "county": "Nyandarua",
    "latitude": "-0.4167",
    "longitude": "36.4333"
  },
  {
    "name": "Kinangop Ward",
    "subCounty": "Kinangop",
    "county": "Nyandarua",
    "latitude": "-0.6000",
    "longitude": "36.5000"
  },
  {
    "name": "Kajiado Central Ward",
    "subCounty": "Kajiado Central",
    "county": "Kajiado",
    "latitude": "-1.8500",
    "longitude": "36.7833"
  },
  {
    "name": "Kajiado North Ward",
    "subCounty": "Kajiado North",
    "county": "Kajiado",
    "latitude": "-1.5500",
    "longitude": "36.8833"
  },
  {
    "name": "Kajiado East Ward",
    "subCounty": "Kajiado East",
    "county": "Kajiado",
    "latitude": "-1.8000",
    "longitude": "37.1167"
  },
  {
    "name": "Kajiado West Ward",
    "subCounty": "Kajiado West",
    "county": "Kajiado",
    "latitude": "-1.9833",
    "longitude": "36.5000"
  },
  {
    "name": "Loitokitok Ward",
    "subCounty": "Loitokitok",
    "county": "Kajiado",
    "latitude": "-2.8833",
    "longitude": "37.5000"
  },
  {
    "name": "Isinya Ward",
    "subCounty": "Kajiado East",
    "county": "Kajiado",
    "latitude": "-1.6833",
    "longitude": "36.8500"
  },
  {
    "name": "Narok Town Ward",
    "subCounty": "Narok Town",
    "county": "Narok",
    "latitude": "-1.0833",
    "longitude": "35.8667"
  },
  {
    "name": "Narok North Ward",
    "subCounty": "Narok North",
    "county": "Narok",
    "latitude": "-0.9500",
    "longitude": "35.8500"
  },
  {
    "name": "Narok East Ward",
    "subCounty": "Narok East",
    "county": "Narok",
    "latitude": "-1.0000",
    "longitude": "36.0833"
  },
  {
    "name": "Narok South Ward",
    "subCounty": "Narok South",
    "county": "Narok",
    "latitude": "-1.3500",
    "longitude": "35.7833"
  },
  {
    "name": "Narok West Ward",
    "subCounty": "Narok West",
    "county": "Narok",
    "latitude": "-1.1000",
    "longitude": "35.3500"
  },
  {
    "name": "Trans Mara East Ward",
    "subCounty": "Trans Mara East",
    "county": "Narok",
    "latitude": "-1.1333",
    "longitude": "34.9000"
  },
  {
    "name": "Trans Mara West Ward",
    "subCounty": "Trans Mara West",
    "county": "Narok",
    "latitude": "-1.1000",
    "longitude": "34.7000"
  },
  {
    "name": "Kisii Central Ward",
    "subCounty": "Kisii Central",
    "county": "Kisii",
    "latitude": "-0.6815",
    "longitude": "34.7660"
  },
  {
    "name": "Kitutu Chache South Ward",
    "subCounty": "Kitutu Chache South",
    "county": "Kisii",
    "latitude": "-0.6500",
    "longitude": "34.7500"
  },
  {
    "name": "Kitutu Chache North Ward",
    "subCounty": "Kitutu Chache North",
    "county": "Kisii",
    "latitude": "-0.6000",
    "longitude": "34.8000"
  },
  {
    "name": "Nyaribari Masaba Ward",
    "subCounty": "Nyaribari Masaba",
    "county": "Kisii",
    "latitude": "-0.6833",
    "longitude": "34.8500"
  },
  {
    "name": "Nyaribari Chache Ward",
    "subCounty": "Nyaribari Chache",
    "county": "Kisii",
    "latitude": "-0.7167",
    "longitude": "34.8167"
  },
  {
    "name": "Bomachoge Borabu Ward",
    "subCounty": "Bomachoge Borabu",
    "county": "Kisii",
    "latitude": "-0.8000",
    "longitude": "34.8333"
  },
  {
    "name": "Bomachoge Chache Ward",
    "subCounty": "Bomachoge Chache",
    "county": "Kisii",
    "latitude": "-0.7333",
    "longitude": "34.7667"
  },
  {
    "name": "South Mugirango Ward",
    "subCounty": "South Mugirango",
    "county": "Kisii",
    "latitude": "-0.8500",
    "longitude": "34.9333"
  },
  {
    "name": "Bonchari Ward",
    "subCounty": "Bonchari",
    "county": "Kisii",
    "latitude": "-0.7500",
    "longitude": "34.7000"
  },
  {
    "name": "Nyamira Town Ward",
    "subCounty": "Nyamira North",
    "county": "Nyamira",
    "latitude": "-0.5667",
    "longitude": "34.9333"
  },
  {
    "name": "Manga Ward",
    "subCounty": "Manga",
    "county": "Nyamira",
    "latitude": "-0.6000",
    "longitude": "35.0000"
  },
  {
    "name": "Masaba North Ward",
    "subCounty": "Masaba North",
    "county": "Nyamira",
    "latitude": "-0.5000",
    "longitude": "34.9667"
  },
  {
    "name": "Borabu Ward",
    "subCounty": "Borabu",
    "county": "Nyamira",
    "latitude": "-0.6833",
    "longitude": "35.0167"
  },
  {
    "name": "Siaya Town Ward",
    "subCounty": "Alego Usonga",
    "county": "Siaya",
    "latitude": "0.0608",
    "longitude": "34.2875"
  },
  {
    "name": "Gem Ward",
    "subCounty": "Gem",
    "county": "Siaya",
    "latitude": "0.0833",
    "longitude": "34.3500"
  },
  {
    "name": "Ugenya Ward",
    "subCounty": "Ugenya",
    "county": "Siaya",
    "latitude": "0.1500",
    "longitude": "34.2833"
  },
  {
    "name": "Ugunja Ward",
    "subCounty": "Ugunja",
    "county": "Siaya",
    "latitude": "0.1667",
    "longitude": "34.3000"
  },
  {
    "name": "Bondo Ward",
    "subCounty": "Bondo",
    "county": "Siaya",
    "latitude": "-0.0833",
    "longitude": "34.2667"
  },
  {
    "name": "Rarieda Ward",
    "subCounty": "Rarieda",
    "county": "Siaya",
    "latitude": "-0.0500",
    "longitude": "34.3167"
  },
  {
    "name": "Homa Bay Town Ward",
    "subCounty": "Homa Bay Town",
    "county": "Homa Bay",
    "latitude": "-0.5167",
    "longitude": "34.4500"
  },
  {
    "name": "Rachuonyo North Ward",
    "subCounty": "Rachuonyo North",
    "county": "Homa Bay",
    "latitude": "-0.4500",
    "longitude": "34.5667"
  },
  {
    "name": "Rachuonyo East Ward",
    "subCounty": "Rachuonyo East",
    "county": "Homa Bay",
    "latitude": "-0.4167",
    "longitude": "34.6833"
  },
  {
    "name": "Rachuonyo South Ward",
    "subCounty": "Rachuonyo South",
    "county": "Homa Bay",
    "latitude": "-0.5500",
    "longitude": "34.6333"
  },
  {
    "name": "Rangwe Ward",
    "subCounty": "Rangwe",
    "county": "Homa Bay",
    "latitude": "-0.5833",
    "longitude": "34.5500"
  },
  {
    "name": "Suba North Ward",
    "subCounty": "Suba North",
    "county": "Homa Bay",
    "latitude": "-0.4500",
    "longitude": "34.1167"
  },
  {
    "name": "Suba South Ward",
    "subCounty": "Suba South",
    "county": "Homa Bay",
    "latitude": "-0.5333",
    "longitude": "34.2000"
  },
  {
    "name": "Ndhiwa Ward",
    "subCounty": "Ndhiwa",
    "county": "Homa Bay",
    "latitude": "-0.7167",
    "longitude": "34.4500"
  },
  {
    "name": "Mbita Ward",
    "subCounty": "Mbita",
    "county": "Homa Bay",
    "latitude": "-0.4333",
    "longitude": "34.2000"
  },
  {
    "name": "Migori Town Ward",
    "subCounty": "Suna East",
    "county": "Migori",
    "latitude": "-1.0633",
    "longitude": "34.4731"
  },
  {
    "name": "Suna West Ward",
    "subCounty": "Suna West",
    "county": "Migori",
    "latitude": "-1.0167",
    "longitude": "34.4000"
  },
  {
    "name": "Awendo Ward",
    "subCounty": "Awendo",
    "county": "Migori",
    "latitude": "-0.9000",
    "longitude": "34.6000"
  },
  {
    "name": "Rongo Ward",
    "subCounty": "Rongo",
    "county": "Migori",
    "latitude": "-0.8000",
    "longitude": "34.6167"
  },
  {
    "name": "Uriri Ward",
    "subCounty": "Uriri",
    "county": "Migori",
    "latitude": "-0.9500",
    "longitude": "34.5500"
  },
  {
    "name": "Nyatike Ward",
    "subCounty": "Nyatike",
    "county": "Migori",
    "latitude": "-0.8833",
    "longitude": "34.3167"
  },
  {
    "name": "Kuria West Ward",
    "subCounty": "Kuria West",
    "county": "Migori",
    "latitude": "-1.1000",
    "longitude": "34.6500"
  },
  {
    "name": "Kuria East Ward",
    "subCounty": "Kuria East",
    "county": "Migori",
    "latitude": "-1.1333",
    "longitude": "34.7500"
  },
  {
    "name": "Mvita Ward",
    "subCounty": "Mvita",
    "county": "Mombasa",
    "latitude": "-4.0435",
    "longitude": "39.6682"
  },
  {
    "name": "Changamwe Ward",
    "subCounty": "Changamwe",
    "county": "Mombasa",
    "latitude": "-4.0333",
    "longitude": "39.6167"
  },
  {
    "name": "Jomvu Ward",
    "subCounty": "Jomvu",
    "county": "Mombasa",
    "latitude": "-4.0167",
    "longitude": "39.6000"
  },
  {
    "name": "Kisauni Ward",
    "subCounty": "Kisauni",
    "county": "Mombasa",
    "latitude": "-3.9833",
    "longitude": "39.6833"
  },
  {
    "name": "Likoni Ward",
    "subCounty": "Likoni",
    "county": "Mombasa",
    "latitude": "-4.1000",
    "longitude": "39.6500"
  },
  {
    "name": "Nyali Ward",
    "subCounty": "Nyali",
    "county": "Mombasa",
    "latitude": "-4.0167",
    "longitude": "39.7167"
  },
  {
    "name": "Kilifi Town Ward",
    "subCounty": "Kilifi North",
    "county": "Kilifi",
    "latitude": "-3.6333",
    "longitude": "39.8500"
  },
  {
    "name": "Kilifi South Ward",
    "subCounty": "Kilifi South",
    "county": "Kilifi",
    "latitude": "-3.8000",
    "longitude": "39.8833"
  },
  {
    "name": "Malindi Ward",
    "subCounty": "Malindi",
    "county": "Kilifi",
    "latitude": "-3.2167",
    "longitude": "40.1167"
  },
  {
    "name": "Magarini Ward",
    "subCounty": "Magarini",
    "county": "Kilifi",
    "latitude": "-2.9667",
    "longitude": "40.0500"
  },
  {
    "name": "Ganze Ward",
    "subCounty": "Ganze",
    "county": "Kilifi",
    "latitude": "-3.5000",
    "longitude": "39.5833"
  },
  {
    "name": "Rabai Ward",
    "subCounty": "Rabai",
    "county": "Kilifi",
    "latitude": "-3.9500",
    "longitude": "39.5500"
  },
  {
    "name": "Kaloleni Ward",
    "subCounty": "Kaloleni",
    "county": "Kilifi",
    "latitude": "-3.7500",
    "longitude": "39.5833"
  },
  {
    "name": "Kwale Town Ward",
    "subCounty": "Matuga",
    "county": "Kwale",
    "latitude": "-4.1833",
    "longitude": "39.4500"
  },
  {
    "name": "Msambweni Ward",
    "subCounty": "Msambweni",
    "county": "Kwale",
    "latitude": "-4.4667",
    "longitude": "39.4833"
  },
  {
    "name": "Lunga Lunga Ward",
    "subCounty": "Lunga Lunga",
    "county": "Kwale",
    "latitude": "-4.5500",
    "longitude": "39.1333"
  },
  {
    "name": "Kinango Ward",
    "subCounty": "Kinango",
    "county": "Kwale",
    "latitude": "-4.1167",
    "longitude": "39.3167"
  },
  {
    "name": "Wundanyi Ward",
    "subCounty": "Wundanyi",
    "county": "Taita-Taveta",
    "latitude": "-3.4000",
    "longitude": "38.3667"
  },
  {
    "name": "Voi Ward",
    "subCounty": "Voi",
    "county": "Taita-Taveta",
    "latitude": "-3.3833",
    "longitude": "38.5667"
  },
  {
    "name": "Taveta Ward",
    "subCounty": "Taveta",
    "county": "Taita-Taveta",
    "latitude": "-3.4000",
    "longitude": "37.6833"
  },
  {
    "name": "Mwatate Ward",
    "subCounty": "Mwatate",
    "county": "Taita-Taveta",
    "latitude": "-3.5167",
    "longitude": "38.3833"
  },
  {
    "name": "Lamu Town Ward",
    "subCounty": "Lamu East",
    "county": "Lamu",
    "latitude": "-2.2686",
    "longitude": "40.9020"
  },
  {
    "name": "Mpeketoni Ward",
    "subCounty": "Lamu West",
    "county": "Lamu",
    "latitude": "-2.0833",
    "longitude": "40.1167"
  },
  {
    "name": "Hola Ward",
    "subCounty": "Galole",
    "county": "Tana River",
    "latitude": "-1.5000",
    "longitude": "40.0333"
  },
  {
    "name": "Garsen Ward",
    "subCounty": "Garsen",
    "county": "Tana River",
    "latitude": "-2.2667",
    "longitude": "40.1000"
  },
  {
    "name": "Bura Ward",
    "subCounty": "Bura",
    "county": "Tana River",
    "latitude": "-1.1000",
    "longitude": "39.9500"
  },
  {
    "name": "Garissa Town Ward",
    "subCounty": "Garissa Township",
    "county": "Garissa",
    "latitude": "-0.4569",
    "longitude": "39.6583"
  },
  {
    "name": "Balambala Ward",
    "subCounty": "Balambala",
    "county": "Garissa",
    "latitude": "-0.7167",
    "longitude": "39.4667"
  },
  {
    "name": "Dadaab Ward",
    "subCounty": "Dadaab",
    "county": "Garissa",
    "latitude": "0.0500",
    "longitude": "40.3167"
  },
  {
    "name": "Lagdera Ward",
    "subCounty": "Lagdera",
    "county": "Garissa",
    "latitude": "-0.2833",
    "longitude": "39.5167"
  },
  {
    "name": "Fafi Ward",
    "subCounty": "Fafi",
    "county": "Garissa",
    "latitude": "-0.4000",
    "longitude": "40.1500"
  },
  {
    "name": "Ijara Ward",
    "subCounty": "Ijara",
    "county": "Garissa",
    "latitude": "-1.5833",
    "longitude": "40.5333"
  },
  {
    "name": "Wajir Town Ward",
    "subCounty": "Wajir East",
    "county": "Wajir",
    "latitude": "1.7471",
    "longitude": "40.0573"
  },
  {
    "name": "Wajir North Ward",
    "subCounty": "Wajir North",
    "county": "Wajir",
    "latitude": "2.7500",
    "longitude": "40.1833"
  },
  {
    "name": "Wajir South Ward",
    "subCounty": "Wajir South",
    "county": "Wajir",
    "latitude": "1.0667",
    "longitude": "40.0667"
  },
  {
    "name": "Wajir West Ward",
    "subCounty": "Wajir West",
    "county": "Wajir",
    "latitude": "1.7000",
    "longitude": "39.4833"
  },
  {
    "name": "Eldas Ward",
    "subCounty": "Eldas",
    "county": "Wajir",
    "latitude": "2.2167",
    "longitude": "39.6167"
  },
  {
    "name": "Tarbaj Ward",
    "subCounty": "Tarbaj",
    "county": "Wajir",
    "latitude": "2.2833",
    "longitude": "40.5000"
  },
  {
    "name": "Mandera Town Ward",
    "subCounty": "Mandera East",
    "county": "Mandera",
    "latitude": "3.9370",
    "longitude": "41.8670"
  },
  {
    "name": "Mandera North Ward",
    "subCounty": "Mandera North",
    "county": "Mandera",
    "latitude": "3.8167",
    "longitude": "41.3000"
  },
  {
    "name": "Mandera South Ward",
    "subCounty": "Mandera South",
    "county": "Mandera",
    "latitude": "3.3500",
    "longitude": "40.5333"
  },
  {
    "name": "Mandera West Ward",
    "subCounty": "Mandera West",
    "county": "Mandera",
    "latitude": "3.6167",
    "longitude": "40.4167"
  },
  {
    "name": "Banissa Ward",
    "subCounty": "Banissa",
    "county": "Mandera",
    "latitude": "3.5833",
    "longitude": "40.5167"
  },
  {
    "name": "Lafey Ward",
    "subCounty": "Lafey",
    "county": "Mandera",
    "latitude": "3.5667",
    "longitude": "41.1833"
  },
  {
    "name": "Marsabit Town Ward",
    "subCounty": "Saku",
    "county": "Marsabit",
    "latitude": "2.3333",
    "longitude": "37.9833"
  },
  {
    "name": "North Horr Ward",
    "subCounty": "North Horr",
    "county": "Marsabit",
    "latitude": "3.3167",
    "longitude": "36.9333"
  },
  {
    "name": "Laisamis Ward",
    "subCounty": "Laisamis",
    "county": "Marsabit",
    "latitude": "1.5833",
    "longitude": "37.8000"
  },
  {
    "name": "Moyale Ward",
    "subCounty": "Moyale",
    "county": "Marsabit",
    "latitude": "3.5167",
    "longitude": "39.0500"
  },
  {
    "name": "Isiolo Town Ward",
    "subCounty": "Isiolo",
    "county": "Isiolo",
    "latitude": "0.3500",
    "longitude": "37.5833"
  },
  {
    "name": "Garbatulla Ward",
    "subCounty": "Garbatulla",
    "county": "Isiolo",
    "latitude": "0.5333",
    "longitude": "38.5167"
  },
  {
    "name": "Merti Ward",
    "subCounty": "Merti",
    "county": "Isiolo",
    "latitude": "1.0667",
    "longitude": "38.6833"
  },
  {
    "name": "Maralal Ward",
    "subCounty": "Samburu Central",
    "county": "Samburu",
    "latitude": "1.1000",
    "longitude": "36.7000"
  },
  {
    "name": "Samburu North Ward",
    "subCounty": "Samburu North",
    "county": "Samburu",
    "latitude": "1.8500",
    "longitude": "36.6167"
  },
  {
    "name": "Samburu East Ward",
    "subCounty": "Samburu East",
    "county": "Samburu",
    "latitude": "1.1333",
    "longitude": "37.5333"
  },
  {
    "name": "Lodwar Ward",
    "subCounty": "Turkana Central",
    "county": "Turkana",
    "latitude": "3.1167",
    "longitude": "35.6000"
  },
  {
    "name": "Turkana North Ward",
    "subCounty": "Turkana North",
    "county": "Turkana",
    "latitude": "4.3333",
    "longitude": "35.8333"
  },
  {
    "name": "Turkana South Ward",
    "subCounty": "Turkana South",
    "county": "Turkana",
    "latitude": "2.5000",
    "longitude": "35.5833"
  },
  {
    "name": "Turkana East Ward",
    "subCounty": "Turkana East",
    "county": "Turkana",
    "latitude": "3.3333",
    "longitude": "36.6500"
  },
  {
    "name": "Turkana West Ward",
    "subCounty": "Turkana West",
    "county": "Turkana",
    "latitude": "3.5000",
    "longitude": "34.8500"
  },
  {
    "name": "Loima Ward",
    "subCounty": "Loima",
    "county": "Turkana",
    "latitude": "3.0167",
    "longitude": "35.0667"
  },
  {
    "name": "Kapenguria Ward",
    "subCounty": "West Pokot",
    "county": "West Pokot",
    "latitude": "1.2333",
    "longitude": "35.1167"
  },
  {
    "name": "Pokot South Ward",
    "subCounty": "Pokot South",
    "county": "West Pokot",
    "latitude": "1.0500",
    "longitude": "35.4500"
  },
  {
    "name": "Pokot North Ward",
    "subCounty": "Pokot North",
    "county": "West Pokot",
    "latitude": "1.7000",
    "longitude": "35.1333"
  },
  {
    "name": "Pokot Central Ward",
    "subCounty": "Pokot Central",
    "county": "West Pokot",
    "latitude": "1.5833",
    "longitude": "35.1833"
  },
  {
    "name": "Iten Ward",
    "subCounty": "Keiyo North",
    "county": "Elgeyo-Marakwet",
    "latitude": "0.6667",
    "longitude": "35.5000"
  },
  {
    "name": "Keiyo South Ward",
    "subCounty": "Keiyo South",
    "county": "Elgeyo-Marakwet",
    "latitude": "0.4833",
    "longitude": "35.5333"
  },
  {
    "name": "Marakwet East Ward",
    "subCounty": "Marakwet East",
    "county": "Elgeyo-Marakwet",
    "latitude": "1.0833",
    "longitude": "35.5333"
  },
  {
    "name": "Marakwet West Ward",
    "subCounty": "Marakwet West",
    "county": "Elgeyo-Marakwet",
    "latitude": "1.0500",
    "longitude": "35.4333"
  },
  {
    "name": "Kabarnet Ward",
    "subCounty": "Baringo Central",
    "county": "Baringo",
    "latitude": "0.4833",
    "longitude": "35.7500"
  },
  {
    "name": "Baringo North Ward",
    "subCounty": "Baringo North",
    "county": "Baringo",
    "latitude": "0.7833",
    "longitude": "35.8833"
  },
  {
    "name": "Baringo South Ward",
    "subCounty": "Baringo South",
    "county": "Baringo",
    "latitude": "0.3667",
    "longitude": "35.9000"
  },
  {
    "name": "Eldama Ravine Ward",
    "subCounty": "Koibatek",
    "county": "Baringo",
    "latitude": "0.0500",
    "longitude": "35.7167"
  },
  {
    "name": "Mogotio Ward",
    "subCounty": "Mogotio",
    "county": "Baringo",
    "latitude": "-0.0167",
    "longitude": "35.9333"
  },
  {
    "name": "Tiaty Ward",
    "subCounty": "Tiaty",
    "county": "Baringo",
    "latitude": "0.9500",
    "longitude": "35.9500"
  },
  {
    "name": "Busia Town Ward",
    "subCounty": "Busia",
    "county": "Busia",
    "latitude": "0.4608",
    "longitude": "34.1108"
  },
  {
    "name": "Teso North Ward",
    "subCounty": "Teso North",
    "county": "Busia",
    "latitude": "0.5833",
    "longitude": "34.2667"
  },
  {
    "name": "Teso South Ward",
    "subCounty": "Teso South",
    "county": "Busia",
    "latitude": "0.5000",
    "longitude": "34.2833"
  },
  {
    "name": "Nambale Ward",
    "subCounty": "Nambale",
    "county": "Busia",
    "latitude": "0.4667",
    "longitude": "34.2500"
  },
  {
    "name": "Butula Ward",
    "subCounty": "Butula",
    "county": "Busia",
    "latitude": "0.3667",
    "longitude": "34.3167"
  },
  {
    "name": "Samia Ward",
    "subCounty": "Samia",
    "county": "Busia",
    "latitude": "0.3833",
    "longitude": "34.0500"
  },
  {
    "name": "Budalangi Ward",
    "subCounty": "Budalangi",
    "county": "Busia",
    "latitude": "0.1333",
    "longitude": "34.0333"
  },
  {
    "name": "Chuka Town Ward",
    "subCounty": "Chuka/Igambangombe",
    "county": "Tharaka-Nithi",
    "latitude": "-0.3333",
    "longitude": "37.6500"
  },
  {
    "name": "Tharaka North Ward",
    "subCounty": "Tharaka North",
    "county": "Tharaka-Nithi",
    "latitude": "-0.1833",
    "longitude": "37.8500"
  },
  {
    "name": "Tharaka South Ward",
    "subCounty": "Tharaka South",
    "county": "Tharaka-Nithi",
    "latitude": "-0.2500",
    "longitude": "37.9333"
  },
  {
    "name": "Maara Ward",
    "subCounty": "Maara",
    "county": "Tharaka-Nithi",
    "latitude": "-0.4000",
    "longitude": "37.6167"
  }
]

from locations.models import County, SubCounty, Ward

for row in ward_data:
    # 1. County
    county = County.objects.filter(name=row["county"]).first()
    if not county:
        county = County.objects.create(
            name=row["county"],
            code=row["county"][:3].upper()  # temporary dummy
    )

    # 2. SubCounty
    if not subcounty:
        subcounty = SubCounty.objects.create(
            name=row["subcounty"],
            county=county
    )

    # 3. Ward
    ward = Ward.objects.filter(
        name=row["name"],
        subcounty=subcounty
    ).first()

    if not ward:
        Ward.objects.create(
            name=row["name"],
            subcounty=subcounty,
            latitude=row["latitude"],
            longitude=row["longitude"]
    )
    print(f"Created ward: {row['name']}")

    if created:
        print(f"Created ward: {ward.name}")

#################################################################################################
ORIGINAL VERSION BELOW
#################################################################################################

[
  { "name": "Subukia Ward", "subCounty": "Subukia", "county": "Nakuru", "latitude": "-0.0076", "longitude": "36.2031" },
  { "name": "Mauche Ward", "subCounty": "Njoro", "county": "Nakuru", "latitude": "-0.3422", "longitude": "35.9486" },
  { "name": "Njoro Ward", "subCounty": "Njoro", "county": "Nakuru", "latitude": "-0.3333", "longitude": "35.9500" },
  { "name": "Molo Ward", "subCounty": "Molo", "county": "Nakuru", "latitude": "-0.2500", "longitude": "35.7333" },
  { "name": "Elburgon Ward", "subCounty": "Molo", "county": "Nakuru", "latitude": "-0.2667", "longitude": "35.7167" },
  { "name": "Naivasha East Ward", "subCounty": "Naivasha", "county": "Nakuru", "latitude": "-0.7167", "longitude": "36.4333" },
  { "name": "Naivasha Central Ward", "subCounty": "Naivasha", "county": "Nakuru", "latitude": "-0.7180", "longitude": "36.4310" },
  { "name": "Gilgil Ward", "subCounty": "Gilgil", "county": "Nakuru", "latitude": "-0.4953", "longitude": "36.3189" },
  { "name": "Nakuru Town East Ward", "subCounty": "Nakuru Town East", "county": "Nakuru", "latitude": "-0.2833", "longitude":" 36.0667" },
  { "name": "Nakuru Town West Ward", "subCounty": "Nakuru Town West", "county": "Nakuru", "latitude": "-0.2900", "longitude":" 36.0600" },
  { "name": "Bahati Ward", "subCounty": "Bahati", "county": "Nakuru", "latitude": "-0.1333", "longitude":" 36.1167" },
  { "name": "Kuresoi South Ward", "subCounty": "Kuresoi South", "county": "Nakuru", "latitude": "-0.3500", "longitude": "35.6500" },

  { "name": "Luanda South Ward", "subCounty": "Luanda", "county": "Vihiga", "latitude": "-0.0122", "longitude": "34.5631" },
  { "name": "Luanda East Ward", "subCounty": "Luanda", "county": "Vihiga", "latitude": "-0.0100", "longitude": "34.5700" },
  { "name": "Emuhaya Ward", "subCounty": "Emuhaya", "county": "Vihiga", "latitude": "0.0167", "longitude": "34.6000" },
  { "name": "Hamisi Ward", "subCounty": "Hamisi", "county": "Vihiga", "latitude": "0.0500", "longitude": "34.7833" },
  { "name": "Sabatia Ward", "subCounty": "Sabatia", "county": "Vihiga", "latitude": "0.1000", "longitude": "34.7500" },

  { "name": "Chemelil/Chemase Ward", "subCounty": "Tinderet", "county": "Nandi", "latitude": "-0.0156", "longitude": "35.0394" },
  { "name": "Kapsabet Ward", "subCounty": "Kapsabet", "county": "Nandi", "latitude": "0.2006", "longitude": "35.1003" },
  { "name": "Nandi Hills Ward", "subCounty": "Nandi Hills", "county": "Nandi", "latitude": "0.0500", "longitude": "35.1833" },
  { "name": "Aldai Ward", "subCounty": "Aldai", "county": "Nandi", "latitude": "0.1167", "longitude": "35.0167" },
  { "name": "Chesumei Ward", "subCounty": "Chesumei", "county": "Nandi", "latitude": "0.3000", "longitude": "35.1167" },
  { "name": "Mosop Ward", "subCounty": "Mosop", "county": "Nandi", "latitude": "0.4500", "longitude": "35.0500" },

  { "name": "Eldoret East Ward", "subCounty": "Moiben", "county": "Uasin Gishu", "latitude": "0.5143", "longitude": "35.2698" },
  { "name": "Chepkoilel Ward", "subCounty": "Moiben", "county": "Uasin Gishu", "latitude": "0.5617", "longitude": "35.3246" },
  { "name": "Kapsoya Ward", "subCounty": "Kapsaret", "county": "Uasin Gishu", "latitude": "0.5000", "longitude": "35.2500" },
  { "name": "Langas Ward", "subCounty": "Kapsaret", "county": "Uasin Gishu", "latitude": "0.4833", "longitude": "35.2667" },
  { "name": "Turbo Ward", "subCounty": "Turbo", "county": "Uasin Gishu", "latitude": "0.6333", "longitude": "35.0667" },
  { "name": "Ainabkoi Ward", "subCounty": "Ainabkoi", "county": "Uasin Gishu", "latitude": "0.3833", "longitude": "35.4333" },
  { "name": "Soy Ward", "subCounty": "Soy", "county": "Uasin Gishu", "latitude": "0.7000", "longitude":" 35.1167" },
  { "name": "Sotik Ward", "subCounty": "Sotik", "county": "Bomet", "latitude": "-0.6818", "longitude": "35.1141" },
  { "name": "Bomet Central Ward", "subCounty": "Bomet Central", "county": "Bomet", "latitude": "-0.7833", "longitude": "35.3333" },
  { "name": "Bomet East Ward", "subCounty": "Bomet East", "county": "Bomet", "latitude": "-0.7500", "longitude": "35.4000" },
  { "name": "Chepalungu Ward", "subCounty": "Chepalungu", "county": "Bomet", "latitude": "-0.9000", "longitude": "35.2000" },
  { "name": "Konoin Ward", "subCounty": "Konoin", "county": "Bomet", "latitude": "-0.6000", "longitude": "35.3500" },

  { "name": "Kabazi Ward", "subCounty": "Laikipia East", "county": "Laikipia", "latitude": "0.0156", "longitude": "36.8761" },
  { "name": "Nanyuki Ward", "subCounty": "Laikipia East", "county": "Laikipia", "latitude": "0.0167", "longitude": "37.0667" },
  { "name": "Rumuruti Ward", "subCounty": "Laikipia North", "county": "Laikipia", "latitude": "0.2667", "longitude": "36.5333" },
  { "name": "Nyahururu Ward", "subCounty": "Laikipia West", "county": "Laikipia", "latitude": "0.0333", "longitude": "36.3667" },

  { "name": "Mwea Ward", "subCounty": "Mwea", "county": "Kirinyaga", "latitude": "-0.6590", "longitude": "37.3537" },
  { "name": "Kerugoya Ward", "subCounty": "Kirinyaga Central", "county": "Kirinyaga", "latitude": "-0.4989", "longitude": "37.2833" },
  { "name": "Gichugu Ward", "subCounty": "Gichugu", "county": "Kirinyaga", "latitude": "-0.4500", "longitude": "37.3333" },
  { "name": "Ndia Ward", "subCounty": "Ndia", "county": "Kirinyaga", "latitude": "-0.5000", "longitude": "37.2500" },

  { "name": "Githunguri Ward", "subCounty": "Githunguri", "county": "Kiambu", "latitude": "-1.0456", "longitude": "36.7891" },
  { "name": "Ruiru Ward", "subCounty": "Ruiru", "county": "Kiambu", "latitude": "-1.1489", "longitude": "36.9604" },
  { "name": "Thika Ward", "subCounty": "Thika Town", "county": "Kiambu", "latitude": "-1.0334", "longitude": "37.0693" },
  { "name": "Limuru Ward", "subCounty": "Limuru", "county": "Kiambu", "latitude": "-1.1061", "longitude": "36.6453" },
  { "name": "Kikuyu Ward", "subCounty": "Kikuyu", "county": "Kiambu", "latitude": "-1.2500", "longitude": "36.6833" },
  { "name": "Kabete Ward", "subCounty": "Kabete", "county": "Kiambu", "latitude": "-1.2500", "longitude": "36.7333" },
  { "name": "Gatundu South Ward", "subCounty": "Gatundu South", "county": "Kiambu", "latitude": "-1.0000", "longitude": "36.9333" },
  { "name": "Gatundu North Ward", "subCounty": "Gatundu North", "county": "Kiambu", "latitude": "-0.9500", "longitude": "36.9500" },
  { "name": "Juja Ward", "subCounty": "Juja", "county": "Kiambu", "latitude": "-1.1000", "longitude": "37.0167" },
  { "name": "Kiambaa Ward", "subCounty": "Kiambaa", "county": "Kiambu", "latitude": "-1.1833", "longitude": "36.8167" },
  { "name": "Lari Ward", "subCounty": "Lari", "county": "Kiambu", "latitude": "-1.1000", "longitude": "36.5833" },

  { "name": "Kitale Ward", "subCounty": "Kitale", "county": "Trans-Nzoia", "latitude": "1.0167", "longitude": "35.0000" },
  { "name": "Endebess Ward", "subCounty": "Endebess", "county": "Trans-Nzoia", "latitude": "1.0833", "longitude": "34.7833" },
  { "name": "Kwanza Ward", "subCounty": "Kwanza", "county": "Trans-Nzoia", "latitude": "0.8833", "longitude": "34.9500" },
  { "name": "Saboti Ward", "subCounty": "Saboti", "county": "Trans-Nzoia", "latitude": "1.0500", "longitude": "34.8500" },
  { "name": "Cherangany Ward", "subCounty": "Cherangany", "county": "Trans-Nzoia", "latitude": "1.0333", "longitude": "35.1333" },

  { "name": "Bungoma Central Ward", "subCounty": "Bungoma Central", "county": "Bungoma", "latitude": "0.5635", "longitude": "34.5606" },
  { "name": "Webuye East Ward", "subCounty": "Webuye East", "county": "Bungoma", "latitude": "0.5833", "longitude": "34.7667" },
  { "name": "Webuye West Ward", "subCounty": "Webuye West", "county": "Bungoma", "latitude": "0.6000", "longitude": "34.7333" },
  { "name": "Kimilili Ward", "subCounty": "Kimilili", "county": "Bungoma", "latitude": "0.7833", "longitude": "34.7167" },
  { "name": "Kanduyi Ward", "subCounty": "Kanduyi", "county": "Bungoma", "latitude": "0.5500", "longitude": "34.5833" },
  { "name": "Mt Elgon Ward", "subCounty": "Mt Elgon", "county": "Bungoma", "latitude": "0.9333", "longitude": "34.5333" },
  { "name": "Tongaren Ward", "subCounty": "Tongaren", "county": "Bungoma", "latitude": "0.7167", "longitude": "34.9000" },
  { "name": "Kakamega Central Ward", "subCounty": "Kakamega Central", "county": "Kakamega", "latitude": "0.2827", "longitude": "34.7519" },
  { "name": "Lurambi Ward", "subCounty": "Lurambi", "county": "Kakamega", "latitude": "0.2833", "longitude": "34.7500" },
  { "name": "Navakholo Ward", "subCounty": "Navakholo", "county": "Kakamega", "latitude": "0.3167", "longitude": "34.6000" },
  { "name": "Likuyani Ward", "subCounty": "Likuyani", "county": "Kakamega", "latitude": "0.4333", "longitude": "34.8500" },
  { "name": "Malava Ward", "subCounty": "Malava", "county": "Kakamega", "latitude": "0.4333", "longitude": "34.8167" },
  { "name": "Butere Ward", "subCounty": "Butere", "county": "Kakamega", "latitude": "0.2000", "longitude": "34.5000" },
  { "name": "Mumias East Ward", "subCounty": "Mumias East", "county": "Kakamega", "latitude": "0.3500", "longitude": "34.4833" },
  { "name": "Mumias West Ward", "subCounty": "Mumias West", "county": "Kakamega", "latitude": "-0.2892", "longitude": "-121.2999" },
  { "name": "Kisumu Central Ward", "subCounty": "Kisumu Central", "county": "Kisumu", "latitude": "-0.0917", "longitude": "34.7680" },
  { "name": "Kisumu East Ward", "subCounty": "Kisumu East", "county": "Kisumu", "latitude": "-0.0833", "longitude": "34.8000" },
  { "name": "Kisumu West Ward", "subCounty": "Kisumu West", "county": "Kisumu", "latitude": "-0.1000", "longitude": "34.7333" },
  { "name": "Nyakach Ward", "subCounty": "Nyakach", "county": "Kisumu", "latitude": "-0.2500", "longitude": "34.9167" },
  { "name": "Muhoroni Ward", "subCounty": "Muhoroni", "county": "Kisumu", "latitude": "-0.1500", "longitude": "35.2000" },
  { "name": "Nyando Ward", "subCounty": "Nyando", "county": "Kisumu", "latitude": "-0.1667", "longitude": "-121.2999" },

  { "name": "Kericho Ward", "subCounty": "Kericho", "county": "Kericho", "latitude": "-0.3689", "longitude": "35.2863" },
  { "name": "Ainamoi Ward", "subCounty": "Ainamoi", "county": "Kericho", "latitude": "-0.3500", "longitude": "35.3000" },
  { "name": "Bureti Ward", "subCounty": "Bureti", "county": "Kericho", "latitude": "-0.4500", "longitude": "35.2000" },
  { "name": "Belgut Ward", "subCounty": "Belgut", "county": "Kericho", "latitude": "-0.3000", "longitude": "35.3333" },
  { "name": "Sigowet/Soin Ward", "subCounty": "Sigowet/Soin", "county": "Kericho", "latitude": "-0.2167", "longitude": "-121.2999" },
  { "name": "Kipkelion East Ward", "subCounty": "Kipkelion East", "county": "Kericho", "latitude": "-0.2000", "longitude": "-121.2999" },
  { "name": "Kipkelion West Ward", "subCounty": "Kipkelion West", "county": "Kericho", "latitude": "-0.1833", "longitude": "-121.2999" },
  { "name": "Nyeri Town Ward", "subCounty": "Nyeri Central", "county": "Nyeri", "latitude": "-0.4197", "longitude": "36.9553" },
  { "name": "Mathira East Ward", "subCounty": "Mathira East", "county": "Nyeri", "latitude": "-0.4333", "longitude": "37.0500" },
  { "name": "Mathira West Ward", "subCounty": "Mathira West", "county": "Nyeri", "latitude": "-0.4500", "longitude": "37.0000" },
  { "name": "Othaya Ward", "subCounty": "Othaya", "county": "Nyeri", "latitude": "-0.5500", "longitude": "36.9333" },
  { "name": "Tetu Ward", "subCounty": "Tetu", "county": "Nyeri", "latitude": "-0.4667", "longitude": "36.9833" },
  { "name": "Kieni East Ward", "subCounty": "Kieni East", "county": "Nyeri", "latitude": "-0.3167", "longitude": "37.0500" },
  { "name": "Kieni West Ward", "subCounty": "Kieni West", "county": "Nyeri", "latitude": "-0.2833", "longitude": "36.9500" },
  { "name": "Mukurweini Ward", "subCounty": "Mukurweini", "county": "Nyeri", "latitude": "-0.5333", "longitude": "37.0167" },

  { "name": "Westlands Ward", "subCounty": "Westlands", "county": "Nairobi", "latitude": "-1.2500", "longitude": "36.8000" },
  { "name": "Dagoretti North Ward", "subCounty": "Dagoretti North", "county": "Nairobi", "latitude": "-1.2833", "longitude": "36.7333" },
  { "name": "Dagoretti South Ward", "subCounty": "Dagoretti South", "county": "Nairobi", "latitude": "-1.3000", "longitude": "36.7500" },
  { "name": "Langata Ward", "subCounty": "Langata", "county": "Nairobi", "latitude": "-1.3333", "longitude": "36.7500" },
  { "name": "Kibra Ward", "subCounty": "Kibra", "county": "Nairobi", "latitude": "-1.3167", "longitude": "36.7833" },
  { "name": "Roysambu Ward", "subCounty": "Roysambu", "county": "Nairobi", "latitude": "-1.2167", "longitude": "36.8833" },
  { "name": "Kasarani Ward", "subCounty": "Kasarani", "county": "Nairobi", "latitude": "-1.2167", "longitude": "36.9000" },
  { "name": "Ruaraka Ward", "subCounty": "Ruaraka", "county": "Nairobi", "latitude": "-1.2333", "longitude": "36.8667" },
  { "name": "Embakasi South Ward", "subCounty": "Embakasi South", "county": "Nairobi", "latitude": "-1.3333", "longitude": "36.9167" },
  { "name": "Embakasi North Ward", "subCounty": "Embakasi North", "county": "Nairobi", "latitude": "-1.2833", "longitude": "36.9333" },
  { "name": "Embakasi Central Ward", "subCounty": "Embakasi Central", "county": "Nairobi", "latitude": "-1.3000", "longitude": "36.9000" },
  { "name": "Embakasi East Ward", "subCounty": "Embakasi East", "county": "Nairobi", "latitude": "-1.2833", "longitude": "36.9500" },
  { "name": "Embakasi West Ward", "subCounty": "Embakasi West", "county": "Nairobi", "latitude": "-1.3000", "longitude": "36.8833" },
  { "name": "Makadara Ward", "subCounty": "Makadara", "county": "Nairobi", "latitude": "-1.3000", "longitude": "36.8500" },
  { "name": "Kamukunji Ward", "subCounty": "Kamukunji", "county": "Nairobi", "latitude": "-1.2833", "longitude": "36.8500" },
  { "name": "Starehe Ward", "subCounty": "Starehe", "county": "Nairobi", "latitude": "-1.2667", "longitude": "36.8333" },
  { "name": "Mathare Ward", "subCounty": "Mathare", "county": "Nairobi", "latitude": "-1.2667", "longitude": "36.8667" },

  { "name": "Meru Town Ward", "subCounty": "Imenti North", "county": "Meru", "latitude": "0.0500", "longitude": "37.6500" },
  { "name": "Imenti Central Ward", "subCounty": "Imenti Central", "county": "Meru", "latitude": "0.0167", "longitude": "37.6333" },
  { "name": "Imenti South Ward", "subCounty": "Imenti South", "county": "Meru", "latitude": "-0.0333", "longitude": "37.6000" },
  { "name": "Buuri Ward", "subCounty": "Buuri", "county": "Meru", "latitude": "0.1333", "longitude": "37.6500" },
  { "name": "Igembe South Ward", "subCounty": "Igembe South", "county": "Meru", "latitude": "0.0833", "longitude": "37.8333" },
  { "name": "Igembe Central Ward", "subCounty": "Igembe Central", "county": "Meru", "latitude": "0.1333", "longitude": "37.8500" },
  { "name": "Igembe North Ward", "subCounty": "Igembe North", "county": "Meru", "latitude": "0.2000", "longitude": "37.8833" },
  { "name": "Tigania West Ward", "subCounty": "Tigania West", "county": "Meru", "latitude": "0.1167", "longitude": "37.7667" },
  { "name": "Tigania East Ward", "subCounty": "Tigania East", "county": "Meru", "latitude": "0.1500", "longitude": "37.8167" },

  { "name": "Embu Town Ward", "subCounty": "Manyatta", "county": "Embu", "latitude": "-0.5333", "longitude": "37.4500" },
  { "name": "Runyenjes Ward", "subCounty": "Runyenjes", "county": "Embu", "latitude": "-0.4333", "longitude": "37.4333" },
  { "name": "Mbeere South Ward", "subCounty": "Mbeere South", "county": "Embu", "latitude": "-0.7000", "longitude": "37.6333" },
  { "name": "Mbeere North Ward", "subCounty": "Mbeere North", "county": "Embu", "latitude": "-0.5833", "longitude": "37.6000" },

  { "name": "Machakos Town Ward", "subCounty": "Machakos Town", "county": "Machakos", "latitude": "-1.5167", "longitude": "37.2667" },
  { "name": "Mavoko Ward", "subCounty": "Mavoko", "county": "Machakos", "latitude": "-1.4333", "longitude": "37.0167" },
  { "name": "Kangundo Ward", "subCounty": "Kangundo", "county": "Machakos", "latitude": "-1.2833", "longitude": "37.3833" },
  { "name": "Matungulu Ward", "subCounty": "Matungulu", "county": "Machakos", "latitude": "-1.2500", "longitude": "37.5000" },
  { "name": "Kathiani Ward", "subCounty": "Kathiani", "county": "Machakos", "latitude": "-1.4167", "longitude": "37.3500" },
  { "name": "Yatta Ward", "subCounty": "Yatta", "county": "Machakos", "latitude": "-1.2333", "longitude": "37.5667" },
  { "name": "Masinga Ward", "subCounty": "Masinga", "county": "Machakos", "latitude": "-1.0167", "longitude": "37.6333" },
  { "name": "Mwala Ward", "subCounty": "Mwala", "county": "Machakos", "latitude": "-1.3167", "longitude": "37.5333" },

  { "name": "Wote Ward", "subCounty": "Makueni", "county": "Makueni", "latitude": "-1.7833", "longitude": "37.6333" },
  { "name": "Mbooni Ward", "subCounty": "Mbooni", "county": "Makueni", "latitude": "-1.6500", "longitude": "37.5167" },
  { "name": "Kilome Ward", "subCounty": "Kilome", "county": "Makueni", "latitude": "-1.8167", "longitude": "37.6667" },
  { "name": "Kaiti Ward", "subCounty": "Kaiti", "county": "Makueni", "latitude": "-1.8500", "longitude": "37.5500" },
  { "name": "Kibwezi West Ward", "subCounty": "Kibwezi West", "county": "Makueni", "latitude": "-2.4000", "longitude": "37.9667" },
  { "name": "Kibwezi East Ward", "subCounty": "Kibwezi East", "county": "Makueni", "latitude": "-2.3500", "longitude": "38.0833" },

  { "name": "Kitui Central Ward", "subCounty": "Kitui Central", "county": "Kitui", "latitude": "-1.3667", "longitude": "38.0167" },
  { "name": "Kitui South Ward", "subCounty": "Kitui South", "county": "Kitui", "latitude": "-1.6000", "longitude": "38.0333" },
  { "name": "Kitui East Ward", "subCounty": "Kitui East", "county": "Kitui", "latitude": "-1.4500", "longitude": "38.2333" },
  { "name": "Kitui West Ward", "subCounty": "Kitui West", "county": "Kitui", "latitude": "-1.2500", "longitude": "37.9167" },
  { "name": "Mwingi North Ward", "subCounty": "Mwingi North", "county": "Kitui", "latitude": "-0.9167", "longitude": "38.1333" },
  { "name": "Mwingi Central Ward", "subCounty": "Mwingi Central", "county": "Kitui", "latitude": "-1.0667", "longitude": "38.0500" },
  { "name": "Mwingi West Ward", "subCounty": "Mwingi West", "county": "Kitui", "latitude": "-1.0167", "longitude": "37.8500" },

  { "name": "Murang'a Town Ward", "subCounty": "Murang'a", "county": "Murang'a", "latitude": "-0.7167", "longitude": "37.1500" },
  { "name": "Kangema Ward", "subCounty": "Kangema", "county": "Murang'a", "latitude": "-0.7000", "longitude": "37.0000" },
  { "name": "Mathioya Ward", "subCounty": "Mathioya", "county": "Murang'a", "latitude": "-0.6667", "longitude": "37.0333" },
  { "name": "Kahuro Ward", "subCounty": "Kahuro", "county": "Murang'a", "latitude": "-0.7333", "longitude": "37.1167" },
  { "name": "Maragua Ward", "subCounty": "Maragua", "county": "Murang'a", "latitude": "-0.8167", "longitude": "37.0500" },
  { "name": "Kandara Ward", "subCounty": "Kandara", "county": "Murang'a", "latitude": "-0.9167", "longitude": "37.0000" },
  { "name": "Gatanga Ward", "subCounty": "Gatanga", "county": "Murang'a", "latitude": "-0.9333", "longitude": "37.1167" },
  { "name": "Kigumo Ward", "subCounty": "Kigumo", "county": "Murang'a", "latitude": "-0.8000", "longitude": "36.9667" },

  { "name": "Ol Kalou Ward", "subCounty": "Ol Kalou", "county": "Nyandarua", "latitude": "-0.2667", "longitude": "36.3667" },
  { "name": "Ol Joro Orok Ward", "subCounty": "Ol Joro Orok", "county": "Nyandarua", "latitude": "-0.2000", "longitude": "36.3333" },
  { "name": "Ndaragwa Ward", "subCounty": "Ndaragwa", "county": "Nyandarua", "latitude": "0.0167", "longitude": "36.4333" },
  { "name": "Kipipiri Ward", "subCounty": "Kipipiri", "county": "Nyandarua", "latitude": "-0.4167", "longitude": "36.4333" },
  { "name": "Kinangop Ward", "subCounty": "Kinangop", "county": "Nyandarua", "latitude": "-0.6000", "longitude": "36.5000" },

  { "name": "Kajiado Central Ward", "subCounty": "Kajiado Central", "county": "Kajiado", "latitude": "-1.8500", "longitude": "36.7833" },
  { "name": "Kajiado North Ward", "subCounty": "Kajiado North", "county": "Kajiado", "latitude": "-1.5500", "longitude": "36.8833" },
  { "name": "Kajiado East Ward", "subCounty": "Kajiado East", "county": "Kajiado", "latitude": "-1.8000", "longitude": "37.1167" },
  { "name": "Kajiado West Ward", "subCounty": "Kajiado West", "county": "Kajiado", "latitude": "-1.9833", "longitude": "36.5000" },
  { "name": "Loitokitok Ward", "subCounty": "Loitokitok", "county": "Kajiado", "latitude": "-2.8833", "longitude": "37.5000" },
  { "name": "Isinya Ward", "subCounty": "Kajiado East", "county": "Kajiado", "latitude": "-1.6833", "longitude": "36.8500" },

  { "name": "Narok Town Ward", "subCounty": "Narok Town", "county": "Narok", "latitude": "-1.0833", "longitude": "35.8667" },
  { "name": "Narok North Ward", "subCounty": "Narok North", "county": "Narok", "latitude": "-0.9500", "longitude": "35.8500" },
  { "name": "Narok East Ward", "subCounty": "Narok East", "county": "Narok", "latitude": "-1.0000", "longitude": "36.0833" },
  { "name": "Narok South Ward", "subCounty": "Narok South", "county": "Narok", "latitude": "-1.3500", "longitude": "35.7833" },
  { "name": "Narok West Ward", "subCounty": "Narok West", "county": "Narok", "latitude": "-1.1000", "longitude": "35.3500" },
  { "name": "Trans Mara East Ward", "subCounty": "Trans Mara East", "county": "Narok", "latitude": "-1.1333", "longitude": "34.9000" },
  { "name": "Trans Mara West Ward", "subCounty": "Trans Mara West", "county": "Narok", "latitude": "-1.1000", "longitude": "34.7000" },

  { "name": "Kisii Central Ward", "subCounty": "Kisii Central", "county": "Kisii", "latitude": "-0.6815", "longitude": "34.7660" },
  { "name": "Kitutu Chache South Ward", "subCounty": "Kitutu Chache South", "county": "Kisii", "latitude": "-0.6500", "longitude": "34.7500" },
  { "name": "Kitutu Chache North Ward", "subCounty": "Kitutu Chache North", "county": "Kisii", "latitude": "-0.6000", "longitude": "34.8000" },
  { "name": "Nyaribari Masaba Ward", "subCounty": "Nyaribari Masaba", "county": "Kisii", "latitude": "-0.6833", "longitude": "34.8500" },
  { "name": "Nyaribari Chache Ward", "subCounty": "Nyaribari Chache", "county": "Kisii", "latitude": "-0.7167", "longitude": "34.8167" },
  { "name": "Bomachoge Borabu Ward", "subCounty": "Bomachoge Borabu", "county": "Kisii", "latitude": "-0.8000", "longitude": "34.8333" },
  { "name": "Bomachoge Chache Ward", "subCounty": "Bomachoge Chache", "county": "Kisii", "latitude": "-0.7333", "longitude": "34.7667" },
  { "name": "South Mugirango Ward", "subCounty": "South Mugirango", "county": "Kisii", "latitude": "-0.8500", "longitude": "34.9333" },
  { "name": "Bonchari Ward", "subCounty": "Bonchari", "county": "Kisii", "latitude": "-0.7500", "longitude": "34.7000" },

  { "name": "Nyamira Town Ward", "subCounty": "Nyamira North", "county": "Nyamira", "latitude": "-0.5667", "longitude": "34.9333" },
  { "name": "Manga Ward", "subCounty": "Manga", "county": "Nyamira", "latitude": "-0.6000", "longitude": "35.0000" },
  { "name": "Masaba North Ward", "subCounty": "Masaba North", "county": "Nyamira", "latitude": "-0.5000", "longitude": "34.9667" },
  { "name": "Borabu Ward", "subCounty": "Borabu", "county": "Nyamira", "latitude": "-0.6833", "longitude": "35.0167" },

  { "name": "Siaya Town Ward", "subCounty": "Alego Usonga", "county": "Siaya", "latitude": "0.0608", "longitude": "34.2875" },
  { "name": "Gem Ward", "subCounty": "Gem", "county": "Siaya", "latitude": "0.0833", "longitude": "34.3500" },
  { "name": "Ugenya Ward", "subCounty": "Ugenya", "county": "Siaya", "latitude": "0.1500", "longitude": "34.2833" },
  { "name": "Ugunja Ward", "subCounty": "Ugunja", "county": "Siaya", "latitude": "0.1667", "longitude": "34.3000" },
  { "name": "Bondo Ward", "subCounty": "Bondo", "county": "Siaya", "latitude": "-0.0833", "longitude": "34.2667" },
  { "name": "Rarieda Ward", "subCounty": "Rarieda", "county": "Siaya", "latitude": "-0.0500", "longitude": "34.3167" },

  { "name": "Homa Bay Town Ward", "subCounty": "Homa Bay Town", "county": "Homa Bay", "latitude": "-0.5167", "longitude": "34.4500" },
  { "name": "Rachuonyo North Ward", "subCounty": "Rachuonyo North", "county": "Homa Bay", "latitude": "-0.4500", "longitude": "34.5667" },
  { "name": "Rachuonyo East Ward", "subCounty": "Rachuonyo East", "county": "Homa Bay", "latitude": "-0.4167", "longitude": "34.6833" },
  { "name": "Rachuonyo South Ward", "subCounty": "Rachuonyo South", "county": "Homa Bay", "latitude": "-0.5500", "longitude": "34.6333" },
  { "name": "Rangwe Ward", "subCounty": "Rangwe", "county": "Homa Bay", "latitude": "-0.5833", "longitude": "34.5500" },
  { "name": "Suba North Ward", "subCounty": "Suba North", "county": "Homa Bay", "latitude": "-0.4500", "longitude": "34.1167" },
  { "name": "Suba South Ward", "subCounty": "Suba South", "county": "Homa Bay", "latitude": "-0.5333", "longitude": "34.2000" },
  { "name": "Ndhiwa Ward", "subCounty": "Ndhiwa", "county": "Homa Bay", "latitude": "-0.7167", "longitude": "34.4500" },
  { "name": "Mbita Ward", "subCounty": "Mbita", "county": "Homa Bay", "latitude": "-0.4333", "longitude": "34.2000" },

  { "name": "Migori Town Ward", "subCounty": "Suna East", "county": "Migori", "latitude": "-1.0633", "longitude": "34.4731" },
  { "name": "Suna West Ward", "subCounty": "Suna West", "county": "Migori", "latitude": "-1.0167", "longitude": "34.4000" },
  { "name": "Awendo Ward", "subCounty": "Awendo", "county": "Migori", "latitude": "-0.9000", "longitude": "34.6000" },
  { "name": "Rongo Ward", "subCounty": "Rongo", "county": "Migori", "latitude": "-0.8000", "longitude": "34.6167" },
  { "name": "Uriri Ward", "subCounty": "Uriri", "county": "Migori", "latitude": "-0.9500", "longitude": "34.5500" },
  { "name": "Nyatike Ward", "subCounty": "Nyatike", "county": "Migori", "latitude": "-0.8833", "longitude": "34.3167" },
  { "name": "Kuria West Ward", "subCounty": "Kuria West", "county": "Migori", "latitude": "-1.1000", "longitude": "34.6500" },
  { "name": "Kuria East Ward", "subCounty": "Kuria East", "county": "Migori", "latitude": "-1.1333", "longitude": "34.7500" },

  { "name": "Mvita Ward", "subCounty": "Mvita", "county": "Mombasa", "latitude": "-4.0435", "longitude": "39.6682" },
  { "name": "Changamwe Ward", "subCounty": "Changamwe", "county": "Mombasa", "latitude": "-4.0333", "longitude": "39.6167" },
  { "name": "Jomvu Ward", "subCounty": "Jomvu", "county": "Mombasa", "latitude": "-4.0167", "longitude": "39.6000" },
  { "name": "Kisauni Ward", "subCounty": "Kisauni", "county": "Mombasa", "latitude": "-3.9833", "longitude": "39.6833" },
  { "name": "Likoni Ward", "subCounty": "Likoni", "county": "Mombasa", "latitude": "-4.1000", "longitude": "39.6500" },
  { "name": "Nyali Ward", "subCounty": "Nyali", "county": "Mombasa", "latitude": "-4.0167", "longitude": "39.7167" },

  { "name": "Kilifi Town Ward", "subCounty": "Kilifi North", "county": "Kilifi", "latitude": "-3.6333", "longitude": "39.8500" },
  { "name": "Kilifi South Ward", "subCounty": "Kilifi South", "county": "Kilifi", "latitude": "-3.8000", "longitude": "39.8833" },
  { "name": "Malindi Ward", "subCounty": "Malindi", "county": "Kilifi", "latitude": "-3.2167", "longitude": "40.1167" },
  { "name": "Magarini Ward", "subCounty": "Magarini", "county": "Kilifi", "latitude": "-2.9667", "longitude": "40.0500" },
  { "name": "Ganze Ward", "subCounty": "Ganze", "county": "Kilifi", "latitude": "-3.5000", "longitude": "39.5833" },
  { "name": "Rabai Ward", "subCounty": "Rabai", "county": "Kilifi", "latitude": "-3.9500", "longitude": "39.5500" },
  { "name": "Kaloleni Ward", "subCounty": "Kaloleni", "county": "Kilifi", "latitude": "-3.7500", "longitude": "39.5833" },

  { "name": "Kwale Town Ward", "subCounty": "Matuga", "county": "Kwale", "latitude": "-4.1833", "longitude": "39.4500" },
  { "name": "Msambweni Ward", "subCounty": "Msambweni", "county": "Kwale", "latitude": "-4.4667", "longitude": "39.4833" },
  { "name": "Lunga Lunga Ward", "subCounty": "Lunga Lunga", "county": "Kwale", "latitude": "-4.5500", "longitude": "39.1333" },
  { "name": "Kinango Ward", "subCounty": "Kinango", "county": "Kwale", "latitude": "-4.1167", "longitude": "39.3167" },

  { "name": "Wundanyi Ward", "subCounty": "Wundanyi", "county": "Taita-Taveta", "latitude": "-3.4000", "longitude": "38.3667" },
  { "name": "Voi Ward", "subCounty": "Voi", "county": "Taita-Taveta", "latitude": "-3.3833", "longitude": "38.5667" },
  { "name": "Taveta Ward", "subCounty": "Taveta", "county": "Taita-Taveta", "latitude": "-3.4000", "longitude": "37.6833" },
  { "name": "Mwatate Ward", "subCounty": "Mwatate", "county": "Taita-Taveta", "latitude": "-3.5167", "longitude": "38.3833" },

  { "name": "Lamu Town Ward", "subCounty": "Lamu East", "county": "Lamu", "latitude": "-2.2686", "longitude": "40.9020" },
  { "name": "Mpeketoni Ward", "subCounty": "Lamu West", "county": "Lamu", "latitude": "-2.0833", "longitude": "40.1167" },

  { "name": "Hola Ward", "subCounty": "Galole", "county": "Tana River", "latitude": "-1.5000", "longitude": "40.0333" },
  { "name": "Garsen Ward", "subCounty": "Garsen", "county": "Tana River", "latitude": "-2.2667", "longitude": "40.1000" },
  { "name": "Bura Ward", "subCounty": "Bura", "county": "Tana River", "latitude": "-1.1000", "longitude": "39.9500" },

  { "name": "Garissa Town Ward", "subCounty": "Garissa Township", "county": "Garissa", "latitude": "-0.4569", "longitude": "39.6583" },
  { "name": "Balambala Ward", "subCounty": "Balambala", "county": "Garissa", "latitude": "-0.7167", "longitude": "39.4667" },
  { "name": "Dadaab Ward", "subCounty": "Dadaab", "county": "Garissa", "latitude": "0.0500", "longitude": "40.3167" },
  { "name": "Lagdera Ward", "subCounty": "Lagdera", "county": "Garissa", "latitude": "-0.2833", "longitude": "39.5167" },
  { "name": "Fafi Ward", "subCounty": "Fafi", "county": "Garissa", "latitude": "-0.4000", "longitude": "40.1500" },
  { "name": "Ijara Ward", "subCounty": "Ijara", "county": "Garissa", "latitude": "-1.5833", "longitude": "40.5333" },

  { "name": "Wajir Town Ward", "subCounty": "Wajir East", "county": "Wajir", "latitude": "1.7471", "longitude": "40.0573" },
  { "name": "Wajir North Ward", "subCounty": "Wajir North", "county": "Wajir", "latitude": "2.7500", "longitude": "40.1833" },
  { "name": "Wajir South Ward", "subCounty": "Wajir South", "county": "Wajir", "latitude": "1.0667", "longitude": "40.0667" },
  { "name": "Wajir West Ward", "subCounty": "Wajir West", "county": "Wajir", "latitude": "1.7000", "longitude": "39.4833" },
  { "name": "Eldas Ward", "subCounty": "Eldas", "county": "Wajir", "latitude": "2.2167", "longitude": "39.6167" },
  { "name": "Tarbaj Ward", "subCounty": "Tarbaj", "county": "Wajir", "latitude": "2.2833", "longitude": "40.5000" },

  { "name": "Mandera Town Ward", "subCounty": "Mandera East", "county": "Mandera", "latitude": "3.9370", "longitude": "41.8670" },
  { "name": "Mandera North Ward", "subCounty": "Mandera North", "county": "Mandera", "latitude": "3.8167", "longitude": "41.3000" },
  { "name": "Mandera South Ward", "subCounty": "Mandera South", "county": "Mandera", "latitude": "3.3500", "longitude": "40.5333" },
  { "name": "Mandera West Ward", "subCounty": "Mandera West", "county": "Mandera", "latitude": "3.6167", "longitude": "40.4167" },
  { "name": "Banissa Ward", "subCounty": "Banissa", "county": "Mandera", "latitude": "3.5833", "longitude": "40.5167" },
  { "name": "Lafey Ward", "subCounty": "Lafey", "county": "Mandera", "latitude": "3.5667", "longitude": "41.1833" },

  { "name": "Marsabit Town Ward", "subCounty": "Saku", "county": "Marsabit", "latitude": "2.3333", "longitude": "37.9833" },
  { "name": "North Horr Ward", "subCounty": "North Horr", "county": "Marsabit", "latitude": "3.3167", "longitude": "36.9333" },
  { "name": "Laisamis Ward", "subCounty": "Laisamis", "county": "Marsabit", "latitude": "1.5833", "longitude": "37.8000" },
  { "name": "Moyale Ward", "subCounty": "Moyale", "county": "Marsabit", "latitude": "3.5167", "longitude": "39.0500" },

  { "name": "Isiolo Town Ward", "subCounty": "Isiolo", "county": "Isiolo", "latitude": "0.3500", "longitude": "37.5833" },
  { "name": "Garbatulla Ward", "subCounty": "Garbatulla", "county": "Isiolo", "latitude": "0.5333", "longitude": "38.5167" },
  { "name": "Merti Ward", "subCounty": "Merti", "county": "Isiolo", "latitude": "1.0667", "longitude": "38.6833" },

  { "name": "Maralal Ward", "subCounty": "Samburu Central", "county": "Samburu", "latitude": "1.1000", "longitude": "36.7000" },
  { "name": "Samburu North Ward", "subCounty": "Samburu North", "county": "Samburu", "latitude": "1.8500", "longitude": "36.6167" },
  { "name": "Samburu East Ward", "subCounty": "Samburu East", "county": "Samburu", "latitude": "1.1333", "longitude": "37.5333" },

  { "name": "Lodwar Ward", "subCounty": "Turkana Central", "county": "Turkana", "latitude": "3.1167", "longitude": "35.6000" },
  { "name": "Turkana North Ward", "subCounty": "Turkana North", "county": "Turkana", "latitude": "4.3333", "longitude": "35.8333" },
  { "name": "Turkana South Ward", "subCounty": "Turkana South", "county": "Turkana", "latitude": "2.5000", "longitude": "35.5833" },
  { "name": "Turkana East Ward", "subCounty": "Turkana East", "county": "Turkana", "latitude": "3.3333", "longitude": "36.6500" },
  { "name": "Turkana West Ward", "subCounty": "Turkana West", "county": "Turkana", "latitude": "3.5000", "longitude": "34.8500" },
  { "name": "Loima Ward", "subCounty": "Loima", "county": "Turkana", "latitude": "3.0167", "longitude": "35.0667" },

  { "name": "Kapenguria Ward", "subCounty": "West Pokot", "county": "West Pokot", "latitude": "1.2333", "longitude": "35.1167" },
  { "name": "Pokot South Ward", "subCounty": "Pokot South", "county": "West Pokot", "latitude": "1.0500", "longitude": "35.4500" },
  { "name": "Pokot North Ward", "subCounty": "Pokot North", "county": "West Pokot", "latitude": "1.7000", "longitude": "35.1333" },
  { "name": "Pokot Central Ward", "subCounty": "Pokot Central", "county": "West Pokot", "latitude": "1.5833", "longitude": "35.1833" },

  { "name": "Iten Ward", "subCounty": "Keiyo North", "county": "Elgeyo-Marakwet", "latitude": "0.6667", "longitude": "35.5000" },
  { "name": "Keiyo South Ward", "subCounty": "Keiyo South", "county": "Elgeyo-Marakwet", "latitude": "0.4833", "longitude": "35.5333" },
  { "name": "Marakwet East Ward", "subCounty": "Marakwet East", "county": "Elgeyo-Marakwet", "latitude": "1.0833", "longitude": "35.5333" },
  { "name": "Marakwet West Ward", "subCounty": "Marakwet West", "county": "Elgeyo-Marakwet", "latitude": "1.0500", "longitude": "35.4333" },

  { "name": "Kabarnet Ward", "subCounty": "Baringo Central", "county": "Baringo", "latitude": "0.4833", "longitude": "35.7500" },
  { "name": "Baringo North Ward", "subCounty": "Baringo North", "county": "Baringo", "latitude": "0.7833", "longitude": "35.8833" },
  { "name": "Baringo South Ward", "subCounty": "Baringo South", "county": "Baringo", "latitude": "0.3667", "longitude": "35.9000" },
  { "name": "Eldama Ravine Ward", "subCounty": "Koibatek", "county": "Baringo", "latitude": "0.0500", "longitude": "35.7167" },
  { "name": "Mogotio Ward", "subCounty": "Mogotio", "county": "Baringo", "latitude": "-0.0167", "longitude": "35.9333" },
  { "name": "Tiaty Ward", "subCounty": "Tiaty", "county": "Baringo", "latitude": "0.9500", "longitude": "35.9500" },

  { "name": "Busia Town Ward", "subCounty": "Busia", "county": "Busia", "latitude": "0.4608", "longitude": "34.1108" },
  { "name": "Teso North Ward", "subCounty": "Teso North", "county": "Busia", "latitude": "0.5833", "longitude": "34.2667" },
  { "name": "Teso South Ward", "subCounty": "Teso South", "county": "Busia", "latitude": "0.5000", "longitude": "34.2833" },
  { "name": "Nambale Ward", "subCounty": "Nambale", "county": "Busia", "latitude": "0.4667", "longitude": "34.2500" },
  { "name": "Butula Ward", "subCounty": "Butula", "county": "Busia", "latitude": "0.3667", "longitude": "34.3167" },
  { "name": "Samia Ward", "subCounty": "Samia", "county": "Busia", "latitude": "0.3833", "longitude": "34.0500" },
  { "name": "Budalangi Ward", "subCounty": "Budalangi", "county": "Busia", "latitude": "0.1333", "longitude": "34.0333" },

  { "name": "Chuka Town Ward", "subCounty": "Chuka/Igambangombe", "county": "Tharaka-Nithi", "latitude": "-0.3333", "longitude": "37.6500" },
  { "name": "Tharaka North Ward", "subCounty": "Tharaka North", "county": "Tharaka-Nithi", "latitude": "-0.1833", "longitude": "37.8500" },
  { "name": "Tharaka South Ward", "subCounty": "Tharaka South", "county": "Tharaka-Nithi", "latitude": "-0.2500", "longitude": "37.9333" },
  { "name": "Maara Ward", "subCounty": "Maara", "county": "Tharaka-Nithi", "latitude": "-0.4000", "longitude": "37.6167" },
]
#################################################################################################
COUNTIES BELOW

[
  { "name": "Subukia Ward", "subCounty": "Subukia", "county": "Nakuru", "latitude": "-0.0076", "longitude": "36.2031" },
  { "name": "Nakuru Town West Ward", "subCounty": "Nakuru Town West", "county": "Nakuru", "latitude": "-0.2900", "longitude":" 36.0600" },

  { "name": "Luanda South Ward", "subCounty": "Luanda", "county": "Vihiga", "latitude": "-0.0122", "longitude": "34.5631" },

  { "name": "Chemelil/Chemase Ward", "subCounty": "Tinderet", "county": "Nandi", "latitude": "-0.0156", "longitude": "35.0394" },

  { "name": "Eldoret East Ward", "subCounty": "Moiben", "county": "Uasin Gishu", "latitude": "0.5143", "longitude": "35.2698" },

  { "name": "Kabazi Ward", "subCounty": "Laikipia East", "county": "Laikipia", "latitude": "0.0156", "longitude": "36.8761" },

  { "name": "Mwea Ward", "subCounty": "Mwea", "county": "Kirinyaga", "latitude": "-0.6590", "longitude": "37.3537" },

  { "name": "Githunguri Ward", "subCounty": "Githunguri", "county": "Kiambu", "latitude": "-1.0456", "longitude": "36.7891" },

  { "name": "Kitale Ward", "subCounty": "Kitale", "county": "Trans-Nzoia", "latitude": "1.0167", "longitude": "35.0000" },

  { "name": "Bungoma Central Ward", "subCounty": "Bungoma Central", "county": "Bungoma", "latitude": "0.5635", "longitude": "34.5606" },
  { "name": "Webuye East Ward", "subCounty": "Webuye East", "county": "Bungoma", "latitude": "0.5833", "longitude": "34.7667" },

  { "name": "Lurambi Ward", "subCounty": "Lurambi", "county": "Kakamega", "latitude": "0.2833", "longitude": "34.7500" },

  { "name": "Kisumu East Ward", "subCounty": "Kisumu East", "county": "Kisumu", "latitude": "-0.0833", "longitude": "34.8000" },

  { "name": "Kericho Ward", "subCounty": "Kericho", "county": "Kericho", "latitude": "-0.3689", "longitude": "35.2863" },

  { "name": "Nyeri Town Ward", "subCounty": "Nyeri Central", "county": "Nyeri", "latitude": "-0.4197", "longitude": "36.9553" },

  { "name": "Westlands Ward", "subCounty": "Westlands", "county": "Nairobi", "latitude": "-1.2500", "longitude": "36.8000" },


  { "name": "Meru Town Ward", "subCounty": "Imenti North", "county": "Meru", "latitude": "0.0500", "longitude": "37.6500" },

  { "name": "Embu Town Ward", "subCounty": "Manyatta", "county": "Embu", "latitude": "-0.5333", "longitude": "37.4500" },

  { "name": "Machakos Town Ward", "subCounty": "Machakos Town", "county": "Machakos", "latitude": "-1.5167", "longitude": "37.2667" },
  { "name": "Mavoko Ward", "subCounty": "Mavoko", "county": "Machakos", "latitude": "-1.4333", "longitude": "37.0167" },

  { "name": "Wote Ward", "subCounty": "Makueni", "county": "Makueni", "latitude": "-1.7833", "longitude": "37.6333" },

  { "name": "Kitui Central Ward", "subCounty": "Kitui Central", "county": "Kitui", "latitude": "-1.3667", "longitude": "38.0167" },

  { "name": "Murang'a Town Ward", "subCounty": "Murang'a", "county": "Murang'a", "latitude": "-0.7167", "longitude": "37.1500" },

  { "name": "Ol Kalou Ward", "subCounty": "Ol Kalou", "county": "Nyandarua", "latitude": "-0.2667", "longitude": "36.3667" },

  { "name": "Kajiado Central Ward", "subCounty": "Kajiado Central", "county": "Kajiado", "latitude": "-1.8500", "longitude": "36.7833" },

  { "name": "Narok Town Ward", "subCounty": "Narok Town", "county": "Narok", "latitude": "-1.0833", "longitude": "35.8667" },

  { "name": "Kisii Central Ward", "subCounty": "Kisii Central", "county": "Kisii", "latitude": "-0.6815", "longitude": "34.7660" },

  { "name": "Nyamira Town Ward", "subCounty": "Nyamira North", "county": "Nyamira", "latitude": "-0.5667", "longitude": "34.9333" },

  { "name": "Siaya Town Ward", "subCounty": "Alego Usonga", "county": "Siaya", "latitude": "0.0608", "longitude": "34.2875" },

  { "name": "Homa Bay Town Ward", "subCounty": "Homa Bay Town", "county": "Homa Bay", "latitude": "-0.5167", "longitude": "34.4500" },

  { "name": "Migori Town Ward", "subCounty": "Suna East", "county": "Migori", "latitude": "-1.0633", "longitude": "34.4731" },

  { "name": "Mvita Ward", "subCounty": "Mvita", "county": "Mombasa", "latitude": "-4.0435", "longitude": "39.6682" },

  { "name": "Kilifi Town Ward", "subCounty": "Kilifi North", "county": "Kilifi", "latitude": "-3.6333", "longitude": "39.8500" },

  { "name": "Kwale Town Ward", "subCounty": "Matuga", "county": "Kwale", "latitude": "-4.1833", "longitude": "39.4500" },

  { "name": "Wundanyi Ward", "subCounty": "Wundanyi", "county": "Taita-Taveta", "latitude": "-3.4000", "longitude": "38.3667" },

  { "name": "Lamu Town Ward", "subCounty": "Lamu East", "county": "Lamu", "latitude": "-2.2686", "longitude": "40.9020" },

  { "name": "Hola Ward", "subCounty": "Galole", "county": "Tana River", "latitude": "-1.5000", "longitude": "40.0333" },

  { "name": "Garissa Town Ward", "subCounty": "Garissa Township", "county": "Garissa", "latitude": "-0.4569", "longitude": "39.6583" },
  { "name": "Balambala Ward", "subCounty": "Balambala", "county": "Garissa", "latitude": "-0.7167", "longitude": "39.4667" },

  { "name": "Wajir Town Ward", "subCounty": "Wajir East", "county": "Wajir", "latitude": "1.7471", "longitude": "40.0573" },
  { "name": "Wajir North Ward", "subCounty": "Wajir North", "county": "Wajir", "latitude": "2.7500", "longitude": "40.1833" },

  { "name": "Mandera Town Ward", "subCounty": "Mandera East", "county": "Mandera", "latitude": "3.9370", "longitude": "41.8670" },

  { "name": "Marsabit Town Ward", "subCounty": "Saku", "county": "Marsabit", "latitude": "2.3333", "longitude": "37.9833" },

  { "name": "Isiolo Town Ward", "subCounty": "Isiolo", "county": "Isiolo", "latitude": "0.3500", "longitude": "37.5833" },

  { "name": "Maralal Ward", "subCounty": "Samburu Central", "county": "Samburu", "latitude": "1.1000", "longitude": "36.7000" },

  { "name": "Lodwar Ward", "subCounty": "Turkana Central", "county": "Turkana", "latitude": "3.1167", "longitude": "35.6000" },

  { "name": "Kapenguria Ward", "subCounty": "West Pokot", "county": "West Pokot", "latitude": "1.2333", "longitude": "35.1167" },

  { "name": "Iten Ward", "subCounty": "Keiyo North", "county": "Elgeyo-Marakwet", "latitude": "0.6667", "longitude": "35.5000" },

  { "name": "Kabarnet Ward", "subCounty": "Baringo Central", "county": "Baringo", "latitude": "0.4833", "longitude": "35.7500" },

  { "name": "Busia Town Ward", "subCounty": "Busia", "county": "Busia", "latitude": "0.4608", "longitude": "34.1108" },

  { "name": "Chuka Town Ward", "subCounty": "Chuka/Igambangombe", "county": "Tharaka-Nithi", "latitude": "-0.3333", "longitude": "37.6500" },
]

##############################################################################################################################
COUNTIES SCRIPT
##############################################################################################################################

from apps.core.models import County  

counties_data = [
    {"name": "Mombasa", "code": "001"}, {"name": "Kwale", "code": "002"},
    {"name": "Kilifi", "code": "003"}, {"name": "Tana River", "code": "004"},
    {"name": "Lamu", "code": "005"}, {"name": "Taita-Taveta", "code": "006"},
    {"name": "Garissa", "code": "007"}, {"name": "Wajir", "code": "008"},
    {"name": "Mandera", "code": "009"}, {"name": "Marsabit", "code": "010"},
    {"name": "Isiolo", "code": "011"}, {"name": "Meru", "code": "012"},
    {"name": "Tharaka-Nithi", "code": "013"}, {"name": "Embu", "code": "014"},
    {"name": "Kitui", "code": "015"}, {"name": "Machakos", "code": "016"},
    {"name": "Makueni", "code": "017"}, {"name": "Nyandarua", "code": "018"},
    {"name": "Nyeri", "code": "019"}, {"name": "Kirinyaga", "code": "020"},
    {"name": "Murang'a", "code": "021"}, {"name": "Kiambu", "code": "022"},
    {"name": "Turkana", "code": "023"}, {"name": "West Pokot", "code": "024"},
    {"name": "Samburu", "code": "025"}, {"name": "Trans-Nzoia", "code": "026"},
    {"name": "Uasin Gishu", "code": "027"}, {"name": "Elgeyo-Marakwet", "code": "028"},
    {"name": "Nandi", "code": "029"}, {"name": "Baringo", "code": "030"},
    {"name": "Laikipia", "code": "031"}, {"name": "Nakuru", "code": "032"},
    {"name": "Narok", "code": "033"}, {"name": "Kajiado", "code": "034"},
    {"name": "Kericho", "code": "035"}, {"name": "Bomet", "code": "036"},
    {"name": "Kakamega", "code": "037"}, {"name": "Vihiga", "code": "038"},
    {"name": "Bungoma", "code": "039"}, {"name": "Busia", "code": "040"},
    {"name": "Siaya", "code": "041"}, {"name": "Kisumu", "code": "042"},
    {"name": "Homa Bay", "code": "043"}, {"name": "Migori", "code": "044"},
    {"name": "Kisii", "code": "045"}, {"name": "Nyamira", "code": "046"},
    {"name": "Nairobi", "code": "047"}
]

# Create list of County objects
county_objects = [County(name=item['name'], code=item['code']) for item in counties_data]

# Execute bulk insert
County.objects.bulk_create(
    county_objects, 
    update_conflicts=True,
    unique_fields=['name'],
    update_fields=['code']
)

#############################################################################################################
from django.utils.text import slugify
from apps.core.models import CropCategory, Crop  # <--- CHANGE 'your_app_name'

# Raw Data
data = """
Cereals Barley
Cereals Finger millet
Cereals Foxtail Millet
Cereals Lowland Irrigated Rice
Cereals Lowland Irrigated/rainfed Rice
Cereals Maize
Cereals Pearl Millet
Cereals Sorghum
Cereals Upland Rice
Cereals Wheat
Fruit Trees Apples
Fruit Trees Apricot
Fruit Trees Avocado
Fruit Trees Chocolate Berry
Fruit Trees Custard Apple
Fruit Trees Desert Date
Fruit Trees Grape Fruit
Fruit Trees Grapes
Fruit Trees Guava
Fruit Trees Jackfruit
Fruit Trees Lemons
Fruit Trees Limes
Fruit Trees Loquat
Fruit Trees Mandarins
Fruit Trees Mango
Fruit Trees Mulberry
Fruit Trees Paw paw
Fruit Trees Peaches
Fruit Trees Pears
Fruit Trees Plums
Fruit Trees pomegranate
Fruit Trees Sweet Oranges
Fruit Trees Tangarine
Fruit Trees White Sapote
Horticulture  Banana
Horticulture  Beetroot
Horticulture  Cabbages
Horticulture  Cape Gooseberry
Horticulture  Carrots
Horticulture  Chives
Horticulture  French beans
Horticulture  Leeks
Horticulture  Mushroom
Horticulture  Onion
Horticulture  Passion fruit
Horticulture  Pineapples
Horticulture  Pumpkin
Horticulture  Strawberry
Horticulture  Tomato
Horticulture  Water melon
Indigenous Vegetables Jute Mallow
Indigenous Vegetables Nightshade
Indigenous Vegetables Slender leaf/mitoo
Indigenous Vegetables Spider plant
Indigenous Vegetables Terere
Industrial Crops  Cocoa
Industrial Crops  Coffee
Industrial Crops  Cotton
Industrial Crops  Miraa
Industrial Crops  Sisal
Industrial Crops  Sugarcane
Industrial Crops  Tea
Legumes Chickpea
Legumes Climbing beans
Legumes Common Bean
Legumes Cowpeas
Legumes Dolichos Beans
Legumes Garden Peas
Legumes Greengram
Legumes Pigeon pea
Legumes Runner/Lima beans
Legumes Runner/Lima/Butter beans
Medicinal and Aromatic  Artemisia
Medicinal and Aromatic  Basil
Medicinal and Aromatic  Coriander
Medicinal and Aromatic  Garlic
Medicinal and Aromatic  Ginger
Medicinal and Aromatic  Lemon Grass
Medicinal and Aromatic  Mint
Medicinal and Aromatic  Moringa
Medicinal and Aromatic  Parsely
Medicinal and Aromatic  Peppers
Medicinal and Aromatic  Rosemary
Medicinal and Aromatic  Sesame(Simsim)
Medicinal and Aromatic  sessame(Simsim)
Medicinal and Aromatic  Stevia
Medicinal and Aromatic  Tindori
Medicinal and Aromatic  turmeric
Medicinal and Aromatic  Turnip
Medicinal and Aromatic  Vanilla
Nuts and Oil Crops  Cashew
Nuts and Oil Crops  Macadamia
Nuts and Oil Crops  Coconut
Nuts and Oil Crops  Jatropha
Nuts and Oil Crops  Olives
Nuts and Oil Crops  Palm tree
Roots and Tubers  Arrow root
Roots and Tubers  Cassava
Roots and Tubers  Potato
Roots and Tubers  Sweetpotato
Roots and Tubers  Yam
Vegetables  Asparagus
Vegetables  Baby corn
Vegetables  Broccolli
Vegetables  Cauliflower
Vegetables  Courgettes
Vegetables  Dudhi
Vegetables  Jerusalem Artichoke
Vegetables  Kales
Vegetables  Karella
Vegetables  Lettuce
Vegetables  Okra
Vegetables  Pumpkin
Vegetables  Pumpkins
Vegetables  Spinach
Vegetables  Stinging Nettle
"""

# Process the data
lines = data.strip().split('\n')
category_objects = {}

for line in lines:
    cat_name, crop_name = line.split('\t')
    
    # 1. Standardize and Clean
    cat_name = cat_name.strip()
    crop_name = crop_name.strip()
    
    # Simple deduplication for typos in the source list
    if crop_name.lower() == "pumpkins": crop_name = "Pumpkin"
    if "sessame" in crop_name.lower(): crop_name = "Sesame (Simsim)"
    
    # 2. Handle Category
    cat_id = slugify(cat_name)
    if cat_id not in category_objects:
        cat_obj, _ = CropCategory.objects.get_or_create(
            id=cat_id,
            defaults={'name': cat_name}
        )
        category_objects[cat_id] = cat_obj
    
    # 3. Handle Crop
    # Note: We use crop name + category in ID to handle "Pumpkin" 
    # appearing in multiple categories.
    crop_id = slugify(f"{crop_name} {cat_name}")
    
    Crop.objects.get_or_create(
        id=crop_id,
        defaults={
            'name': crop_name,
            'category': category_objects[cat_id],
            'suitable_regions': [],
            'suitable_long_rains': True,
            'suitable_short_rains': True
        }
    )

print("Finished populating Crops and Categories.")
########################################################################################################################

SUBCOUNTIES
#########################################################################################################################
sqlite
INSERT OR IGNORE INTO
subcounty_id  subcounty_name  county
293 Likuyani  30
290 Sigor 47
289 Pokot South 47
288 Kapenguria  47
287 Kacheliba 47
286 Wajir West  47
285 Wajir South 16
284 Wajir North 16
283 Wajir East  16
282 Tarbaj  16
281 Eldas 16
280 Vihiga  46
279 Sabatia 46
278 Luanda  46
277 Hamisi  46
276 Emuhaya 46
275 Turbo 33
274 Soy 33
273 Moiben  33
272 Kesses  33
271 Kapseret  33
270 Ainabkoi  33
269 Turkana West  29
268 Turkana South 29
267 Turkana North 29
266 Turkana East  29
265 Turkana Central 29
264 Loima 29
263 Saboti  32
262 Kwanza  32
261 Kiminini  32
260 Endebess  32
259 Cherangany  32
258 Tharaka 21
257 Maara 21
256 Chuka/IgambangOmbe 21
255 Garsen  13
254 Galole  13
253 Bura  13
252 Wundanyi  15
251 Voi 15
250 Taveta  15
249 Mwatate 15
248 Ugunja  15
247 Ugenya  45
246 Rarieda 45
245 Gem 45
244 Bondo 45
243 Alego Usonga  45
242 Samburu West  31
241 Samburu North 31
240 Samburu East  31
239 Tetu  25
238 Othaya  25
237 Nyeri Town  25
236 Mukurweini  25
235 Mathira 25
234 Kieni 25
233 Ol Kalou  24
232 Oljoroorok  24
231 Ndaragwa  24
230 Kipipiri  24
229 Kinangop  24
228 West Mugirango  44
227 North Mugirango 44
226 Kitutu Masaba 44
225 Borabu  44
224 Narok West  38
223 Narok South 38
222 Narok North 38
221 Narok East  38
220 Kilgoris  38
219 Emurua Dikirr 38
218 Tinderet  34
217 Nandi Hills 34
216 Mosop 34
215 Emgwen  34
214 Chesumei  34
213 Aldai 34
212 Subukia 37
211 Rongai  37
210 Njoro 37
209 Nakuru Town West  37
208 Nakuru Town East  37
207 Naivasha  37
206 Molo  37
205 Kuresoi South 37
204 Kuresoi North 37
203 Gilgil  37
202 Bahati  37
201 Westlands 9
200 Starehe 9
199 Ruaraka 9
198 Roysambu  9
197 Mathare 9
196 Makadara  9
195 Langata 9
194 Kibra 9
193 Kasarani  9
192 Kamukunji 9
191 Embakasi West 9
190 Embakasi South  9
189 Embakasi North  9
188 Embakasi East 9
187 Embakasi Central  9
186 Dagoretti South 9
185 Dagoretti North 9
184 Mathioya  27
183 Maragwa 27
182 Kiharu  27
181 Kigumo  27
180 Kangema 27
179 Kandara 27
178 Gatanga 27
177 Nyali 10
176 Mvita 10
175 Likoni  10
174 Kisauni 10
173 Jomvu 10
172 Changamwe 10
171 Uriri 42
170 Suna West 42
169 Suna East 42
168 Rongo 42
167 Nyatike 42
166 Kuria West  42
165 Kuria East  42
163 Tigania West  20
162 Tigania East  20
161 Imenti South  20
160 North Imenti  20
159 Igembe South  20
158 Igembe North  20
157 Igembe Central  20
156 Imenti Central  20
155 Buuri 20
154 Saku  18
153 North Horr  18
152 Moyale  18
151 Laisamis  18
150 Mandera West  17
149 Mandera South 17
148 Mandera North 17
147 Mandera East  17
146 Lafey 17
145 Banissa 17
144 Mbooni  23
143 Makueni 23
142 Kilome  23
141 Kibwezi West  23
140 Kibwezi East  23
139 Kaiti 23
138 Yatta 1
137 Mwala 1
136 Mavoko  1
135 Matungulu 1
134 Masinga 1
133 Machakos Town 1
132 Kathiani  1
131 Kangundo  1
130 Lamu West 14
129 Lamu East 14
128 Laikipia West 36
127 Laikipia North  36
126 Laikipia East 36
125 Msambweni 11
124 Matuga  11
123 Lunga Lunga 11
122 Kinango 11
121 Mwingi West 22
120 Mwingi North  22
119 Mwingi Central  22
118 Kitui West  22
117 Kitui South 22
116 Kitui Rural 22
115 Kitui East  22
114 Kitui Central 22
113 Seme  41
112 Nyando  41
111 Nyakach 41
110 Muhoroni  41
109 Kisumu West 41
108 Kisumu East 41
107 Kisumu Central  41
106 South Mugirango 43
105 Nyaribari Masaba  43
104 Nyaribari Chache  43
103 Kitutu Chache South 43
102 Kitutu Chache North 43
101 Bonchari  43
100 Bomachoge Chache  43
99  Bomachoge Borabu  43
98  Bobasi  43
97  Ndia  26
96  Mwea  26
95  Kirinyaga Central 26
94  Gichugu 26
93  Rabai 12
92  Malindi 12
91  Magarini  12
90  Kilifi South  12
89  Kilifi North  12
88  Kaloleni  12
87  Ganze 12
86  Thika Town  28
85  Ruiru 28
84  Limuru  28
83  Lari  28
82  Kikuyu  28
81  Kiambu  28
80  Kiambaa 28
79  Kabete  28
78  Juja  28
77  Githunguri  28
76  Gatundu South 28
75  Gatundu North 28
74  Sigowet/Soin  40
73  Kipkelion West  40
72  Kipkelion East  40
71  Bureti  40
70  Belgut  40
69  Ainamoi 40
68  Shinyalu  30
67  Navakholo 30
66  Mumias West 30
65  Mumias East 30
64  Matungu 30
63  Malava  30
62  Lurambi 30
61  Khwisero  30
60  Ikolomani 30
59  Butere  30
58  Kajiado West  39
57  Kajiado South 39
56  Kajiado North 39
55  Kajiado East  39
54  Kajiado Central 39
53  Isiolo South  19
52  Isiolo North  19
51  Suba  8
50  Rangwe  8
49  Ndhiwa  8
48  Mbita 8
47  Kasipul 8
46  Karachuonyo 8
45  Kabondo Kasipul 8
44  Homa Bay Town 8
43  Lagdera 7
42  Ijara 7
41  Garissa Township  7
40  Fafi  7
39  Dadaab  7
38  Balambala 7
37  Runyenjes 6
36  Mbeere South  6
35  Mbeere North  6
34  Manyatta  6
33  Marakwet West 5
32  Marakwet East 5
31  Keiyo South 5
30  Keiyo North 5
29  Teso South  4
28  Teso North  4
27  Nambale 4
26  Matayos 4
25  Funyula 4
24  Butula  4
23  Budalangi 4
22  Webuye East 3
21  Webute West 3
20  Tongaren  3
19  Sirisia 3
18  Mt. Elgon 3
17  Lugari  30
16  Likuyani  3
15  Kimilili  3
14  Kanduyi 3
13  Kabuchai  3
12  Bumula  3
11  Sotik 2
10  Konoin  2
9 Chepalungu  2
8 Bomet East  2
7 Bomet Central 2
6 Tiaty 35
5 Mogotio 35
4 Eldama Ravine 35
3 Baringo South 35
2 Baringo North 35
1 Baringo Central 35

###########################################################################################################################
WARD 
##########################################################################################################################
ward  latitude  longitude altitude  annual_rain annual_temp ke_elev ke_ph lr_rain lr_temp sr_rain sr_temp
1321  4.656563  35.082297 485 589 27.443666 485 7.64  404 27.449715 185 27.4352
1337  4.613057  34.651868 472 581 27.184668 473 7.92  398 27.201143 183 27.1616
1325  4.518734  35.747793 523 455 28.211  521 8.01  311 28.150858 144 28.2952
1338  4.315263  34.995962 490 465 27.679333 490 7.67  320 27.660572 145 27.705601
1335  4.300351  34.219415 668 555 25.962667 664 7.38  381 25.952572 174 25.976801
719 4.083143  40.65973  828 305 24.289999 825 7.26  167 24.281143 138 24.302399
758 4.024609  36.459858 491 280 28.738667 470 8.12  169 28.681715 111 28.818399
757 3.967801  37.174966 666 289 26.264666 672 8.12  164 26.130285 125 26.452801
728 3.96269 41.751981 246 237 29.246  237 7.48  140 29.455429 97  28.952799
715 3.924815  40.363505 902 333 23.845333 894 7.48  195 23.795429 138 23.915199
1322  3.897059  35.488942 734 299 27.435333 742 7.52  211 27.363428 88  27.535999
727 3.892115  41.670721 288 250 28.840334 292 7.56  145 29.022858 105 28.584801
717 3.886402  40.5143 810 316 24.180666 813 7.41  177 24.134285 139 24.2456
1336  3.862214  34.994789 589 382 27.665333 589 8.18  270 27.645714 112 27.692801
716 3.845896  40.1851 771 321 24.459  774 7.47  193 24.384571 128 24.5632
725 3.81871 41.76093  246 258 29.198999 245 7.53  151 29.391428 107 28.9296
733 3.81083 41.179154 388 267 27.724333 388 7.66  149 27.824572 118 27.584
1333  3.791571  34.480585 743 464 25.797667 747 7.53  333 25.748571 131 25.8664
722 3.733466  41.318372 488 273 26.931667 481 7.34  149 27.014286 124 26.816
740 3.717376  39.919144 753 333 24.775333 754 7.66  202 24.714285 131 24.8608
1326  3.654632  35.186971 617 329 27.952999 618 8.23  234 27.938286 95  27.9736
1332  3.633419  34.901524 717 381 27.098667 650 7.65  275 27.053715 106 27.1616
724 3.621869  41.519904 362 268 28.025667 364 7.55  149 28.146856 119 27.855999
731 3.609621  40.568245 721 315 24.886  722 7.42  175 24.856571 140 24.9272
755 3.561761  38.685581 693 441 24.753666 694 6.86  272 24.516571 169 25.0856
742 3.544307  40.056256 663 317 25.311666 664 7.7 185 25.259428 132 25.3848
753 3.520191  39.052439 1103  605 22.961334 1099  6.16  379 22.765142 226 23.236
752 3.497047  39.116335 802 495 24.257334 846 6.58  306 24.065144 189 24.5264
1314  3.492244  35.733346 454 215 29.492332 467 8.12  149 29.484571 66  29.503201
739 3.426795  39.908067 737 361 24.638  738 7.25  212 24.554285 149 24.755199
750 3.410329  38.976701 654 422 25.201  657 7.39  258 24.997143 164 25.486401
1410  3.406962  39.674489 845 395 24.267  851 7.32  234 24.165714 161 24.4088
760 3.404086  36.781693 570 210 27.583  571 8.06  119 27.520571 91  27.670401
726 3.394021  41.302938 423 278 27.270666 425 7.72  147 27.345715 131 27.1656
1334  3.327285  34.79202  742 407 26.326334 737 7.63  305 26.281143 102 26.389601
1409  3.316755  39.356209 631 385 25.252666 634 7.39  232 25.076572 153 25.499201
1407  3.261096  39.435995 611 376 25.318001 611 7.49  222 25.156572 154 25.544001
730 3.25554 40.862016 519 305 26.292  520 7.35  163 26.270287 142 26.322399
759 3.228603  37.741004 832 344 24.294333 842 7.51  196 24.153143 148 24.492001
1318  3.211022  35.651445 519 239 29.249001 519 8.09  168 29.282858 71  29.201601
751 3.194994  39.148171 621 394 25.246  623 7.47  233 25.061142 161 25.504801
1313  3.190958  35.290142 587 329 28.312  590 7.9 241 28.337713 88  28.276001
743 3.184677  40.355618 596 314 25.683332 593 7.31  170 25.639999 144 25.743999
721 3.140965  41.217071 409 307 27.261333 408 7.6 162 27.296572 145 27.212
720 3.118522  41.02796  461 314 26.896999 463 7.5 164 26.900572 150 26.892
1408  3.109699  39.739884 623 350 25.604666 624 7.4 199 25.527428 151 25.712799
1315  3.053674  35.661102 507 251 29.296  503 7.76  181 29.360571 70  29.205601
754 3.048795  38.783909 549 372 25.984333 548 7.77  220 25.849144 152 26.173601
749 3.002236  36.677455 569 197 27.292999 576 8.23  115 27.268572 82  27.3272
1311  2.983188  34.912644 1608  632 21.396999 1657  6.83  490 21.342857 142 21.472799
1406  2.926296  39.912899 599 336 25.548  599 7.55  185 25.489714 151 25.629599
1447  2.92581 41.026067 392 318 27.127333 394 7.6 164 27.137714 154 27.112801
756 2.873589  38.689158 543 334 25.875  541 7.49  188 25.756571 146 26.0408
1317  2.842005  36.093538 404 235 29.194668 403 8.22  162 29.265715 73  29.095201
735 2.831778  40.831798 391 332 27.131001 390 7.68  171 27.136572 161 27.123199
1411  2.804317  39.235704 483 339 26.194334 485 7.7 189 26.086287 150 26.3456
1312  2.752953  34.873996 875 498 25.215  885 7.64  382 25.192572 116 25.246401
1399  2.720735  39.996517 506 331 26.278  507 7.52  178 26.232571 153 26.3416
1412  2.660889  39.494915 453 319 26.486  454 7.72  173 26.405714 146 26.5984
1331  2.653502  35.665879 702 319 26.789333 708 7.87  238 26.860571 81  26.6896
1398  2.636874  40.242258 540 338 26.208  547 7.41  177 26.173714 161 26.256001
1310  2.590248  35.34064  627 359 27.432667 628 8.02  269 27.494286 90  27.346401
761 2.537761  38.401928 488 322 25.996  488 7.85  178 25.954287 144 26.054399
745 2.476499  37.411269 468 249 26.650667 468 7.98  139 26.674856 110 26.6168
1394  2.445324  39.699124 409 317 26.969999 410 7.73  170 26.932571 147 27.0224
1327  2.435148  35.969211 649 293 27.106333 652 7.93  211 27.193144 82  26.9848
763 2.42781 37.917938 814 307 24.106333 813 7.5 164 24.066286 143 24.162399
1320  2.42161 36.311677 558 249 27.309999 559 8.23  170 27.377144 79  27.216
1424  2.406244  35.066072 1148  653 21.021334 1222  6.65  497 21.007999 156 21.040001
1396  2.406215  39.173959 394 321 26.831667 393 7.83  177 26.777714 144 26.9072
1395  2.398727  39.531135 399 324 27.008667 399 7.95  177 26.951427 147 27.0888
764 2.357549  38.069606 1068  477 22.069334 1064  6.87  265 22.082285 212 22.051201
1401  3.05698 40.815595 433 310 26.831667 433 7.56  161 26.826857 149 26.8384
762 2.310204  37.859666 940 339 23.356333 936 7.33  182 23.339428 157 23.379999
1329  2.285077  35.515292 762 411 25.847334 757 7.7 309 25.922857 102 25.7416
1199  2.180037  36.782883 1651  471 20.178667 1474  6.72  301 20.257143 170 20.0688
1328  2.139339  35.382837 735 437 25.692333 738 7.44  328 25.775429 109 25.576
1427  2.128554  35.12068  1361  707 20.493999 1324  6.66  532 20.5  175 20.4856
1400  2.07347 40.085658 353 340 27.558666 354 7.68  180 27.585714 160 27.5208
1421  2.065091  39.346993 337 309 27.270666 337 8.01  166 27.236  143 27.319201
1403  2.01492 40.720994 284 351 27.654001 284 7.67  178 27.668571 173 27.6336
1426  1.990512  35.273341 1321  745 20.201334 1413  6.39  559 20.254858 186 20.1264
1432  1.989558  36.156091 559 324 26.573334 559 7.84  235 26.701714 89  26.3936
1330  1.871929  35.606996 891 498 24.214001 891 7.18  373 24.305143 125 24.086401
746 1.870997  37.456693 572 346 25.358667 573 7.26  202 25.430286 144 25.2584
1425  1.829291  35.100519 1267  734 21.633667 1284  6.69  544 21.669714 190 21.5832
1397  1.808539  39.834496 271 328 28.128  272 7.87  177 28.184  151 28.049601
1405  1.774121  40.087193 264 352 28.294001 261 7.71  194 28.360571 158 28.200802
1430  1.769019  35.247387 1224  690 22.029333 1221  6.87  514 22.102858 176 21.926399
1198  1.737087  37.134092 1521  626 18.794334 1565  6.27  373 18.923429 253 18.6136
1197  1.735728  36.652189 1136  422 22.213667 1143  7.2 278 22.364571 144 22.002399
1442  1.722218  35.439367 1536  832 19.850666 1430  6.17  631 19.966286 201 19.688801
1428  1.615455  35.044522 1282  871 21.682667 1278  6.39  641 21.753714 230 21.5832
1435  1.594433  35.306745 2053  975 18.569  2042  5.87  734 18.631428 241 18.4816
1196  1.590933  36.853674 1229  491 21.118334 1219  7.03  309 21.303429 182 20.8592
1441  1.579081  35.665652 1081  598 23.028334 1067  6.81  450 23.147999 148 22.8608
747 1.555821  37.891641 591 369 25.336  594 7.69  201 25.403999 168 25.240801
257 1.546096  38.865385 274 303 27.285334 275 8.03  160 27.288572 143 27.2808
1418  1.522855  40.365233 185 343 28.459999 186 7.9 181 28.529715 162 28.3624
1319  1.49239 36.094498 818 438 24.563  784 7.25  328 24.695999 110 24.376801
1463  1.448051  35.04058  1293  953 21.631332 1306  6.63  699 21.707428 254 21.524799
1429  1.443753  34.889106 1377  1088  21.149666 1379  6.32  796 21.210857 292 21.064001
30  1.40641 35.826024 1059  616 22.772667 1073  6.53  466 22.914858 150 22.573601
1437  1.39856 35.203513 1599  966 20.174999 1602  6.55  729 20.279428 237 20.028799
1436  1.394806  35.332454 1486  925 20.025  1483  6.54  699 20.120571 226 19.891199
1440  1.393302  35.590834 1029  639 23.046333 1006  6.6 484 23.160572 155 22.8864
1191  1.352456  37.081087 1107  557 21.688334 1096  7.05  341 21.883429 216 21.415199
1431  1.317444  35.115856 2034  1084  17.584667 2085  5.61  814 17.616571 270 17.540001
1439  1.307922  35.435521 2966  1167  13.274667 2973  5.46  839 13.336572 328 13.188
1433  1.248981  35.055065 1925  1095  17.964001 1933  5.64  816 18.021143 279 17.884001
1414  1.226944  40.462666 160 343 28.596666 162 7.74  175 28.628571 168 28.552
1434  1.222476  35.165378 2148  1185  16.923334 2158  5.52  890 16.969143 295 16.8592
1456  1.206966  34.966633 1922  1057  18.157  1920  5.79  772 18.206858 285 18.0872
155 1.201009  35.662045 1035  793 21.394333 1022  6.59  605 21.498285 188 21.2488
1292  1.19745 34.779013 2060  1203  17.146667 2059  5.66  863 17.194857 340 17.079201
1416  1.194904  40.890246 116 384 28.649666 117 7.67  201 28.646286 183 28.6544
1303  1.133611  35.032242 1885  1068  18.065666 1885  5.73  784 18.118856 284 17.991199
156 1.130485  35.525731 2853  1175  11.906333 2929  5.47  828 11.966286 347 11.8224
1290  1.124877  35.127555 1867  1072  17.973333 1871  5.66  800 18.032  272 17.891201
1201  1.122418  36.512019 1767  752 16.625334 1810  6.33  526 16.841143 226 16.3232
1302  1.118553  34.921607 1829  1064  18.503668 1828  5.77  773 18.564001 291 18.419201
162 1.115712  35.278963 2329  1198  15.877334 2300  5.2 859 15.914857 339 15.8248
256 1.113194  38.27348  452 353 25.887001 455 8.04  175 25.917143 178 25.844801
1288  1.10659 35.182679 1931  1102  17.399666 1913  5.73  818 17.449142 284 17.3304
1202  1.106013  36.688579 1991  641 15.891  1974  6.53  434 16.123428 207 15.565599
1294  1.102877  34.75817  2254  1214  16.638334 2279  5.48  869 16.648571 345 16.624001
25  1.096169  35.773488 1269  691 22.278999 1199  6.54  531 22.398857 160 22.1112
1438  1.212897  35.321433 2764  1162  14.690333 2755  5.36  832 14.757143 330 14.5968
1291  1.077951  35.089351 1936  1054  18.034332 1920  5.66  786 18.082857 268 17.9664
157 1.077073  35.617738 1675  966 18.371  1329  6.03  706 18.476  260 18.223999
1195  1.076949  36.896021 1731  764 18.876333 1655  6.31  489 19.108572 275 18.551201
1293  1.062498  34.783352 2197  1275  16.134333 2160  5.54  915 16.114286 360 16.162399
28  1.058942  36.164129 842 514 23.854334 844 7.21  394 23.962286 120 23.703199
1301  1.048539  35.016012 1873  1077  18.368668 1892  5.68  793 18.403429 284 18.32
1193  1.038712  37.797645 806 452 23.877666 806 7.44  230 23.955999 222 23.768
1286  1.038309  35.254296 1991  1042  17.270666 1960  5.66  759 17.339428 283 17.1744
27  1.030538  35.941936 1048  598 22.513  1023  6.68  466 22.602858 132 22.387199
1308  1.027795  34.991181 1867  1113  18.403334 1856  5.78  819 18.409714 294 18.3944
1190  1.022093  37.403213 896 550 22.502333 893 6.93  309 22.621714 241 22.335199
1306  1.0033  34.981987 1827  1113  18.403334 1821  5.7 819 18.409714 294 18.3944
1304  0.993593  34.817397 1873  1230  17.689333 1983  5.63  889 17.667999 341 17.7192
93  0.988528  34.595102 3039  1517  12.575666 3011  5.38  1049  12.544571 468 12.6192
1289  0.973065  35.180775 1831  1029  18.209999 1830  5.77  772 18.271999 257 18.123199
1285  0.9625  35.289787 2022  1025  17.532  1984  5.83  751 17.605715 274 17.428801
1287  0.960941  35.110348 1858  1055  18.207333 1857  5.74  787 18.236  268 18.1672
1299  0.94882 35.0821 1829  1087  18.267334 1839  5.73  809 18.284  278 18.243999
1307  0.948626  34.807077 2023  1244  17.558666 2058  5.6 898 17.531429 346 17.5968
158 0.941358  35.612887 1063  855 21.035334 1080  6.29  641 21.128572 214 20.9048
160 0.935267  35.56663  2394  1089  15.620334 2377  5.22  740 15.695429 349 15.5152
1300  0.928427  35.031128 1808  1124  18.435333 1808  5.76  833 18.452  291 18.412001
1297  0.916381  34.906047 1796  1237  18.771334 1809  5.65  902 18.795429 335 18.7376
1204  0.90109 36.57189  1994  672 16.603001 1996  6.55  464 16.780001 208 16.3552
1296  0.900276  34.965199 1746  1178  18.655001 1740  5.7 871 18.682858 307 18.615999
1305  0.889439  34.819514 1957  1269  17.725334 1948  5.56  915 17.688572 354 17.7768
1200  0.888359  36.818714 1745  683 17.819666 1740  6.84  443 18.069143 240 17.4704
1472  0.865494  35.088077 1831  1115  18.309999 1829  5.73  845 18.324572 270 18.2896
7 0.86325 35.828451 1647  957 19.914333 1647  6.26  710 20.032572 247 19.7488
89  0.85795 34.563789 2233  1614  16.690666 2217  5.66  1126  16.641714 488 16.759201
263 0.855127  38.991036 313 335 26.870667 314 7.77  165 26.854286 170 26.8936
1192  0.846576  37.172181 1135  801 21.637333 1138  7.5 475 21.825142 326 21.374399
1298  0.843997  34.836076 1717  1302  18.907333 1721  5.65  941 18.916571 361 18.8944
91  0.84131 34.698436 1940  1469  17.452333 1931  5.53  1040  17.402857 429 17.521601
1417  0.838046  39.684597 249 319 27.937  250 7.84  163 27.949142 156 27.92
1362  0.832104  35.286775 2024  982 17.384335 2024  5.97  725 17.413143 257 17.344
88  0.831776  34.446382 1547  1557  20.836666 1547  5.86  1048  20.818285 509 20.8624
1471  0.823531  35.076579 1850  1172  18.565001 1848  5.7 882 18.571428 290 18.556
1351  0.821809  35.453951 2113  1000  16.995001 2127  5.95  714 17.020571 286 16.9592
29  0.808344  36.212228 1223  700 21.695  1227  7.07  523 21.824572 177 21.513599
90  0.804796  34.50353  1631  1677  19.143667 1641  5.78  1147  19.115999 530 19.1824
75  0.800024  34.788853 1711  1449  19.349667 1706  5.57  1029  19.355429 420 19.3416
78  0.797612  34.745294 1704  1498  19.306999 1701  5.51  1056  19.310286 442 19.302401
24  0.795675  36.390208 1713  805 18.450666 1694  6.6 582 18.613714 223 18.222401
212 0.792902  39.378135 206 307 27.973667 206 7.83  158 27.976572 149 27.969601
102 0.788854  34.957046 1682  1302  19.333666 1685  5.72  953 19.354286 349 19.3048
145 0.787767  35.58807  1174  819 22.997667 1169  6.25  614 23.061714 205 22.908001
1353  0.786644  35.362312 2098  967 16.85 2100  6 694 16.857714 273 16.839199
101 0.784446  35.033356 1813  1198  18.775333 1822  5.7 893 18.778856 305 18.770401
79  0.77773 35.128668 1863  1105  18.064333 1882  5.74  842 18.087999 263 18.0312
98  0.774009  34.843754 1658  1369  19.366667 1647  5.66  989 19.382286 380 19.344801
76  0.769284  34.678128 1653  1519  19.725666 1653  5.5 1054  19.735428 465 19.712
1357  0.766921  35.189406 1968  1056  17.751333 1973  5.82  801 17.785143 255 17.704
99  0.764042  34.911637 1700  1329  19.169666 1703  5.63  968 19.184572 361 19.1488
147 0.75616 35.522995 2363  1212  15.74 2341  5.58  821 15.772  391 15.6952
65  0.75393 34.62573  1603  1555  19.976334 1593  5.63  1071  19.982857 484 19.967199
77  0.75325 34.730431 1666  1482  19.483999 1688  5.52  1040  19.489714 442 19.476
96  0.747463  34.541476 1629  1576  20.309668 1653  6.04  1059  20.288572 517 20.339201
94  0.742884  34.442537 1422  1491  21.428667 1429  5.99  990 21.412571 501 21.4512
8 0.738047  35.69597  1098  777 23.158667 1100  6.71  580 23.243999 197 23.0392
1469  0.728739  35.080418 1844  1173  18.292  1838  5.7 881 18.302856 292 18.2768
1361  0.72298 35.244605 2011  1014  17.559334 2017  5.89  758 17.581142 256 17.528801
95  0.719122  34.4879 1458  1551  20.896667 1491  5.99  1036  20.875999 515 20.9256
97  0.709669  34.858766 1650  1404  19.482  1665  5.67  1013  19.490858 391 19.469601
64  0.708948  34.569737 1598  1582  20.115  1606  5.78  1070  20.097713 512 20.1392
87  0.705412  35.016949 1827  1275  18.274334 1848  5.74  953 18.278286 322 18.268801
109 0.700843  34.789815 1667  1559  19.652  1667  5.48  1107  19.66 452 19.6408
11  0.696681  35.952801 1032  711 22.686666 1020  6.48  529 22.796572 182 22.532801
105 0.68723 34.730809 1563  1570  20.064667 1558  5.88  1100  20.066856 470 20.0616
80  0.683287  35.112166 1918  1135  17.908667 1918  5.76  854 17.917143 281 17.896799
1466  0.681388  34.940065 1683  1386  19.277666 1695  5.67  1018  19.290857 368 19.259199
103 0.665393  34.688915 1508  1629  20.601667 1507  5.44  1127  20.585144 502 20.6248
137 0.660904  34.308194 1188  1504  22.403999 1192  5.86  982 22.368572 522 22.4536
63  0.658726  34.631207 1529  1628  20.497999 1544  5.58  1115  20.477715 513 20.5264
258 0.654987  37.881504 773 476 24.142334 779 7.82  223 24.205143 253 24.054399
71  0.646808  34.522775 1517  1649  20.814667 1523  5.89  1102  20.785143 547 20.856001
9 0.645556  35.763873 1978  1245  18.563  1998  5.96  901 18.646856 344 18.445601
86  0.645328  34.986366 1837  1372  18.73 1844  5.67  1015  18.730286 357 18.729601
60  0.643873  34.470364 1427  1598  21.215  1431  5.9 1058  21.188572 540 21.252001
108 0.642131  34.797201 1581  1610  19.926666 1579  5.6 1154  19.925714 456 19.928001
1354  0.63819 35.391617 2252  1021  16.473667 2217  5.87  732 16.450285 289 16.506401
148 0.632394  35.560163 1150  894 22.668333 1137  6.54  659 22.730858 235 22.580801
136 0.628993  34.297727 1160  1504  22.403999 1158  5.81  982 22.368572 522 22.4536
66  0.626544  34.578331 1519  1660  20.42 1514  5.84  1119  20.394285 541 20.455999
1358  0.626029  35.295648 2090  1000  17.116667 2084  5.72  734 17.106857 266 17.1304
84  0.621695  34.907693 1692  1492  19.245333 1709  5.61  1081  19.250286 411 19.2384
104 0.618636  34.732705 1466  1664  20.541  1457  5.62  1163  20.513144 501 20.58
303 0.613916  34.849398 1606  1590  19.894667 1606  5.63  1146  19.889713 444 19.9016
146 0.611583  35.491189 2348  1195  15.852  2355  5.75  841 15.868571 354 15.8288
138 0.607768  34.286404 1150  1513  22.533333 1153  5.84  979 22.491428 534 22.592001
62  0.605578  34.485597 1357  1620  21.607666 1376  5.8 1073  21.568001 547 21.6632
59  0.604437  34.406374 1305  1582  21.952667 1298  5.77  1039  21.914286 543 22.006399
1366  0.602591  35.234496 2032  1053  17.531666 2039  5.72  781 17.518858 272 17.549601
1364  0.601195  35.169587 1980  1083  17.777332 1979  5.73  806 17.780001 277 17.7736
1368  0.59148 35.065671 1824  1258  18.246666 1839  5.76  937 18.257715 321 18.231199
1367  0.590546  34.964094 1726  1431  19.047667 1729  5.71  1052  19.069714 379 19.0168
1415  0.586295  40.847106 84  381 28.782667 85  7.5 199 28.775999 182 28.792
141 0.586193  34.219111 1161  1506  22.555334 1158  5.87  968 22.512571 538 22.6152
67  0.58472 34.661729 1462  1670  20.650333 1458  5.55  1142  20.616571 528 20.697599
626 0.578813  36.683321 1829  672 17.655333 1826  6.75  456 17.787428 216 17.4704
68  0.576699  34.604961 1462  1675  20.885666 1474  5.54  1128  20.834286 547 20.9576
107 0.571716  34.749511 1483  1688  20.535667 1505  5.52  1176  20.491428 512 20.597601
1355  0.565682  35.431985 2287  1105  16.041666 2288  5.97  793 16.045143 312 16.0368
143 0.55882 34.184827 1160  1571  22.439667 1172  5.92  1000  22.390858 571 22.507999
15  0.557308  36.185942 1210  747 22.069  1206  6.41  540 22.189142 207 21.900801
131 0.547072  34.361523 1239  1604  22.062668 1243  5.65  1046  22.015429 558 22.128801
72  0.546447  34.533731 1413  1606  21.4  1419  5.7 1062  21.349714 544 21.4704
1352  0.545695  35.288553 2159  1046  17.185667 2158  5.63  778 17.153713 268 17.2304
140 0.537817  34.310048 1226  1636  22.126667 1226  5.59  1063  22.073715 573 22.2008
313 0.533697  34.846345 1534  1733  20.035334 1543  5.7 1240  20.001715 493 20.082399
211 0.533628  38.957914 376 353 26.426332 380 7.8 159 26.401714 194 26.4608
139 0.533599  34.252205 1242  1655  22.1  1257  5.76  1066  22.045715 589 22.176001
631 0.532067  36.347608 1929  835 17.339333 1942  6.13  593 17.460571 242 17.1696
302 0.529906  34.766909 1477  1750  20.547667 1481  5.49  1232  20.494858 518 20.621599
106 0.527177  34.708662 1430  1715  20.731667 1454  5.48  1192  20.669714 523 20.818399
61  0.526739  34.478981 1365  1636  21.524334 1363  5.61  1080  21.465143 556 21.607201
144 0.521721  34.152986 1172  1599  22.450333 1169  5.71  1013  22.4  586 22.5208
56  0.521323  34.423367 1289  1635  21.786667 1284  5.55  1078  21.727428 557 21.8696
1070  0.518642  34.937264 2064  1415  17.519333 2083  5.52  1017  17.498858 398 17.548
1342  0.51768 35.238434 2040  1103  17.680666 2036  5.71  816 17.648571 287 17.725599
779 0.515565  38.060337 1211  942 22.136333 1214  6.87  425 22.165144 517 22.096001
1340  0.512676  35.318048 2183  1076  17.106333 2185  5.68  798 17.066856 278 17.1616
1075  0.507383  35.081023 1923  1267  18.105333 1916  5.7 924 18.117714 343 18.087999
3 0.502681  35.689749 1257  955 21.721333 1339  6.36  690 21.789143 265 21.6264
1073  0.49788 35.021266 1837  1342  18.082001 1849  5.71  967 18.094286 375 18.0648
2 0.497822  35.805047 1963  1095  19.328667 1978  5.72  789 19.391428 306 19.240801
782 0.491646  37.95464  1089  878 22.643  1108  7.31  398 22.680573 480 22.590399
130 0.490854  34.367657 1228  1677  22.085333 1240  5.59  1100  22.028572 577 22.164801
261 0.486316  38.501279 539 425 25.065666 542 7.49  188 25.050858 237 25.086399
58  0.480811  34.420216 1254  1688  21.891666 1253  5.68  1121  21.827999 567 21.980801
57  0.477815  34.522557 1388  1677  21.397999 1394  5.62  1117  21.323429 560 21.502399
1348  0.476748  35.282305 2131  1154  17.333666 2130  5.63  860 17.293142 294 17.3904
1343  0.476715  35.255636 2114  1154  17.333666 2111  5.78  860 17.293142 294 17.3904
153 0.466013  35.603813 1285  966 22.577999 1311  5.94  706 22.641142 260 22.489599
4 0.463896  35.747951 1994  1160  19.396666 2023  6.17  839 19.429714 321 19.350399
132 0.462664  34.247625 1202  1693  22.127333 1206  5.57  1082  22.072001 611 22.2048
151 0.461669  35.512925 2531  1307  14.638  2513  5.46  898 14.660571 409 14.6064
314 0.458119  34.793528 1630  1899  20.154667 1555  5.53  1349  20.084572 550 20.2528
1413  0.638919  40.379055 124 333 28.530001 124 7.66  166 28.538286 167 28.5184
780 0.451979  37.881893 1142  1024  22.284666 1125  7.38  465 22.350857 559 22.191999
125 0.450439  34.120521 1214  1660  22.144001 1218  5.71  1027  22.102858 633 22.201599
330 0.444158  34.70447  1459  1789  20.812666 1459  5.56  1230  20.721714 559 20.940001
1074  0.442529  34.973353 1993  1434  17.593334 1981  5.53  1024  17.567429 410 17.629601
321 0.437701  34.411882 1255  1738  21.965  1255  5.6 1156  21.898857 582 22.0576
311 0.437217  34.885849 1585  1789  19.709999 1594  5.59  1275  19.644571 514 19.8016
1072  0.434309  35.062904 1901  1321  18.013332 1910  5.66  946 18.026857 375 17.9944
783 0.434179  37.822693 1108  816 22.883333 1102  7.25  370 22.970285 446 22.7616
1071  0.430684  35.138162 1907  1263  18.032667 1908  5.66  910 18.038857 353 18.024
129 0.42708 34.297065 1217  1722  22.164  1213  5.6 1126  22.104  596 22.247999
255 0.426487  37.467366 1194  809 22.174999 1191  7.06  387 22.316  422 21.9776
317 0.570418  34.566034 1416  1645  21.116001 1430  5.71  1097  21.064571 548 21.188
318 0.424934  34.509191 1355  1745  21.510668 1339  5.59  1172  21.429144 573 21.6248
128 0.423537  34.105988 1197  1660  22.144001 1200  5.47  1027  22.102858 633 22.201599
207 0.422723  39.498485 205 323 27.993334 206 8.23  152 28.002285 171 27.980799
316 0.418352  34.752844 1510  1876  20.364666 1501  5.55  1319  20.281713 557 20.480801
126 0.418317  34.214228 1206  1717  22.193333 1206  5.53  1100  22.137714 617 22.2712
13  0.417437  35.913944 1294  793 22.876667 1278  6.31  570 22.973143 223 22.7416
124 0.413463  34.152164 1206  1641  22.246666 1201  5.59  1020  22.202858 621 22.308001
1341  0.405202  35.437536 2299  1175  16.000999 2301  5.77  856 15.979428 319 16.0312
624 0.402545  36.997741 1693  800 18.375999 1690  7.1 498 18.487999 302 18.2192
210 0.398369  39.159973 286 325 27.028999 287 8.18  141 27.026285 184 27.032801
778 0.397323  37.783766 1154  882 22.659  1160  6.89  399 22.760571 483 22.5168
312 0.393498  34.881285 1574  1814  19.785  1568  5.47  1279  19.707428 535 19.8936
1345  0.391084  35.255391 2090  1227  17.173332 2100  5.64  906 17.149143 321 17.207199
5 0.383304  35.731322 1393  994 21.566668 1378  6.44  709 21.604572 285 21.513599
320 0.381354  34.468555 1312  1790  21.684  1327  5.57  1210  21.600573 580 21.8008
315 0.37995 34.806062 1579  1927  19.999001 1583  5.46  1357  19.910856 570 20.1224
117 0.378216  34.381403 1270  1813  21.937  1268  5.5 1216  21.866858 597 22.0352
1462  0.3776  38.258948 663 514 24.124332 660 7.37  228 24.093714 286 24.1672
1347  0.376477  35.370191 2204  1119  16.739666 2216  5.64  821 16.724571 298 16.760799
260 0.363139  37.595182 1099  726 23.348  1097  7.17  334 23.494858 392 23.142401
114 0.362121  34.304939 1253  1832  21.991667 1247  5.49  1212  21.925714 620 22.084
777 0.361912  37.776994 1369  1082  21.943333 1344  6.61  477 22.032  605 21.819201
149 0.358779  35.534415 2563  1332  14.510333 2593  5.56  930 14.497143 402 14.5288
800 0.358487  37.739954 1114  833 22.769667 1094  7.14  369 22.870285 464 22.628799
319 0.358365  34.408796 1303  1856  21.828667 1301  5.48  1249  21.756001 607 21.930401
332 0.357214  34.730419 1491  1888  20.431999 1501  5.47  1307  20.305143 581 20.6096
127 0.356815  34.164495 1186  1621  22.205999 1196  5.63  1009  22.165142 612 22.263201
327 0.354958  34.523128 1324  1784  21.679001 1325  5.53  1211  21.583429 573 21.812799
336 0.35245 34.923681 1578  1753  19.008999 1577  5.69  1223  18.926857 530 19.123999
116 0.352016  34.281917 1240  1802  21.959333 1247  5.59  1174  21.902285 628 22.0392
115 0.35013 34.231709 1211  1740  22.073334 1229  5.57  1114  22.022858 626 22.144001
118 0.348119  34.352498 1304  1859  21.907667 1301  5.53  1245  21.834286 614 22.010401
322 0.346573  34.570355 1365  1782  21.503666 1366  5.52  1211  21.406286 571 21.639999
806 0.341166  37.614052 1112  726 23.348  1116  7.43  334 23.494858 392 23.142401
1076  0.337928  34.98834  2061  1556  17.291  2084  5.22  1099  17.218287 457 17.392799
803 0.336606  37.681439 1099  764 23.093  1098  7.25  338 23.213142 426 22.924801
326 0.334482  34.464294 1304  1803  21.812  1288  5.52  1223  21.725143 580 21.933599
1344  0.333234  35.277402 2163  1250  16.852333 2170  5.64  912 16.834286 338 16.8776
781 0.332568  38.075157 948 871 22.244667 929 6.65  405 22.178858 466 22.3368
333 0.329813  34.680417 1423  1847  20.875334 1415  5.52  1269  20.741714 578 21.062401
305 0.320731  34.734352 1511  1902  20.460667 1499  5.49  1310  20.317715 592 20.660801
122 0.318765  34.110715 1212  1503  22.178333 1195  5.88  922 22.136572 581 22.236799
1062  0.308558  35.057663 1921  1491  17.902666 1922  5.54  1048  17.879429 443 17.9352
119 0.302509  34.212642 1281  1786  21.850666 1290  5.74  1151  21.798286 635 21.924
308 0.296385  34.747316 1512  1902  20.460667 1511  5.6 1310  20.317715 592 20.660801
307 0.296041  34.779543 1527  1951  20.066999 1525  5.45  1345  19.92 606 20.2728
623 0.295145  37.287351 1890  844 17.271334 1882  6.22  447 17.341143 397 17.173599
209 0.288306  39.672  182 320 28.274334 183 7.78  148 28.296  172 28.243999
154 0.28649 35.676155 1395  1039  20.732666 1426  6.45  724 20.776001 315 20.672001
632 0.282975  36.509265 1876  716 17.570999 1880  6.58  476 17.685715 240 17.4104
123 0.278871  34.108422 1225  1484  22.145  1230  5.96  916 22.098286 568 22.2104
6 0.278217  35.745318 1574  1079  20.299334 1530  6.58  755 20.338285 324 20.244799
14  0.277021  36.235277 2120  925 15.955334 2095  5.89  639 16.059999 286 15.8088
335 0.275121  34.905853 1611  1871  19.603666 1616  5.23  1281  19.489143 590 19.764
304 0.271785  34.674706 1424  1855  20.807333 1407  5.59  1267  20.660572 588 21.0128
1064  0.270877  35.139068 1988  1419  17.666666 2001  5.53  996 17.639429 423 17.7048
325 0.270206  34.424317 1257  1829  21.807333 1255  5.63  1231  21.709715 598 21.944
339 0.265019  34.811784 1525  1928  19.990667 1530  5.54  1322  19.838285 606 20.204
1229  0.264176  34.236705 1248  1731  21.921999 1233  5.71  1112  21.864571 619 22.002399
150 0.264023  35.565372 2496  1259  14.765333 2476  5.42  886 14.770286 373 14.7584
309 0.263816  34.744913 1504  1911  20.397333 1498  5.5 1307  20.240572 604 20.6168
1350  0.25896 35.328851 2202  1189  16.818333 2203  5.57  859 16.810286 330 16.829599
1228  0.254652  34.307303 1222  1814  22.014334 1220  5.71  1197  21.942286 617 22.1152
289 0.251321  34.503611 1350  1806  21.635334 1349  5.48  1224  21.521143 582 21.7952
625 0.244355  36.837683 1760  749 17.306  1762  6.76  480 17.430857 269 17.131199
21  0.244236  35.975431 1252  824 21.735001 1252  6.89  573 21.814857 251 21.623199
292 0.243966  34.573104 1400  1841  21.226334 1384  5.5 1247  21.099428 594 21.403999
788 0.242886  37.945069 1713  2488  18.852667 1729  5.44  1263  18.805714 1225  18.9184
630 0.23851 36.410638 2019  766 15.996  2020  6.21  515 16.139999 251 15.7944
1061  0.236988  35.081636 1922  1576  17.927  1923  5.5 1088  17.883429 488 17.988001
193 0.231467  40.823223 92  358 28.450333 94  7.54  185 28.436001 173 28.4704
306 0.230443  34.624542 1437  1841  21.02 1459  5.34  1249  20.882286 592 21.212801
296 0.229832  34.674424 1417  1831  20.790001 1414  5.44  1245  20.636  586 21.0056
334 0.227444  34.816587 1600  1927  19.959999 1601  5.35  1309  19.812571 618 20.166399
338 0.225756  34.73924  1504  1892  20.427668 1508  5.36  1286  20.267429 606 20.652
787 0.223009  37.925793 1720  2488  18.852667 1711  5.44  1263  18.805714 1225  18.9184
328 0.221869  34.435274 1328  1834  21.733667 1332  5.41  1228  21.632572 606 21.8752
1339  0.220388  35.480077 2469  1239  14.995667 2477  5.53  900 15.007428 339 14.9792
807 0.219885  37.646046 1377  1113  21.140333 1369  6.72  465 21.182858 648 21.080801
633 0.218392  36.618939 1877  711 17.5  1888  6.91  467 17.620571 244 17.3312
1233  0.217361  34.360381 1271  1778  22.049334 1266  5.52  1173  21.965143 605 22.1672
337 0.214851  34.767654 1583  1909  20.170334 1584  5.39  1296  20.006285 613 20.4
1069  0.212887  35.217847 2013  1296  17.626667 2027  5.59  900 17.621714 396 17.6336
1231  0.208194  34.145723 1231  1423  22.192667 1223  5.87  894 22.132572 529 22.2768
290 0.207969  34.573026 1369  1851  21.181  1395  5.25  1247  21.052572 604 21.3608
152 0.206327  35.56955  2567  1243  14.496333 2556  5.54  885 14.514857 358 14.4704
785 0.201826  38.014528 925 856 22.311666 918 5.98  398 22.182858 458 22.492001
1067  0.200578  34.957243 1671  1922  19.455  1668  5.63  1309  19.36743  613 19.5776
805 0.200213  37.73053  1385  1290  20.691666 1348  6.68  538 20.672571 752 20.718399
1230  0.198324  34.207504 1225  1458  22.247334 1219  5.59  920 22.184  538 22.336
1234  0.197375  34.285266 1215  1606  22.174  1227  5.75  1033  22.095428 573 22.284
627 0.191674  37.119682 2152  723 15.790333 2133  6.1 442 15.897714 281 15.64
188 0.191567  39.982303 154 322 28.417334 157 7.86  150 28.430857 172 28.398399
294 0.188898  34.68787  1510  1858  20.710667 1510  5.27  1257  20.558287 601 20.924
1063  0.188715  35.018047 1864  1703  18.193333 1849  5.43  1161  18.133715 542 18.2768
801 0.178856  37.856492 1890  2241  17.798332 1881  5.39  1129  17.714285 1112  17.916
291 0.174028  34.455059 1375  1832  21.681999 1377  5.39  1221  21.574286 611 21.8328
1232  0.173847  34.401313 1293  1789  21.893  1291  5.41  1184  21.794287 605 22.0312
300 0.170531  34.627066 1472  1864  20.756001 1499  5.28  1259  20.614286 605 20.954399
1068  0.169036  35.089992 1957  1536  17.611334 1944  5.45  1052  17.565714 484 17.6752
121 0.168103  34.053117 1230  1250  22.171667 1225  6.23  773 22.104  477 22.266399
295 0.167431  34.765121 1506  1905  20.254  1493  5.33  1286  20.094856 619 20.476799
192 0.167128  40.238004 128 356 28.699333 128 7.83  183 28.700001 173 28.698401
1349  0.162325  35.408308 2452  1275  14.835333 2462  5.47  923 14.808  352 14.8736
1377  0.159924  34.887929 1624  1962  19.389334 1638  5.46  1329  19.296  633 19.52
1375  0.152618  34.831157 1561  1882  20.088333 1537  5.33  1262  19.946285 620 20.287201
183 0.150237  39.222729 324 323 26.938  322 7.47  127 26.933714 196 26.944
784 0.146803  37.932191 1298  1732  20.605333 1295  5.61  835 20.502285 897 20.749599
768 0.146329  37.388874 2362  1005  15.574667 2351  5.87  531 15.643429 474 15.4784
297 0.146108  34.709009 1531  1864  20.513334 1540  5.27  1248  20.362286 616 20.7248
22  0.145153  36.056199 1388  882 20.877333 1385  7.25  607 20.954287 275 20.7696
1384  0.139304  34.795058 1550  1882  20.088333 1566  5.41  1262  19.946285 620 20.287201
298 0.139158  34.560278 1483  1856  21.093332 1488  5.34  1239  20.961714 617 21.277599
184 0.136016  38.822428 387 368 25.855667 391 7.29  143 25.815428 225 25.912001
786 0.132949  38.00649  871 777 22.676666 860 6.14  365 22.530857 412 22.8808
301 0.131464  34.504564 1420  1857  21.225334 1416  5.55  1232  21.1  625 21.400801
1388  0.129513  34.731171 1575  1864  20.513334 1567  5.3 1248  20.362286 616 20.7248
1077  0.12881 35.251628 2026  1414  17.341667 2023  5.53  977 17.322857 437 17.368
1066  0.128623  34.964016 1835  1832  18.585333 1818  5.5 1239  18.509714 593 18.6912
766 0.126458  37.523475 2140  1303  17.432667 2120  6.13  615 17.463429 688 17.389601
111 0.125833  34.051218 1147  1147  22.387667 1146  6.47  712 22.310858 435 22.495199
629 0.120753  36.350425 2299  934 14.066667 2325  5.59  631 14.204572 303 13.8736
809 0.119821  37.74612  1336  1418  20.459667 1356  5.95  630 20.341143 788 20.625601
775 0.119083  38.165871 603 561 23.577333 600 6.61  252 23.455999 309 23.7472
1210  0.113462  34.169953 1205  1280  22.216333 1205  6.15  808 22.130857 472 22.335999
1219  0.112656  34.421043 1345  1848  21.378666 1336  5.49  1214  21.256001 634 21.5504
1079  0.11013 35.159079 2030  1524  17.359667 2060  5.38  1022  17.307428 502 17.4328
1385  0.109915  34.707706 1562  1872  20.548334 1561  5.37  1239  20.401142 633 20.7544
1055  0.109729  34.892805 1771  1970  19.132999 1769  5.49  1324  19.043428 646 19.2584
1054  0.109035  36.258293 1793  1004  16.493999 1791  6.36  709 16.613714 295 16.326401
17  0.107047  35.698269 2167  1153  15.961333 2166  5.69  824 15.930285 329 16.004799
1376  0.102024  34.83781  1702  1973  19.503  1689  5.43  1320  19.393715 653 19.656
1389  0.101352  34.795574 1629  1958  19.748001 1635  5.4 1304  19.621714 654 19.924801
1222  0.099432  34.525458 1449  1848  21.159666 1451  5.48  1215  21.025143 633 21.348
804 0.098777  37.921967 900 955 22.093  898 5.87  458 21.933714 497 22.316
1387  0.098002  34.765758 1628  1925  19.982334 1629  5.38  1275  19.838285 650 20.184
331 0.404727  34.622875 1356  1724  21.523666 1355  5.58  1170  21.431429 554 21.6528
1386  0.097318  34.724679 1563  1888  20.235666 1546  5.43  1246  20.087999 642 20.4424
1370  0.09664 34.653944 1494  1857  20.789  1500  5.46  1232  20.649143 625 20.9848
1206  0.09613 34.317795 1295  1628  21.976999 1310  5.72  1055  21.880571 573 22.112
1 0.094648  35.589239 2509  1218  14.452666 2533  5.43  877 14.458858 341 14.444
23  0.090284  35.889899 1588  987 19.796333 1590  6.59  669 19.858286 318 19.7096
793 0.084631  37.673855 1410  1404  19.929667 1440  5.6 609 19.816572 795 20.087999
1369  0.083571  34.611727 1517  1833  20.908667 1529  5.55  1212  20.769142 621 21.104
802 0.078918  37.863673 1184  1287  21.335333 1128  5.86  602 21.190857 685 21.5376
1205  0.078759  34.238859 1241  1288  22.212666 1253  5.95  815 22.122286 473 22.339199
1078  0.074507  35.355137 2253  1398  16.142666 2266  5.19  988 16.106285 410 16.1936
18  0.07344 35.793942 1854  1042  18.691334 1839  6.19  700 18.702286 342 18.676001
1371  0.072929  34.57565  1470  1823  20.963667 1490  5.45  1188  20.814285 635 21.1728
791 0.071182  37.619808 1797  1736  17.515333 1794  5.49  814 17.349144 922 17.747999
1217  0.069442  34.471837 1343  1787  21.455999 1352  5.61  1169  21.313143 618 21.656
185 0.06846 38.96044  290 313 26.950001 289 7.37  116 26.916  197 26.997601
1209  0.068449  34.094845 1146  1002  22.314001 1147  6.03  628 22.217714 374 22.448799
329 0.408328  34.682056 1509  1843  20.691668 1511  5.48  1272  20.585714 571 20.84
1391  0.064036  34.696322 1569  1884  20.411667 1577  5.45  1229  20.258858 655 20.625601
1050  0.061991  36.153967 1510  985 19.470667 1512  0 668 19.58 317 19.3176
1149  0.060048  36.463  2204  813 15.321667 2224  6.21  537 15.481143 276 15.0984
789 0.058026  37.640345 1694  1747  18.561333 1708  5.51  790 18.408571 957 18.7752
1372  0.054915  34.817814 1596  1941  19.819  1599  5.46  1281  19.688  660 20.002399
1383  0.053372  34.64081  1508  1852  20.660334 1505  5.45  1211  20.507999 641 20.8736
1373  0.05306 34.761912 1644  1936  19.878  1683  5.34  1271  19.737715 665 20.0744
1082  0.050493  35.169891 1863  1550  18.458  1825  5.48  1053  18.387428 497 18.556801
808 0.048967  37.81258  1110  1294  21.282667 1108  5.95  596 21.142286 698 21.4792
1207  0.04691 34.280333 1280  1478  21.973  1276  5.97  946 21.874857 532 22.110401
1390  0.044766  34.710592 1637  1941  20.062332 1643  5.46  1269  19.916571 672 20.266399
189 0.042628  40.301155 131 359 28.589001 128 7.68  186 28.570858 173 28.614401
792 0.041027  37.744476 1192  1370  20.855  1154  5.93  631 20.686285 739 21.0912
790 0.034962  37.669352 1469  1551  19.811333 1474  5.48  713 19.640572 838 20.0504
1381  0.033567  34.597348 1495  1840  20.576  1472  5.43  1188  20.416571 652 20.7992
112 0.032798  33.999426 1140  944 22.411333 1142  5.55  584 22.330286 360 22.524799
1058  0.031226  34.96852  1822  1905  18.590668 1840  5.54  1277  18.494858 628 18.7248
1057  0.029281  34.906928 1715  1929  19.360001 1732  5.4 1281  19.250286 648 19.513599
1378  0.023021  34.781856 1469  1727  20.684999 1467  5.48  1128  20.522858 599 20.912001
1392  0.022746  34.666086 1627  1879  20.380333 1607  5.4 1210  20.220572 669 20.604
770 0.021397  37.167469 2140  895 14.844334 2125  5.68  530 14.966857 365 14.6728
1374  0.021087  34.743343 1524  1838  20.458666 1498  5.48  1196  20.299999 642 20.680799
1379  0.019544  34.625445 1587  1879  20.380333 1563  5.42  1210  20.220572 669 20.604
1382  0.019404  34.56907  1455  1783  20.947334 1474  5.48  1151  20.785713 632 21.173601
20  0.017711  35.724272 2210  1074  16.541334 2213  5.91  751 16.544571 323 16.5368
621 0.015873  37.034401 1880  769 16.389  1883  6.94  455 16.534857 314 16.184801
619 0.013251  37.083464 1937  847 16.021999 1948  6.45  506 16.165714 341 15.8208
1060  0.011226  34.840806 1572  1888  19.802  1500  5.48  1243  19.676001 645 19.978399
1283  0.003916  38.06742  648 602 23.391001 656 6.8 269 23.243429 333 23.597601
1208  0.002037  34.284419 1285  1355  22.037001 1308  6.04  863 21.931429 492 22.184801
1393  0.00135 34.685548 1545  1907  20.224667 1588  5.62  1233  20.066856 674 20.445601
1148  0.000122  36.442936 2345  920 14.451  2318  5.73  627 14.606857 293 14.2328
609 -4.586795 39.168191 31  1126  26.407333 29  6.17  769 26.221714 357 26.6672
606 -4.470686 39.213493 81  1162  25.894001 82  5.94  802 25.724571 360 26.131201
617 -4.464953 39.43543  31  1415  26.303333 34  5.99  1054  26.154858 361 26.5112
616 -4.381391 39.489341 34  1331  26.173334 42  5.95  983 26.028  348 26.376801
618 -4.311855 39.55559  26  1150  26.168478 27  6.42  824 26.021738 326 26.373913
615 -4.285945 39.523102 35  1192  25.929333 35  5.94  841 25.780001 351 26.138401
607 -4.284688 38.892577 405 724 23.798  403 6.44  399 23.628  325 24.035999
610 -4.28217  39.400464 269 1145  23.959999 295 5.46  747 23.823429 398 24.151199
611 -4.269154 39.278721 174 1032  24.834  182 5.84  672 24.667999 360 25.066401
612 -4.227053 39.570744 30  1154  25.970667 31  6.33  808 25.823429 346 26.1768
604 -4.216163 39.194417 211 895 24.688334 220 5.91  554 24.505142 341 24.944799
613 -4.183839 39.501824 177 1181  25.648666 172 5.81  798 25.505142 383 25.8496
869 -4.107888 39.643679 16  1033  26.18507  17  6.62  699 26.046429 334 26.379166
870 -4.097912 39.659184 19  1033  26.18507  21  6.61  699 26.046429 334 26.379166
867 -4.092805 39.644164 20  1033  26.18507  16  6.6 699 26.046429 334 26.379166
601 -4.090069 39.424907 166 1056  25.097668 199 6 665 24.953714 391 25.2992
866 -4.082693 39.654642 16  1080  26.179901 17  6.53  729 26.056303 351 26.352942
868 -4.080598 39.617635 51  1053  26.119444 31  6.24  715 25.979048 338 26.316
605 -4.064721 39.073577 300 697 24.119667 309 6.66  384 23.949142 313 24.3584
874 -4.05068  39.669735 21  1079  26.223888 23  6.69  725 26.111429 354 26.381332
871 -4.05038  39.660403 22  1080  26.179901 23  6.73  729 26.056303 351 26.352942
879 -4.049974 39.694316 20  1079  26.223888 20  6.52  725 26.111429 354 26.381332
878 -4.038752 39.690309 23  1152  26.18125  23  6.66  776 26.069643 376 26.3375
875 -4.037785 39.665111 26  1037  26.1875 27  6.42  697 26.058571 340 26.368
854 -4.037621 39.628456 36  1037  26.1875 19  6.37  697 26.058571 340 26.368
862 -4.03262  39.681415 22  1152  26.18125  0 6.59  776 26.069643 376 26.3375
852 -4.028557 39.624663 50  1063  25.998333 54  6.55  713 25.859428 350 26.192801
851 -4.027657 39.604783 59  1063  25.998333 60  6.25  713 25.859428 350 26.192801
876 -4.025214 39.693442 25  1152  26.18125  19  6.71  776 26.069643 376 26.3375
861 -4.019851 39.686254 28  1152  26.18125  28  6.65  776 26.069643 376 26.3375
858 -4.019633 39.584778 66  1063  25.998333 43  6.18  713 25.859428 350 26.192801
855 -4.019435 39.611499 60  1063  25.998333 59  6.35  713 25.859428 350 26.192801
853 -4.019033 39.624913 53  1063  25.998333 55  6.53  713 25.859428 350 26.192801
860 -4.018083 39.666901 29  1152  26.18125  17  6.36  776 26.069643 376 26.3375
877 -4.01372  39.70876  20  963 26.2225 12  6.51  641 26.107143 322 26.383999
857 -4.012248 39.63419  58  1037  26.1875 1 6.3 697 26.058571 340 26.368
1448  -3.999058 39.438833 170 905 25.285999 162 6.28  554 25.126858 351 25.508801
863 -3.993729 39.689292 48  1126  26.101334 47  6.3 755 25.991428 371 26.255199
856 -3.982082 39.591892 58  1181  26.139  29  6.12  792 26.001143 389 26.332001
865 -3.980356 39.731389 16  1078  26.140152 17  6.53  725 26.030519 353 26.293636
864 -3.977121 39.63659  5 1145  26.230667 3 6.29  771 26.105143 374 26.406399
859 -3.975862 39.703854 20  1126  26.101334 30  6.35  755 25.991428 371 26.255199
458 -3.940829 39.562486 173 1110  25.118668 193 6.02  707 24.988571 403 25.3008
444 -3.939219 39.743133 25  1118  26.071667 23  6.44  755 25.972  363 26.211201
457 -3.923629 39.611338 84  1156  25.755333 85  6 766 25.627428 390 25.934401
442 -3.89712  39.742205 42  1151  25.946667 44  6.24  778 25.854286 373 26.076
1246  -3.889333 38.707051 526 698 23.678667 523 6.61  363 23.491428 335 23.9408
603 -3.887124 39.41622  157 831 25.006001 159 6.5 485 24.858286 346 25.212799
456 -3.883554 39.660789 76  1172  25.640667 66  5.88  775 25.530857 397 25.794399
459 -3.882581 39.583873 164 1123  25.171  184 6.07  725 25.053715 398 25.335201
431 -3.830967 39.470628 200 876 24.866333 204 6.05  518 24.724571 358 25.0648
441 -3.829164 39.775534 64  1132  25.555  46  6 758 25.484571 374 25.653601
443 -3.812163 39.69973  113 1133  25.139999 119 5.89  733 25.063999 400 25.246401
602 -3.806081 39.090161 326 704 24.09 319 6.66  381 23.930857 323 24.312799
1236  -3.801993 38.365844 678 680 23.171667 683 6.94  355 22.882286 325 23.576799
600 -3.770301 39.287302 277 683 24.303667 279 6.62  364 24.157715 319 24.507999
430 -3.762592 39.445194 199 815 24.727667 199 6.39  465 24.585142 350 24.9272
1247  -3.741496 38.886007 417 707 24.145  411 6.92  370 23.993713 337 24.3568
440 -3.726762 39.735005 100 1120  25.302334 98  6.12  729 25.234858 391 25.396799
432 -3.713759 39.56627  286 1033  24.300667 281 6.09  621 24.190857 412 24.454401
436 -3.700209 39.825921 47  1112  25.979666 32  6.18  773 25.92057  339 26.062401
427 -3.626479 39.673571 160 1003  25.199667 162 6.26  629 25.125143 374 25.304001
437 -3.616449 39.867206 15  1010  26.009001 15  6.38  707 25.962856 303 26.073601
1237  -3.579633 38.446673 865 756 22.106667 861 6.51  389 21.864  367 22.4464
434 -3.568254 39.807262 97  1071  25.517  90  6.21  725 25.458286 346 25.599201
1243  -3.560981 37.942106 933 670 22.324333 954 6.93  388 21.958286 282 22.8368
438 -3.544996 39.880754 13  866 25.92157  16  6.44  604 25.883194 262 25.975294
425 -3.496218 39.355618 235 737 24.729334 235 6.58  383 24.618286 354 24.8848
426 -3.475673 39.684162 103 869 25.134333 97  6.74  526 25.048571 343 25.2544
1244  -3.463763 37.673383 724 609 23.437334 722 6.74  387 23.069143 222 23.952801
1239  -3.451832 38.365247 1103  1088  19.583334 1093  5.91  562 19.337715 526 19.9272
1245  -3.793567 39.626853 213 1082  24.742666 271 6 682 24.653143 400 24.868
435 -3.426186 39.931051 14  847 25.44239  13  6.53  591 25.403727 256 25.496521
1240  -3.421061 37.69401  726 580 23.372334 727 6.46  370 22.981142 210 23.92
1238  -3.407563 38.446664 836 865 21.954334 830 6.21  459 21.74 406 22.2544
1254  -3.382629 38.383819 1063  924 21.315001 1118  5.91  492 21.091429 432 21.628
1251  -3.36763  38.273995 1418  944 20.273333 1443  6.27  472 20.047428 472 20.5896
1248  -3.36639  38.490197 698 811 22.671667 694 6.33  421 22.473143 390 22.9496
1252  -3.359724 38.325265 1609  1015  19.337666 1597  5.92  490 19.102858 525 19.666399
1250  -3.358639 38.838622 421 830 24.632666 423 7.12  427 24.470285 403 24.860001
1242  -3.35834  37.70384  811 691 22.810667 805 7.18  448 22.379429 243 23.4144
428 -3.356174 39.707679 114 821 25.144667 105 6.52  477 25.055428 344 25.2696
433 -3.319122 40.001578 8 936 24.934334 15  6.37  677 24.881714 259 25.007999
439 -3.317671 40.048453 16  888 24.935606 17  6.52  657 24.86948  231 25.028181
1241  -3.279206 37.752455 898 742 22.437668 899 7.02  476 22.042858 266 22.9904
1249  -3.263237 38.460114 663 826 22.661333 710 6.44  409 22.497715 417 22.8904
450 -3.234326 40.052158 38  1064  24.681999 34  6.15  791 24.596571 273 24.8016
451 -3.229594 39.9029 72  866 24.827  74  5.67  559 24.760571 307 24.92
453 -3.222254 40.095249 34  1012  24.667999 28  6.13  772 24.573143 240 24.8008
452 -3.196538 39.987811 46  977 24.840334 24  6.52  675 24.773714 302 24.933599
446 -3.102418 39.861013 62  855 25.319  61  6.51  509 25.233715 346 25.4384
448 -3.077971 40.088001 34  1096  25.171333 41  6.19  811 25.064571 285 25.320801
283 -3.067244 37.773385 1030  746 21.945667 1032  7.02  422 21.603428 324 22.424801
1253  -3.033251 38.179515 689 779 21.816  710 6.2 391 21.564571 388 22.167999
447 -2.958679 40.079652 74  988 25.126667 75  6.39  681 25.032  307 25.259199
449 -2.946603 39.862806 125 836 25.151667 125 6.37  480 25.062286 356 25.2768
281 -2.851129 37.749111 1147  822 21.436333 1153  7.06  433 21.106285 389 21.898399
445 -2.814644 39.659718 185 748 25.450001 181 6.75  370 25.355429 378 25.582399
280 -2.807101 37.487295 1343  947 20.493668 1334  7.28  546 20.164572 401 20.954399
691 -2.762034 38.340645 603 805 24.096666 606 6.44  398 23.905144 407 24.3648
689 -2.66129  38.064769 886 597 22.9  884 6.57  248 22.652  349 23.2472
279 -2.572887 37.178742 1125  606 21.937334 1126  8.63  328 21.649714 278 22.34
1269  -2.568354 40.208351 3 939 26.876333 2 6.76  633 26.805143 306 26.976
1266  -2.557462 38.911792 275 797 25.769001 276 7.24  381 25.618286 416 25.98
692 -2.539771 37.921304 1039  635 22.084333 1039  6.06  266 21.857143 369 22.402399
1268  -2.496061 40.59702  14  1231  26.853666 17  5.94  936 26.797144 295 26.9328
575 -2.468756 38.470651 476 738 24.805334 477 6.78  335 24.629143 403 25.052
690 -2.441981 38.170817 706 629 23.982  709 6.2 274 23.762285 355 24.2896
267 -2.439986 36.803757 1399  614 20.937  1385  6.12  361 20.665142 253 21.3176
1267  -2.409782 39.427099 186 704 26.403999 186 7.51  330 26.280571 374 26.576799
637 -2.406811 40.745084 7 1201  27.186666 6 6.12  945 27.116001 256 27.285601
639 -2.376819 40.608914 20  1243  27.021667 18  5.99  949 26.966286 294 27.099199
695 -2.367924 37.960843 905 592 23.022333 891 6.39  239 22.812  353 23.316799
1264  -2.346257 40.20367  8 791 27.046667 10  6.77  479 26.955999 312 27.173599
698 -2.331979 37.873979 1004  601 22.417667 1004  6.57  239 22.217142 362 22.698401
642 -3.250092 40.118479 10  969 24.779667 11  6.47  737 24.691429 232 24.9032
694 -2.254858 38.01292  819 582 23.383333 817 6.19  234 23.179428 348 23.6688
643 -2.228243 40.347024 21  872 27.132666 21  6.43  571 27.045713 301 27.2544
696 -2.227546 37.816994 946 587 22.620001 940 6.52  235 22.428  352 22.8888
271 -2.213917 37.487754 1139  665 21.608334 1134  6.61  315 21.411428 350 21.883999
266 -2.209921 36.806829 1545  571 19.914667 1548  6.58  338 19.624571 233 20.320801
641 -2.13491  40.540003 31  957 27.049667 32  5.67  681 26.967428 276 27.164801
635 -2.095792 41.081054 6 882 27.222334 7 6.36  719 27.15943  163 27.3104
577 -2.064931 38.225885 726 601 23.748333 740 6.11  235 23.554857 366 24.019199
697 -2.058597 37.639662 1040  675 22.048  1035  6.21  304 21.858858 371 22.312799
638 -2.032335 40.754691 22  940 27.257999 22  6.44  726 27.178858 214 27.368801
1265  -2.030287 40.036849 36  661 27.282  36  7.37  367 27.187429 294 27.4144
693 -2.030254 37.502757 1200  747 21.147667 1186  5.98  360 20.942286 387 21.4352
285 -2.029993 36.536898 1315  510 21.221001 1316  7.03  314 20.940001 196 21.614401
703 -2.025726 37.881111 873 582 23.177334 884 6.52  232 22.987999 350 23.4424
268 -2.022088 36.752377 1718  676 18.907  1732  6.59  408 18.645144 268 19.2736
578 -2.004888 38.366241 604 617 24.201334 598 6.45  243 23.997143 374 24.4872
702 -1.994449 37.743249 975 655 22.323334 984 6.4 282 22.133142 373 22.5896
699 -1.972286 37.338694 1288  660 20.892334 1295  6.16  328 20.673714 332 21.198401
269 -1.959919 37.150731 1491  537 19.841667 1466  6.45  296 19.645144 241 20.1168
264 -1.925269 36.920232 1771  568 18.819666 1739  6.52  333 18.604  235 19.121599
707 -1.916711 37.540645 1397  769 21.259333 1202  5.89  376 21.044571 393 21.559999
287 -1.913579 36.249769 605 355 25.051332 605 7.43  203 24.782858 152 25.4272
1105  -1.8779 35.822365 1953  865 18.258333 1953  6.34  566 17.948  299 18.692801
634 -1.873413 40.897755 24  815 27.212334 25  6.47  628 27.158285 187 27.288
704 -1.855001 37.791963 1039  657 22.554001 1032  6.09  272 22.368  385 22.8144
701 -1.850518 37.330275 1489  634 19.269333 1479  5.73  322 19.051428 312 19.5744
700 -1.835158 37.219174 1696  584 19.199667 1688  6.1 313 18.984571 271 19.500801
580 -1.816908 38.202729 898 547 23.537666 897 6.1 200 23.360001 347 23.7864
685 -1.813736 37.4436 1544  764 19.219667 1549  5.77  372 19  392 19.527201
636 -1.807138 41.352532 37  780 26.869667 43  6.22  617 26.834858 163 26.9184
708 -1.795465 37.601618 1139  759 21.238667 1135  5.83  346 21.032572 413 21.527201
687 -1.784211 37.367038 1803  816 18.135666 1877  5.7 404 17.921715 412 18.4352
688 -1.76938  37.508153 1190  743 20.953667 1219  5.83  349 20.732571 394 21.263201
570 -1.761364 37.928233 996 638 22.790333 995 5.99  258 22.606857 380 23.047199
576 -1.749522 38.086488 834 587 23.348  837 6.33  224 23.174286 363 23.5912
579 -1.741843 38.675425 414 642 25.606333 417 6.55  245 25.449715 397 25.8256
205 -1.734343 40.289301 85  598 27.276333 85  7.13  354 27.208  244 27.372
686 -1.731466 37.382448 1556  693 19.794666 1521  5.69  334 19.583429 359 20.090401
1261  -1.708918 39.970874 58  547 27.359667 59  7.57  286 27.266857 261 27.489599
653 -1.689198 37.303703 1598  681 19.010334 1606  6.14  343 18.794857 338 19.312
270 -1.67712  36.856714 1636  570 19.521999 1635  6.87  343 19.312  227 19.816
1113  -1.67585  35.620763 2006  841 17.812666 2015  6.26  518 17.617144 323 18.086399
711 -1.674518 37.492035 1603  953 18.547667 1536  5.91  448 18.316572 505 18.871201
652 -1.653809 37.121717 1794  559 18.883667 1792  6.43  314 18.680571 245 19.167999
712 -1.645505 37.436233 1916  1077  17.987  1789  5.7 515 17.755428 562 18.311201
204 -1.593008 40.56054  57  630 27.444666 58  7.05  419 27.369715 211 27.549599
571 -1.592674 37.976293 942 691 22.836334 941 6.09  278 22.645144 413 23.104
568 -1.59057  38.378051 527 633 25.144667 531 6.55  234 24.984571 399 25.368799
713 -1.581361 37.405257 1353  692 20.453667 1350  6.04  338 20.250286 354 20.7384
1262  -1.551564 40.049091 57  483 27.345333 57  7.14  249 27.273144 234 27.4464
673 -1.550762 37.672861 1153  746 21.443666 1164  5.97  322 21.249144 424 21.716
705 -1.967762 37.456734 1325  710 20.955  1310  5.85  348 20.736572 362 21.260799
272 -1.536341 36.830502 1652  709 19.761667 1674  6.8 432 19.584572 277 20.0096
1263  -1.532897 39.376871 207 555 26.830334 215 7.31  243 26.670286 312 27.054399
677 -1.499341 37.512852 1254  719 21.142  1258  6.09  332 20.937714 387 21.428
655 -1.493562 37.200072 1765  1102  17.773333 1724  6.02  587 17.548571 515 18.087999
574 -1.491716 37.962576 1008  782 22.416332 1006  6.12  321 22.244572 461 22.656799
656 -1.488215 37.250027 1630  947 18.142  1645  5.77  479 17.928572 468 18.4408
669 -1.485431 36.985793 1540  578 19.929333 1532  6.94  342 19.786285 236 20.129601
670 -1.47167  37.095539 1637  623 19.243  1634  6.58  335 19.066856 288 19.489601
273 -1.468854 36.810351 1721  753 19.707001 1719  6.8 458 19.527428 295 19.958401
569 -1.45701  38.303775 656 728 24.024334 658 6.25  278 23.853144 450 24.264
564 -1.454347 38.115239 673 782 22.855999 712 6.09  327 22.661715 455 23.128
675 -1.454044 37.420018 1382  722 20.575001 1383  5.88  342 20.370857 380 20.8608
567 -1.429187 38.055445 1078  822 22.146667 1062  5.95  346 21.959429 476 22.4088
561 -1.423362 37.918729 1084  789 22.173  1105  6.07  323 21.997713 466 22.4184
657 -1.42116  37.240318 1958  1040  18.064333 1929  5.82  534 17.864571 506 18.344
681 -1.419463 37.727574 1234  759 21.469999 1217  6.1 327 21.289143 432 21.7232
678 -1.418584 37.58301  1190  728 21.212999 1207  5.96  331 21.014856 397 21.4904
1114  -1.417266 35.341115 1682  880 19.466333 1687  6.72  536 19.361143 344 19.6136
648 -1.412733 37.310912 1615  725 19.822666 1524  5.83  355 19.615429 370 20.112801
276 -1.402359 36.71319  1796  899 19.364666 1799  6.2 561 19.181715 338 19.6208
278 -1.401969 36.765145 1734  845 19.441  1726  6.33  520 19.282858 325 19.662399
206 -1.401629 40.761955 68  575 27.283667 68  7.05  391 27.210857 184 27.385601
275 -1.382613 36.73198  1781  899 19.364666 1781  6.09  561 19.181715 338 19.6208
647 -1.364647 37.325871 1447  711 19.886667 1455  5.7 346 19.686285 365 20.1672
1260  -1.364108 39.994124 75  452 27.489  76  7.41  221 27.384571 231 27.635201
645 -1.363178 37.379616 1471  763 20.068333 1453  5.61  375 19.845142 388 20.3808
572 -1.360803 37.816981 1110  753 21.789333 1140  6.18  313 21.609142 440 22.041599
274 -1.349891 36.656551 1917  869 18.421667 1951  6.1 549 18.175428 320 18.766399
817 -1.348194 34.678962 1793  1471  18.781666 1791  5.9 854 18.703428 617 18.891199
1089  -1.345239 34.7736 1725  1434  18.723333 1772  5.99  840 18.649714 594 18.826401
966 -1.342973 36.726726 1846  961 18.897667 1845  6.05  607 18.713142 354 19.156
969 -1.342423 36.885825 1637  707 19.783333 1638  6.92  419 19.690285 288 19.913601
277 -1.33861  36.677092 1877  929 18.787001 1886  6.1 590 18.575428 339 19.0832
945 -1.333602 36.898641 1631  707 19.783333 1631  6.94  419 19.690285 288 19.913601
560 -1.321748 38.05628  1265  887 21.054001 1245  5.86  382 20.848572 505 21.3416
942 -1.321517 36.887903 1631  755 19.93 1628  7.08  449 19.861713 306 20.0256
941 -1.320908 36.87702  1630  755 19.93 1626  7 449 19.861713 306 20.0256
991 -1.31858  36.850499 1638  935 19.879667 1651  6.81  589 19.792  346 20.002399
968 -1.317103 36.818354 1670  954 19.608  1664  6.66  601 19.501143 353 19.757601
944 -1.316498 36.888937 1626  755 19.93 1626  6.97  449 19.861713 306 20.0256
644 -1.315443 37.348599 1752  884 18.937  1718  5.82  427 18.738285 457 19.2152
961 -1.314916 36.792749 1719  954 19.608  1711  6.72  601 19.501143 353 19.757601
943 -1.314682 36.882166 1628  755 19.93 1618  7.01  449 19.861713 306 20.0256
963 -1.31444  36.799635 1700  954 19.608  1711  6.72  601 19.501143 353 19.757601
960 -1.312679 36.794937 1713  954 19.608  1711  6.72  601 19.501143 353 19.757601
935 -1.312364 36.899413 1623  755 19.93 1628  6.97  449 19.861713 306 20.0256
816 -1.310961 34.692224 1704  1487  19.162001 1716  6.02  873 19.085714 614 19.268801
962 -1.309356 36.785334 1753  1005  19.117666 1724  6.71  636 18.972  369 19.3216
931 -1.308592 36.942817 1611  692 19.889  1608  6.77  398 19.812  294 19.996799
965 -1.304007 36.785706 1751  1005  19.117666 1750  6.5 636 18.972  369 19.3216
565 -1.303883 38.701445 426 706 25.603333 422 6.81  253 25.455999 453 25.809599
989 -1.302386 36.840524 1650  935 19.879667 1654  7.02  589 19.792  346 20.002399
922 -1.301036 36.739906 1815  984 18.768  1824  6.09  626 18.587999 358 19.02
971 -1.296433 36.851412 1642  935 19.879667 1639  7.03  589 19.792  346 20.002399
646 -1.294924 37.380244 1620  848 19.435667 1597  5.8 410 19.231428 438 19.7216
921 -1.293522 36.695984 1885  952 18.507668 1891  5.92  607 18.298857 345 18.799999
583 -1.292654 38.006187 1223  866 20.944334 1220  6 367 20.732  499 21.2416
972 -1.29055  36.860319 1635  950 19.751333 1636  6.98  599 19.661142 351 19.8776
925 -1.287989 36.715088 1854  990 18.547667 1865  6.01  628 18.366285 362 18.8016
919 -1.287234 36.747258 1806  990 18.547667 1812  6.61  628 18.366285 362 18.8016
954 -1.287131 36.84229  1636  950 19.751333 1646  6.93  599 19.661142 351 19.8776
923 -1.287125 36.733653 1818  990 18.547667 1818  6.45  628 18.366285 362 18.8016
949 -1.286447 36.894347 1620  757 19.932667 1617  6.88  449 19.856571 308 20.0392
1092  -1.285234 34.999936 1576  1246  18.947001 1578  6.3 749 18.862286 497 19.065599
990 -1.284771 36.824587 1666  1025  19.419333 1673  6.71  652 19.305714 373 19.5784
951 -1.284398 36.849306 1645  950 19.751333 1646  6.93  599 19.661142 351 19.8776
918 -1.282847 36.801575 1724  1025  19.419333 1717  6.12  652 19.305714 373 19.5784
994 -1.281736 36.838884 1654  950 19.751333 1657  6.74  599 19.661142 351 19.8776
916 -1.281515 36.756157 1794  1048  18.977333 1800  6.43  666 18.832571 382 19.18
970 -1.281058 36.875865 1620  757 19.932667 1618  7.03  449 19.856571 308 20.0392
920 -1.280853 36.744178 1804  990 18.547667 1804  6.46  628 18.366285 362 18.8016
948 -1.280069 36.888159 1617  757 19.932667 1616  6.96  449 19.856571 308 20.0392
953 -1.279328 36.868994 1620  950 19.751333 1621  6.97  599 19.661142 351 19.8776
928 -1.277876 36.913354 1599  757 19.932667 1599  6.99  449 19.856571 308 20.0392
917 -1.277166 36.787435 1747  1048  18.977333 1757  6.12  666 18.832571 382 19.18
402 -1.275438 36.646524 2022  931 17.672333 2015  6.09  595 17.408571 336 18.041599
933 -1.274463 36.953141 1571  705 19.992332 1564  6.6 410 19.908571 295 20.1096
680 -1.274212 37.61007  1281  733 20.998333 1283  6.58  329 20.815428 404 21.2544
992 -1.274056 36.824002 1670  1025  19.419333 1678  6.53  652 19.305714 373 19.5784
952 -1.273029 36.847791 1647  950 19.751333 1652  6.84  599 19.661142 351 19.8776
950 -1.272624 36.861293 1632  950 19.751333 1621  6.62  599 19.661142 351 19.8776
924 -1.272088 36.710609 1839  990 18.547667 1854  6.02  628 18.366285 362 18.8016
926 -1.271868 36.916647 1592  757 19.932667 1594  7.05  449 19.856571 308 20.0392
993 -1.271713 36.840415 1654  950 19.751333 1658  6.69  599 19.661142 351 19.8776
998 -1.271106 36.740355 1851  990 18.547667 1859  6.16  628 18.366285 362 18.8016
667 -1.270965 37.20022  1483  703 20.072334 1487  6.68  368 19.905144 335 20.3064
929 -1.270123 36.907017 1598  757 19.932667 1602  6.9 449 19.856571 308 20.0392
995 -1.269504 36.759155 1767  1048  18.977333 1783  6.15  666 18.832571 382 19.18
947 -1.266485 36.897155 1604  757 19.932667 1599  6.88  449 19.856571 308 20.0392
927 -1.265284 36.921076 1585  705 19.992332 1581  6.97  410 19.908571 295 20.1096
946 -1.265265 36.885571 1609  757 19.932667 1605  6.96  449 19.856571 308 20.0392
978 -1.265001 36.849147 1638  950 19.751333 1643  6.52  599 19.661142 351 19.8776
668 -1.264217 37.321769 1524  793 19.639  1532  5.88  395 19.453714 398 19.898399
815 -1.263194 34.561619 1635  1513  19.840666 1636  5.93  892 19.751429 621 19.965599
977 -1.262095 36.862992 1626  950 19.751333 1622  6.65  599 19.661142 351 19.8776
930 -1.260886 36.928052 1584  705 19.992332 1581  6.8 410 19.908571 295 20.1096
999 -1.260372 36.808649 1694  1025  19.419333 1688  6.39  652 19.305714 373 19.5784
1363  0.527171  35.245147 2053  1103  17.680666 2063  6.19  816 17.648571 287 17.725599
818 -1.259485 34.666195 1593  1441  19.911333 1592  5.95  852 19.824572 589 20.032801
403 -1.258503 36.668717 1981  958 18.142666 1976  5.89  609 17.925714 349 18.4464
1449  -1.258002 36.871326 1615  950 19.751333 1613  6.76  599 19.661142 351 19.8776
936 -1.257153 36.890098 1603  757 19.932667 1596  6.92  449 19.856571 308 20.0392
940 -1.256602 36.882341 1608  757 19.932667 1606  6.88  449 19.856571 308 20.0392
976 -1.256066 36.876158 1612  757 19.932667 1606  6.88  449 19.856571 308 20.0392
404 -1.254982 36.690081 1953  958 18.142666 1953  5.89  609 17.925714 349 18.4464
392 -1.254926 36.712121 1912  990 18.547667 1919  6.13  628 18.366285 362 18.8016
959 -1.254358 37.026208 1493  662 20.195999 1490  6.95  376 20.060572 286 20.385599
988 -1.253932 36.862538 1628  950 19.751333 1621  6.61  599 19.661142 351 19.8776
987 -1.253868 36.869745 1603  950 19.751333 1613  6.76  599 19.661142 351 19.8776
958 -1.253402 36.925116 1574  705 19.992332 1564  6.69  410 19.908571 295 20.1096
985 -1.252298 36.888869 1600  757 19.932667 1596  6.92  449 19.856571 308 20.0392
819 -1.250771 34.618331 1611  1478  19.862333 1564  5.92  872 19.774857 606 19.9848
937 -1.250188 36.897862 1596  757 19.932667 1599  6.85  449 19.856571 308 20.0392
562 -1.248633 38.095489 863 777 22.150667 902 6 317 21.948572 460 22.433599
405 -1.246488 36.562885 1954  840 18.536333 1965  6.72  533 18.250286 307 18.9368
997 -1.245718 36.761162 1741  989 18.753666 1780  5.93  619 18.594858 370 18.976
938 -1.245528 36.910156 1586  773 19.83 1580  6.77  465 19.74 308 19.955999
939 -1.242531 36.905254 1590  773 19.83 1585  6.88  465 19.74 308 19.955999
822 -1.240093 34.478964 1664  1476  20.236666 0 5.76  866 20.133142 610 20.381599
986 -1.239417 36.895968 1589  773 19.83 1590  6.47  465 19.74 308 19.955999
676 -1.234329 37.420706 1209  728 21.201666 1211  6.01  358 20.996  370 21.489601
996 -1.231781 36.801584 1729  949 19.078333 1722  5.98  591 18.946857 358 19.2624
982 -1.231159 36.859937 1624  850 19.436333 1632  6.13  519 19.330856 331 19.584
389 -1.230918 36.727937 1840  1016  18.305334 1846  6.09  645 18.117714 371 18.568001
388 -1.230501 36.685346 1981  1007  17.645332 1976  5.92  646 17.421715 361 17.958401
203 -1.228314 41.108505 56  554 27.236334 62  6.9 393 27.184  161 27.309601
956 -1.226453 36.894636 1610  773 19.83 1602  6.32  465 19.74 308 19.955999
955 -1.221444 36.917297 1582  721 20.060667 1553  6.42  426 19.963429 295 20.1968
395 -1.217081 36.768557 1783  989 18.753666 1781  6.12  619 18.594858 370 18.976
1459  -1.21568  36.976068 1512  698 20.154667 1504  6.73  407 20.035429 291 20.3216
1096  -1.484388 36.15044  1308  635 22.128666 1321  7.22  417 21.861713 218 22.502399
957 -1.236388 36.95743  1528  721 20.060667 1529  6.61  426 19.963429 295 20.1968
1093  -1.210853 34.829672 1765  1385  19.464001 1734  5.78  829 19.406286 556 19.5448
665 -1.21081  37.337301 1505  892 19.376667 1511  5.75  448 19.190285 444 19.6376
419 -1.21081  36.933732 1536  721 20.060667 1537  6.73  426 19.963429 295 20.1968
983 -1.204426 36.860817 1619  903 19.326334 1612  6.01  554 19.206858 349 19.493599
821 -1.2041 34.613035 1479  1357  20.543333 1489  5.96  813 20.450857 544 20.6728
1461  -1.202705 37.056991 1472  723 20.276333 1473  6.68  412 20.135429 311 20.4736
979 -1.202243 36.907811 1550  831 19.799667 1545  6.46  507 19.685715 324 19.9592
391 -1.200118 36.708595 1908  1094  17.792667 1893  5.94  703 17.594286 391 18.0704
406 -1.199561 36.639321 2055  1142  16.502001 2066  5.99  744 16.231428 398 16.8808
390 -1.199443 36.666095 2060  1142  16.502001 2057  5.92  744 16.231428 398 16.8808
1458  -1.196538 36.928333 1539  758 20.001667 1539  6.48  452 19.889143 306 20.159201
397 -1.196145 36.744563 1837  1094  17.792667 1834  5.96  703 17.594286 391 18.0704
581 -1.19269  37.836697 1233  762 21.285999 1240  6.81  318 21.136  444 21.496
980 -1.191906 36.906605 1552  831 19.799667 1547  6.35  507 19.685715 324 19.9592
1112  -1.187802 35.202929 1718  1096  18.995667 1727  6.96  671 18.941143 425 19.072001
396 -1.185892 36.784531 1759  1065  18.275667 1772  5.98  673 18.099428 392 18.5224
981 -1.180067 36.916007 1544  831 19.799667 1550  6.58  507 19.685715 324 19.9592
1095  -1.562695 36.527667 1125  562 22.289667 1139  7.19  365 22.033714 197 22.648001
825 -1.177581 34.402786 1400  1391  21.151001 1400  6.04  831 21.049715 560 21.292799
682 -1.174128 37.460596 1261  750 20.857334 1272  5.93  358 20.668571 392 21.121599
394 -1.173018 36.749438 1944  1094  17.792667 1944  5.88  703 17.594286 391 18.0704
826 -1.170712 34.473908 1493  1454  20.564667 1474  5.94  860 20.460571 594 20.7104
399 -1.163885 36.840031 1673  979 19.023001 1681  5.98  605 18.885143 374 19.216
398 -1.160539 36.796955 1747  1103  18.309  1776  5.86  693 18.152571 410 18.528
416 -1.156183 36.697319 2011  1210  16.278667 2017  5.83  788 16.040001 422 16.612801
386 -1.153651 37.011101 1499  765 20.146667 1498  6.65  445 20.013144 320 20.333599
664 -1.152694 37.211826 1483  859 19.601667 1483  6.5 451 19.433144 408 19.837601
824 -1.148314 34.543513 1427  1405  20.768667 1424  5.94  841 20.670286 564 20.906399
666 -1.147886 37.307822 1393  792 20.438  1398  5.79  416 20.238857 376 20.716801
384 -1.146641 37.106097 1473  754 20.273666 1474  6.59  417 20.133142 337 20.4704
415 -1.14575  36.579777 2134  888 18.159334 2133  6.64  565 17.886858 323 18.5408
393 -1.139773 36.768881 1873  1194  17.618668 1891  5.9 768 17.437143 426 17.872799
418 -1.133542 36.921845 1554  822 19.837666 1570  6.11  497 19.712572 325 20.0128
843 -1.132541 34.330277 1381  1286  21.499332 1359  6.02  771 21.387428 515 21.656
683 -1.130044 37.552166 1217  720 21.259666 1210  6.61  335 21.08057  385 21.510401
413 -1.126295 36.629845 2274  1225  15.595667 2269  6.01  790 15.322857 435 15.9776
1099  -1.120824 35.84172  1866  759 17.202333 1847  6.74  487 17.039429 272 17.430401
1104  -1.865505 36.719817 1751  596 19.522667 1752  6.99  353 19.257713 243 19.8936
380 -1.106986 36.808975 1790  1162  18.195667 1783  5.89  738 18.038286 424 18.416
414 -1.106596 36.690028 2200  1319  15.307667 2223  5.76  856 15.066857 463 15.6448
840 -1.105976 34.61336  1472  1434  20.526333 1471  5.72  862 20.436001 572 20.6528
385 -1.100577 36.950245 1568  905 19.613333 1555  6.11  549 19.478857 356 19.8016
1235  -3.53073  38.223888 913 718 21.91 916 6.83  390 21.609142 328 22.3312
842 -1.090969 34.460013 1403  1365  21.079  1395  5.78  818 20.982286 547 21.214399
412 -1.085649 36.625795 2353  1282  15.047667 2333  6.05  825 14.786857 457 15.4128
422 -1.079718 37.132431 1468  837 20.106667 1467  6.63  457 19.954857 380 20.319201
829 -1.078946 34.230256 1269  1097  22.278667 1251  6.43  665 22.155428 432 22.4512
599 -1.078417 37.879621 1146  776 21.48 1151  6.81  334 21.323999 442 21.698401
383 -1.078403 36.988946 1549  952 19.658667 1550  5.97  572 19.524  380 19.8472
628 0.429235  36.29707  2034  817 17.007  2043  6.28  566 17.133715 251 16.829599
420 -1.077701 37.203333 1460  851 20.033001 1454  5.98  461 19.877142 390 20.2512
841 -1.075734 34.485448 1437  1430  20.837  1435  5.78  853 20.742285 577 20.969601
598 -1.074663 38.10152  1144  808 21.160999 1119  6.03  326 20.957714 482 21.445601
382 -1.073594 36.827096 1758  1234  17.882334 1763  5.82  789 17.716  445 18.1152
423 -1.06866  37.301623 1397  833 20.278334 1378  5.92  438 20.083429 395 20.551199
379 -1.067136 36.771797 1921  1394  16.917  1937  5.79  916 16.736572 478 17.1696
387 -1.06673  37.034912 1523  893 19.843  1521  6.09  527 19.701143 366 20.041599
838 -1.059263 34.532498 1592  1488  20.343334 1563  5.73  881 20.246857 607 20.478399
684 -1.057887 37.454651 1103  762 21.304333 1104  6.17  391 21.125713 371 21.554399
1090  -1.05697  34.670355 1570  1567  19.531334 1572  5.65  945 19.461714 622 19.628799
845 -1.053035 34.327745 1334  1214  21.674667 1342  6.13  727 21.556572 487 21.84
1094  -1.05239  34.845184 1697  1485  19.115334 1689  5.71  907 19.058287 578 19.1952
195 -1.050392 40.832969 91  476 27.395  91  7.06  306 27.328571 170 27.487999
1295  1.020506  35.045751 1847  1076  18.335667 1849  5.68  797 18.367428 279 18.291201
590 -1.044947 38.620002 484 701 25.057333 484 6.72  249 24.927429 452 25.239201
1091  -1.034506 34.937159 1765  1480  18.646334 1767  5.67  916 18.594856 564 18.718401
374 -1.034024 36.871414 1708  1280  18.068666 1736  5.84  812 17.906286 468 18.296
381 -1.033879 36.826369 1804  1336  17.444  1800  5.76  857 17.279428 479 17.6744
407 -1.029237 36.746596 2036  1438  15.680667 2037  5.83  943 15.480001 495 15.9616
839 -1.027191 34.442013 1391  1372  21.092667 1377  5.83  819 20.994858 553 21.229601
832 -1.026389 34.128371 1163  1038  22.733  1161  6.68  638 22.606857 400 22.909599
847 -1.025988 34.567732 1473  1425  20.524  1472  5.66  858 20.439428 567 20.642401
883 -1.02573  37.148688 1456  888 19.945999 1432  5.9 492 19.789143 396 20.1656
410 -1.023546 36.642403 2380  1394  14.282  2368  5.97  896 14.038857 498 14.6224
588 -1.016665 38.2184 725 735 22.848333 725 6.53  286 22.664572 449 23.1056
1087  -1.015149 35.049819 1789  1334  18.424667 1784  5.84  829 18.384571 505 18.480799
377 -1.013908 36.911295 1655  1189  18.646999 1678  5.81  743 18.490858 446 18.865601
1257  -1.009084 39.263768 227 482 27.200333 227 7.46  188 27.095428 294 27.3472
1025  -1.005779 36.501363 1786  862 19.047333 1758  7.37  552 18.797142 310 19.3976
1097  -1.004881 36.232546 1846  777 18.056  1843  6.46  521 17.880571 256 18.3016
827 -1.000915 34.161126 1200  1038  22.733  1195  6.58  638 22.606857 400 22.909599
659 -0.998761 37.458267 1095  756 21.775667 1077  6.26  393 21.598858 363 22.023201
1086  -0.993879 35.149508 1833  1265  18.276001 1837  5.97  786 18.221714 479 18.351999
411 -0.993319 36.730434 2128  1450  15.256666 2108  5.75  942 15.062857 508 15.528
886 -1.378273 36.843412 1625  702 19.694334 1620  6.51  425 19.575428 277 19.8608
882 -0.985323 37.33071  1323  924 20.116667 1302  5.83  504 19.940571 420 20.363199
849 -0.979345 34.528436 1456  1424  20.632334 1463  5.65  858 20.546858 566 20.752001
831 -0.978456 34.307606 1198  1176  22.014668 1230  6.25  714 21.897142 462 22.179199
597 -0.975303 37.911278 1069  768 21.605333 1071  6.41  337 21.441143 431 21.835199
375 -0.971774 36.787043 1970  1459  16.231333 1978  5.64  949 16.050858 510 16.483999
41  -0.970951 35.209292 1781  1132  18.462999 1801  6.33  703 18.417715 429 18.5264
408 -0.967111 36.650238 2433  1432  14.032  2400  5.47  924 13.809714 508 14.3432
661 -0.965129 37.644176 1140  737 21.517666 1140  6.47  346 21.351999 391 21.749599
370 -0.961886 36.941355 1656  1227  18.873667 1664  5.77  762 18.720572 465 19.087999
660 -0.952075 37.763993 1041  733 21.877666 1046  6.19  335 21.713142 398 22.108
376 -0.946499 36.811773 1962  1542  16.627001 1933  5.4 1001  16.469715 541 16.8472
1100  -0.946396 35.811405 2039  893 15.92 2046  6.21  582 15.804571 311 16.0816
850 -0.944793 34.39291  1407  1337  21.428333 1370  5.85  806 21.327429 531 21.569599
44  -0.942284 35.294124 1807  1099  18.176001 1802  6.44  687 18.122286 412 18.2512
846 -0.942192 34.47439  1441  1421  20.853666 1447  5.76  860 20.764  561 20.9792
662 -0.942116 37.401352 1114  826 21.208334 1111  6.16  445 21.032572 381 21.454401
910 -0.94202  37.164953 1463  991 19.672333 1459  5.79  568 19.506285 423 19.9048
1088  -0.941183 35.053555 1795  1393  18.505001 1804  5.82  873 18.449715 520 18.582399
522 -0.931935 34.65138  1611  1608  19.853666 1638  5.46  988 19.783428 620 19.952
1256  -0.931209 39.719547 155 435 27.849667 156 7.83  197 27.730286 238 28.0168
491 -0.930851 34.724382 1839  1737  18.786333 1841  5.48  1069  18.722286 668 18.875999
890 -0.930173 37.061092 1566  1091  19.515333 1514  5.67  649 19.360571 442 19.732
885 -0.92629  36.978539 1645  1271  18.930334 1663  5.74  786 18.774286 485 19.1488
587 -0.925843 38.133709 878 736 22.234667 893 6.47  298 22.046286 438 22.4984
38  -0.921567 35.384668 1851  1023  18.040667 1861  6.53  638 17.984571 385 18.1192
881 -0.91246  36.924235 1774  1455  18.010666 1789  5.55  916 17.858286 539 18.224001
490 -0.908784 34.807697 1835  1739  18.714333 1801  5.52  1083  18.662857 656 18.7864
911 -0.907446 37.243591 1416  994 19.882668 1441  5.78  569 19.701143 425 20.136801
833 -0.9072 34.25128  1177  1160  22.360332 1186  6.57  705 22.234285 455 22.5368
523 -0.905928 34.632768 1551  1601  20.080334 1534  5.55  993 20.010286 608 20.1784
1098  -0.905293 35.982887 2416  976 14.201667 2441  5.96  624 14.109715 352 14.3304
488 -0.905206 34.745231 1772  1744  19.189667 1804  5.43  1079  19.122856 665 19.283199
889 -0.90353  37.063129 1514  1146  19.412333 1533  5.76  691 19.251429 455 19.6376
1028  -0.901945 36.342206 2005  720 16.387333 1992  6.99  458 16.226286 262 16.612801
489 -0.901017 34.779227 1773  1753  18.997667 1758  5.48  1090  18.934856 663 19.0856
372 -0.8987 36.850077 1925  1555  17.036667 1895  5.39  1002  16.897715 553 17.231199
371 -0.892428 36.740257 2253  1611  14.087999 2263  5.16  1050  13.914857 561 14.3304
45  -0.89242  35.205404 1840  1240  18.171333 1843  5.8 778 18.126858 462 18.233601
837 -0.8881 34.602608 1524  1546  20.341333 1520  5.54  958 20.268  588 20.444
586 -0.882252 37.949679 997 781 21.686666 963 6.39  351 21.511999 430 21.9312
486 -0.88145  34.873322 1943  1709  18.208334 1944  5.51  1064  18.158857 645 18.277599
888 -0.880873 36.98557  1707  1356  18.619667 1656  5.58  843 18.456572 513 18.848
54  -0.869401 35.085492 1873  1395  18.178667 1858  5.65  884 18.140572 511 18.232
848 -0.868701 34.395094 1304  1315  21.707666 1305  6.03  799 21.617714 516 21.833599
517 -0.867835 34.951544 2032  1686  17.491667 2061  5.55  1069  17.441713 617 17.5616
409 -0.86341  36.630188 2629  1457  12.888  2634  5.75  947 12.72 510 13.123199
514 -0.861086 34.903116 1962  1708  17.743334 1972  5.63  1074  17.694286 634 17.812
896 -0.860206 37.081146 1495  1190  19.328333 1506  5.76  723 19.153143 467 19.573601
887 -0.85985  37.036305 1574  1346  18.716333 1572  5.7 832 18.541714 514 18.9608
1107  -0.859737 35.58628  2179  1097  16.035999 2155  5.84  719 15.976  378 16.120001
1138  -0.856622 36.575141 2695  1279  13.009  2691  6.13  809 12.798857 470 13.3032
39  -0.847115 35.391947 1983  1154  17.205334 1974  5.89  738 17.165714 416 17.260801
518 -0.843989 34.973813 1927  1613  17.724333 1931  5.57  1025  17.674286 588 17.794399
892 -0.840489 36.934511 1783  1546  17.661333 1779  5.32  980 17.511999 566 17.870399
481 -0.835953 34.845958 1828  1726  18.205334 1837  5.45  1079  18.158857 647 18.270399
485 -0.835536 34.762646 1747  1794  19.080668 1755  5.44  1122  19.019428 672 19.166399
900 -0.834728 37.087853 1501  1097  19.634666 1492  5.77  659 19.452  438 19.8904
43  -0.833624 35.321473 1901  1212  17.659666 1907  6.03  766 17.632572 446 17.697599
484 -0.830692 34.789512 1885  1847  19.168667 1897  5.41  1165  19.105715 682 19.2568
520 -0.824214 34.662756 1757  1669  20.115334 1841  5.39  1047  20.041714 622 20.218399
174 -0.822945 37.548469 1102  779 21.846333 1112  6.64  381 21.703428 398 22.0464
516 -0.822094 34.910219 2056  1748  17.709667 2055  5.54  1108  17.661142 640 17.777599
909 -0.819678 37.235141 1158  974 21.143999 1141  6.05  589 20.947428 385 21.419201
36  -0.818927 35.480969 2042  1156  16.42 2072  5.72  750 16.377142 406 16.48
591 -0.816443 38.145243 918 716 22.067333 842 6.19  295 21.861143 421 22.356001
898 -0.814693 36.986783 1698  1530  17.938667 1696  5.45  966 17.772572 564 18.1712
589 -0.811937 38.512199 603 638 24.219  603 6.91  233 24.076  405 24.419201
1115  -0.81179  35.040041 1819  1562  18.166334 1819  5.58  996 18.120571 566 18.2304
1110  -0.810855 35.577379 2158  1124  15.728333 2179  5.75  733 15.7  391 15.768
830 -0.810761 34.220724 1300  1196  22.163666 1302  6.55  699 22.050285 497 22.322399
1027  -0.806574 36.542033 2471  1239  12.868334 2547  6.21  783 12.700572 456 13.1032
1102  -0.804372 35.931254 2564  1019  13.594666 2519  5.51  654 13.558857 365 13.6448
177 -0.803743 37.373749 1109  868 21.801001 1114  6.58  477 21.65657  391 22.003201
519 -0.802631 34.64054  1530  1669  20.115334 1515  5.53  1047  20.041714 622 20.218399
1023  -0.802106 36.480992 2140  803 15.700334 2129  6.76  497 15.577714 306 15.872
37  -0.800072 35.432118 2045  1197  16.607666 2057  5.61  776 16.573143 421 16.656
884 -0.800035 36.765576 2230  1706  14.197  2314  5.07  1110  14.065715 596 14.380799
907 -0.797702 37.138348 1362  1094  19.976  1362  5.96  664 19.754858 430 20.285601
243 -0.795759 34.376124 1309  1342  21.704334 1258  5.93  815 21.616571 527 21.8272
515 -0.79035  34.916665 1956  1759  17.965334 1927  5.54  1120  17.919428 639 18.0296
482 -0.789885 34.810922 1807  1894  19.084999 1810  5.37  1206  19.022858 688 19.171999
1142  -0.782853 36.631732 2573  1354  12.659333 2572  5.89  869 12.578857 485 12.772
244 -0.780181 34.271887 1407  1210  21.702999 1413  6.18  691 21.609142 519 21.8344
510 -0.777052 34.839006 1778  1837  18.652334 1784  5.45  1170  18.601143 667 18.724001
32  -0.77141  35.245619 1862  1317  17.980333 1861  5.68  838 17.972  479 17.992001
53  -0.770999 35.167378 1824  1329  18.195  1827  5.66  846 18.18 483 18.216
40  -0.764686 35.422173 2105  1237  16.225666 2133  5.53  806 16.204571 431 16.255199
198 -0.764072 40.086932 138 383 27.826666 139 7.52  184 27.743999 199 27.9424
1024  -0.763985 36.46223  2078  784 15.699667 2071  6.69  489 15.609143 295 15.8264
508 -0.762365 34.879191 1943  1759  17.965334 1899  5.46  1120  17.919428 639 18.0296
1137  -0.76198  36.571614 2587  1182  12.789667 2587  6.16  743 12.676  439 12.9488
834 -0.761805 34.603509 1486  1604  20.649666 1490  5.55  1022  20.581142 582 20.7456
1118  -0.761486 35.00344  1922  1575  17.996334 1910  5.58  1011  17.950287 564 18.060801
903 -0.759693 37.032589 1590  1401  18.634666 1621  5.51  877 18.446285 524 18.898399
34  -0.755738 35.327507 2014  1262  17.442333 2036  5.63  807 17.436571 455 17.450399
899 -0.754374 36.855699 2147  1770  15.304334 2120  5.23  1138  15.185715 632 15.4704
512 -0.747433 34.792098 1806  1888  18.824667 1794  5.43  1204  18.761143 684 18.913599
835 -0.747029 34.562728 1408  1467  21.096001 1416  5.56  929 21.023428 538 21.197599
524 -0.746762 34.651818 1672  1624  20.323  1660  5.41  1033  20.256571 591 20.416
494 -0.746459 34.696424 1580  1665  20.122667 1588  5.46  1060  20.058287 605 20.212801
1124  -0.742017 34.928457 1942  1719  17.931999 1987  5.48  1100  17.894285 619 17.9848
1029  -1.306584 36.872727 1628  935 19.879667 1632  7.07  589 19.792  346 20.002399
511 -0.737218 34.841787 1919  1839  18.258667 1924  5.49  1173  18.199429 666 18.3416
483 -0.736923 34.74287  1644  1789  19.755333 1659  5.41  1137  19.688  652 19.8496
904 -0.735641 36.937714 1815  1666  17.350334 1825  5.31  1064  17.218857 602 17.534401
476 -0.731331 37.395371 1116  892 21.638  1116  6.07  490 21.545713 402 21.7672
902 -0.728856 37.216457 1142  1024  21.257334 1147  6.16  626 21.068571 398 21.521601
175 -0.727375 37.677368 1101  812 21.371  1113  5.95  394 21.209143 418 21.597601
35  -0.724656 35.313093 2000  1346  17.253  2042  5.71  874 17.242285 472 17.268
1109  -0.720068 35.528413 2314  1272  15.192  2346  5.2 839 15.172571 433 15.2192
173 -0.719854 37.826467 863 741 22.025333 842 6.13  349 21.848572 392 22.2728
906 -0.719809 37.025555 1653  1466  18.294666 1652  5.44  925 18.103428 541 18.562401
509 -0.709107 34.809458 1840  1888  18.824667 1831  5.44  1204  18.761143 684 18.913599
242 -0.708667 34.3465 1380  1385  21.541  1377  6.05  829 21.44743  556 21.671999
1120  -0.707693 34.972935 1923  1698  17.833334 1908  5.53  1091  17.793142 607 17.889601
250 -0.707461 34.155951 1291  1139  21.76 1293  6.51  655 21.628571 484 21.944
1119  -0.707259 34.883304 1884  1790  17.993334 1873  5.38  1144  17.937714 646 18.071199
897 -0.706815 36.74972  2853  1617  10.619333 2821  4.88  1036  10.526857 581 10.7488
55  -0.703012 35.074788 1759  1506  18.289999 1786  5.66  972 18.260571 534 18.3312
893 -0.702837 36.848125 2262  1834  14.893333 2239  5.29  1184  14.796  650 15.0296
472 -0.700359 37.281027 1155  1004  21.423666 1155  6.62  598 21.294285 406 21.604799
31  -0.699867 35.294046 1990  1391  17.17 2004  5.71  914 17.158857 477 17.1856
51  -0.698844 35.129978 1778  1414  18.180666 1791  5.76  912 18.168571 502 18.197599
497 -0.69417  34.709141 1547  1743  19.898666 1581  5.51  1114  19.828001 629 19.997601
836 -0.689685 34.608427 1413  1471  20.979668 1427  5.57  940 20.909714 531 21.0776
894 -0.684788 37.012103 1619  1425  18.494667 1623  5.46  898 18.302286 527 18.764
33  -0.680835 35.373077 2119  1403  16.877666 2092  5.56  927 16.864  476 16.896799
475 -0.680593 37.331351 1155  956 21.503  1155  6.12  550 21.431999 406 21.6024
474 -0.67691  37.36635  1155  940 21.574667 1156  6.3 528 21.513714 412 21.66
52  -0.673133 35.220743 1901  1402  17.766333 1925  5.59  910 17.760571 492 17.774401
495 -0.67304  34.726836 1610  1743  19.898666 1580  5.46  1114  19.828001 629 19.997601
1007  -0.6668 36.38034  1906  616 17.122334 1897  6.57  389 17.097713 227 17.156799
1101  -0.666328 35.80656  2643  1159  12.767667 2657  5.49  761 12.777143 398 12.7544
913 -0.666211 37.039669 1573  1424  18.243999 1573  5.51  894 18.05257  530 18.511999
901 -0.665753 37.125577 1421  1233  19.641666 1428  5.54  760 19.408571 473 19.968
513 -0.705259 34.764678 1797  1880  19.513666 1787  5.42  1204  19.444571 676 19.610399
498 -0.663641 34.664404 1433  1530  20.638666 1437  5.53  982 20.561714 548 20.746401
249 -0.660293 34.099253 1522  1386  20.093334 1548  5.72  814 19.976  572 20.257601
895 -0.65794  36.895702 1950  1690  16.336  1930  5.27  1081  16.233715 609 16.4792
1122  -0.654439 34.90569  1911  1815  17.541334 1905  5.37  1167  17.477715 648 17.6304
469 -0.652789 37.392276 1143  958 21.507668 1144  6.03  529 21.427429 429 21.620001
915 -0.652158 36.770694 2496  1626  12.099  2485  5.13  1051  12.040571 575 12.1808
176 -0.648335 37.547574 1141  910 21.225334 1127  5.95  462 21.091999 448 21.412001
507 -0.644587 34.789575 1643  1737  19.857666 1626  5.43  1118  19.793142 619 19.948
241 -0.641535 34.41437  1366  1366  21.393333 1372  6 831 21.303429 535 21.519199
1123  -0.635204 34.850991 1878  1864  17.985666 1851  5.33  1192  17.925142 672 18.0704
353 -0.633922 35.118454 1805  1448  18.385666 1819  5.87  936 18.36743  512 18.4112
1132  -0.632019 34.919517 2049  1768  17.819  2070  5.33  1137  17.766285 631 17.892799
50  -0.631855 35.276022 1946  1446  17.505667 1988  5.58  949 17.491428 497 17.5256
506 -0.630343 34.756731 1581  1737  19.857666 1548  5.51  1118  19.793142 619 19.948
1135  -0.629546 36.55507  2470  1016  12.761  2472  6.08  626 12.748  390 12.7792
1136  -0.629451 36.634816 2824  1471  10.990334 2921  5.51  925 10.939428 546 11.0616
471 -0.628693 37.42988  1150  961 21.487999 1153  6.44  523 21.367428 438 21.656799
496 -0.627214 34.694372 1533  1642  20.265667 1562  5.53  1057  20.191429 585 20.3696
1014  -0.621946 35.662975 2421  1268  14.309667 2437  5.6 849 14.338285 419 14.2696
354 -0.618087 35.201979 1960  1536  17.744333 1946  5.59  1010  17.731428 526 17.7624
470 -0.617156 37.292903 1225  1059  20.905334 1224  6.25  608 20.809715 451 21.0392
1221  0.033584  34.423987 1372  1718  21.827  1381  5.6 1125  21.688  593 22.021601
503 -0.614049 34.74744  1554  1567  20.337334 1559  5.46  1016  20.264  551 20.440001
1131  -0.60921  34.951343 2020  1810  17.460667 1982  5.37  1176  17.405714 634 17.5376
1043  -0.60789  35.998236 2765  1049  12.461  2643  5.83  678 12.538857 371 12.352
477 -0.607808 37.200422 1264  1180  20.132668 1263  5.83  722 19.917715 458 20.433599
1117  -0.607785 35.048342 1822  1544  18.322666 1825  5.51  1001  18.294857 543 18.361601
1174  -0.606587 37.073174 1510  1359  18.423666 1546  5.53  846 18.237715 513 18.684
171 -0.606433 37.753898 909 740 22.375668 853 6.15  359 22.201714 381 22.6192
914 -0.601962 37.005588 1726  1398  17.822334 1687  5.45  870 17.654285 528 18.0576
593 -0.59846  38.010263 1181  877 20.929001 1161  5.96  403 20.729143 474 21.208799
1103  -0.598113 35.745831 2569  1204  13.456  2567  5.57  799 13.482857 405 13.4184
216 -0.597993 34.454544 1264  1316  21.698999 1258  6.3 820 21.602285 496 21.8344
1016  -0.596077 35.617473 2441  1304  14.602  2434  5.48  875 14.622286 429 14.5736
1177  -0.595846 37.110631 1456  1319  18.851999 1484  5.43  819 18.648001 500 19.1376
473 -0.593008 37.34472  1242  1039  20.983665 1241  5.99  581 20.894285 458 21.108799
504 -0.591728 34.727385 1495  1567  20.337334 1508  5.51  1016  20.264  551 20.440001
214 -0.590865 34.478549 1286  1301  21.742001 1279  6.38  819 21.643429 482 21.879999
1218  0.028303  34.511313 1365  1755  21.313  1387  5.52  1140  21.158285 615 21.5296
1116  -0.589848 34.981663 2118  1784  17.378666 2122  5.41  1167  17.331429 617 17.444799
48  -0.58944  35.372892 2117  1527  16.643667 2099  5.5 1029  16.628  498 16.6656
1183  -0.587794 36.897339 1958  1621  16.068001 1958  5.29  1025  15.975429 596 16.197599
356 -0.587712 35.169857 1893  1536  17.744333 1912  5.57  1010  17.731428 526 17.7624
1130  -0.587587 34.915266 1974  1845  17.606667 1942  5.39  1189  17.546286 656 17.6912
594 -0.586198 38.502217 658 559 23.825001 654 6.75  198 23.680571 361 24.027201
215 -0.579022 34.512298 1273  1260  21.767  1274  6.47  806 21.665714 454 21.9088
172 -0.578939 37.622506 1162  987 20.817333 1165  5.86  494 20.689714 493 20.996
1175  -0.578239 37.13424  1487  1391  18.850666 1448  5.41  868 18.670286 523 19.103199
502 -0.576431 34.810776 1625  1763  19.508667 1637  5.39  1141  19.442858 622 19.6008
500 -0.574534 34.776888 1574  1629  20.049334 1616  5.51  1060  19.979429 569 20.1472
351 -0.568284 35.134906 1876  1577  18.025  1880  5.77  1036  18.010857 541 18.0448
1005  -0.568095 36.1073 2029  687 16.676666 2025  6.37  459 16.788  228 16.5208
501 -0.567681 34.847324 1809  1832  18.629334 1793  5.43  1181  18.575428 651 18.7048
1128  -0.564025 35.005951 1903  1680  17.927666 1902  5.43  1098  17.9  582 17.9664
357 -0.561351 35.075446 1674  1587  18.341  1749  5.55  1036  18.314857 551 18.3776
235 -0.556912 34.352831 1322  1317  21.907  1352  6.41  816 21.792  501 22.068001
213 -0.554774 34.451556 1248  1233  22.275  1240  6.57  782 22.164  451 22.430401
466 -0.553964 37.287113 1379  1197  20.005667 1364  5.78  706 19.852571 491 20.220001
1184  -0.552118 36.900805 1897  1557  16.17 1911  5.32  987 16.093714 570 16.2768
1176  -0.547737 37.012875 1773  1347  17.610001 1752  5.49  825 17.475428 522 17.798401
592 -0.543605 38.19743  867 640 21.960333 877 6.62  259 21.776571 381 22.2176
232 -0.542203 34.673625 1339  1400  20.922667 1337  5.73  913 20.844572 487 21.032
1185  -0.541783 36.972223 1846  1388  17.284334 1766  5.47  860 17.173714 528 17.439199
478 -0.541624 37.179733 1398  1453  18.618  1418  5.34  912 18.457714 541 18.8424
1259  -0.536697 39.596308 187 369 28.418667 191 7.52  157 28.414286 212 28.424801
167 -0.536229 37.481604 1374  1212  19.462  1363  5.61  649 19.337715 563 19.636
499 -0.535412 34.839296 1784  1693  19.502666 1809  5.43  1104  19.440571 589 19.5896
49  -0.534411 35.255518 1960  1650  17.531334 1984  5.52  1108  17.481142 542 17.601601
1141  -0.525776 36.614055 2559  1161  12.515667 2556  5.61  732 12.524571 429 12.5032
1127  -0.523979 34.999645 1860  1668  18.689667 1854  5.46  1090  18.656  578 18.736801
246 -0.523585 34.603327 1302  1206  21.813334 1298  6.5 789 21.714857 417 21.9512
1139  -0.523557 36.544349 2422  1077  13.027667 2444  6.09  680 13.048572 397 12.9984
1171  -0.522557 37.122132 1670  1389  18.060999 1684  5.37  861 17.922285 528 18.255199
1186  -0.520546 36.812638 2461  1549  13.420667 2455  5.09  979 13.38 570 13.4776
247 -0.517705 34.539436 1227  1203  22.092667 1240  6.38  778 21.98 425 22.250401
352 -0.516197 35.168469 1836  1607  18.159  1834  5.64  1063  18.142286 544 18.1824
1133  -0.515896 34.904576 1779  1753  18.827333 1821  5.38  1138  18.781143 615 18.892
230 -0.51453  34.707869 1352  1303  21.368  1333  5.77  860 21.285143 443 21.483999
1126  -0.514436 34.950384 1785  1745  18.546667 1727  5.42  1135  18.511429 610 18.596001
460 -0.512151 37.346644 1406  1251  19.431999 1395  5.71  709 19.307428 542 19.6064
1044  -0.51197  35.912849 2795  1138  11.547334 2778  5.43  742 11.594857 396 11.4808
166 -0.511181 37.541284 1404  1173  19.789333 1398  5.64  615 19.661142 558 19.9688
165 -0.507369 37.445253 1479  1245  19.226667 1492  5.63  677 19.104  568 19.398399
231 -0.507234 34.732546 1402  1361  20.881001 1397  5.79  897 20.803429 464 20.989599
46  -0.505104 35.438784 2339  1616  15.361334 2329  5.3 1111  15.339429 505 15.392
479 -0.503236 37.209551 1538  1421  18.825001 1535  5.42  887 18.670286 534 19.041601
1144  -0.502381 36.462134 2375  910 13.795667 2390  6.09  579 13.82 331 13.7616
233 -0.499996 34.306722 1162  1108  22.663666 1166  6.79  703 22.532572 405 22.8472
467 -0.499665 37.284969 1491  1507  18.196667 1532  5.5 939 18.074858 568 18.367201
1187  -0.492661 37.018665 1717  1159  17.802  1733  5.48  696 17.691999 463 17.955999
355 -0.492077 35.110157 1728  1573  18.973  1710  5.58  1032  18.935999 541 19.024799
1008  -0.490316 36.211256 1825  681 17.693333 1821  6.92  447 17.801144 234 17.5424
461 -0.489311 37.303063 1517  1480  18.457333 1544  5.53  908 18.340572 572 18.6208
164 -0.488269 37.491188 1510  1455  18.295  1501  5.55  847 18.162857 608 18.48
1006  -0.487404 36.325554 2037  647 16.421667 2020  6.64  428 16.487999 219 16.3288
202 -0.486507 39.779881 211 369 28.245001 212 7.62  160 28.236572 209 28.2568
219 -0.485963 34.852909 1525  1500  20.352667 1528  5.65  989 20.287428 511 20.444
180 -0.484922 37.599629 1285  1150  20.238001 1291  5.74  582 20.113142 568 20.4128
1189  -0.484788 36.911712 1924  1364  15.878333 1931  5.4 844 15.822858 520 15.955999
229 -0.478662 34.773589 1439  1335  20.912334 1449  5.76  884 20.831429 451 21.0256
170 -0.477636 37.800231 819 694 22.779667 792 6.62  329 22.606857 365 23.021601
1017  -0.474388 35.566009 2413  1408  14.608  2450  5.59  970 14.632  438 14.5744
1129  -0.472719 35.022396 1678  1569  19.287333 1690  5.5 1028  19.23657  541 19.3584
1170  -0.472634 37.078458 1758  1264  17.874001 1747  5.5 769 17.76 495 18.0336
1041  -0.471132 36.050113 1984  736 16.952999 1984  6.37  498 17.076572 238 16.779999
468 -0.469877 37.230457 1711  1529  18.003666 1712  5.5 957 17.879999 572 18.1768
1015  -0.468698 35.683408 2632  1250  13.472667 2630  5.62  850 13.515429 400 13.4128
234 -0.467894 34.231675 1255  1142  21.695667 1271  6.71  698 21.573143 444 21.867201
47  -0.46763  35.286046 2060  1684  17.535  2041  5.37  1133  17.461714 551 17.6376
1168  -0.465135 37.156099 1740  1445  17.675333 1773  5.43  888 17.564571 557 17.8304
220 -0.460744 34.81688  1429  1398  20.762333 1441  5.78  925 20.689714 473 20.864
228 -0.45515  34.703303 1387  1184  21.696667 1380  6.06  792 21.594286 392 21.84
1125  -0.452604 34.988881 1709  1536  19.907667 1702  5.51  1007  19.84343  529 19.997601
1169  -0.45076  37.118555 1813  1324  17.360666 1813  5.47  794 17.282286 530 17.4704
197 -0.450049 40.798302 113 391 27.700666 114 7.01  226 27.648001 165 27.774401
200 -0.449778 39.646143 147 351 28.647333 149 7.55  151 28.654856 200 28.636801
462 -0.449036 37.350726 1608  1631  18.064667 1627  5.57  1004  17.961714 627 18.208799
222 -0.448862 34.628526 1248  1163  22.056667 1250  6.27  781 21.950285 382 22.205601
196 -0.447093 40.241098 142 365 28.152  143 7.37  182 28.110857 183 28.2096
463 -0.446754 37.39854  1616  1657  18.044666 1632  5.53  1010  17.928572 647 18.207201
182 -0.446014 37.649854 1299  1205  20.143667 1303  5.62  601 20.019428 604 20.3176
1178  -0.442861 36.993897 1734  976 17.684  1705  5.8 569 17.613714 407 17.7824
1179  -0.442152 36.915122 1948  1195  16.065001 1924  5.49  721 16.037714 474 16.103201
367 -0.438092 35.063169 1858  1638  18.981333 1829  5.56  1074  18.929142 564 19.054399
348 -0.432731 35.129664 1763  1633  18.684  1799  5.6 1079  18.645144 554 18.7384
163 -0.431438 37.5122 1594  1582  18.115  1657  5.37  921 17.982285 661 18.3008
1042  -0.431332 36.004173 2104  814 16.076666 2104  6.36  560 16.212  254 15.8872
1188  -0.43102  36.81601  2339  1435  13.871667 2378  5.2 890 13.860572 545 13.8872
224 -0.43041  34.555473 1192  1127  22.525333 1187  6.36  748 22.392  379 22.712
218 -0.428734 34.852369 1439  1402  20.821667 1432  5.83  928 20.737715 474 20.939199
217 -0.425478 34.946669 1507  1497  20.213333 1564  5.74  984 20.144571 513 20.309601
1145  -0.425406 36.474431 2377  1014  14.034667 2370  5.98  664 14.099428 350 13.944
1255  -0.42261  38.946744 374 414 26.086666 374 7.23  139 26.016571 275 26.184799
347 -0.422192 35.193686 1820  1657  18.396  1824  5.58  1099  18.357714 558 18.4496
1182  -0.42085  36.943768 1815  1005  17.111334 1798  5.9 590 17.071428 415 17.1672
346 -0.419068 35.271853 1963  1741  17.568333 1958  5.36  1174  17.466286 567 17.711201
1019  -0.417662 35.800505 2941  1195  11.323667 2933  5.4 795 11.365143 400 11.2656
1172  -0.413736 37.144259 1915  1454  16.506332 1922  5.45  876 16.441715 578 16.5968
1143  -0.411544 36.576685 2793  1310  11.654333 2821  5.72  828 11.702857 482 11.5864
227 -0.402063 34.484865 1373  1266  21.690334 1352  6.42  817 21.545143 449 21.8936
1180  -0.399727 36.941117 1781  919 17.163334 1822  5.97  526 17.152  393 17.179199
1045  -0.398551 35.88702  2479  1072  14.375333 2469  5.74  730 14.497714 342 14.204
179 -0.398341 37.52697  1654  1749  17.794001 1677  5.14  1013  17.650858 736 17.9944
223 -0.395346 34.669802 1260  1166  21.966667 1263  6.25  788 21.850857 378 22.128799
1036  -0.392126 36.095519 1755  761 17.590332 1758  6.79  511 17.710285 250 17.4224
1404  3.949535  41.873928 219 243 29.402666 221 7.63  144 29.618286 99  29.1008
181 -0.388164 37.585527 1516  1462  19.269333 1509  5.35  784 19.166857 678 19.4128
549 -0.382544 34.904645 1470  1436  20.800333 1475  5.89  950 20.709143 486 20.928
344 -0.380131 35.266542 1934  1782  17.652334 1941  5.51  1209  17.52 573 17.837601
548 -0.376687 34.972464 1583  1555  20.118  1600  5.91  1022  20.044571 533 20.2208
225 -0.374147 34.542395 1230  1122  22.728333 1214  6.27  749 22.581715 373 22.933599
1274  -0.369307 37.692487 1294  1287  20.157667 1255  5.59  633 20.026285 654 20.3416
595 -0.369109 38.068201 683 587 23.185333 701 6.47  259 22.995428 328 23.4512
199 -0.364356 39.725652 237 352 28.070333 237 7.29  146 28.075428 206 28.0632
1012  -0.362435 35.660061 2704  1287  13.365666 2721  5.46  907 13.415428 380 13.296
350 -0.359818 35.172372 1926  1793  18.087667 1935  5.56  1207  17.998285 586 18.212801
1011  -0.359383 35.521935 2563  1485  14.458667 2558  5.55  1048  14.472  437 14.44
366 -0.357285 35.073334 1647  1620  19.691334 1636  5.68  1068  19.617144 552 19.7952
341 -0.355641 35.296256 1968  1792  17.421667 2010  5.5 1235  17.334286 557 17.544001
465 -0.354564 37.313476 2189  1815  15.037666 2198  5.21  1125  14.952572 690 15.1568
1035  -0.353252 36.146937 1884  755 16.791666 1885  6.52  514 16.934286 241 16.591999
1273  -0.352022 37.745357 1034  1074  21.019333 1032  5.9 521 20.856571 553 21.2472
1258  -0.347796 39.427536 280 353 27.753  276 7.32  136 27.749714 217 27.757601
1046  -0.346397 35.964957 2137  885 16.036333 2138  6.25  611 16.182285 274 15.832
1225  -0.343572 34.317802 1199  1067  22.431667 1192  6.54  679 22.299999 388 22.615999
1164  -0.343402 36.923602 1855  915 16.900333 1918  6.09  520 16.933144 395 16.854401
1155  -0.343387 36.395326 2292  790 14.92 2277  6.09  525 15.022285 265 14.7768
1270  -0.340341 37.846952 779 649 23.105667 724 6.93  302 22.930857 347 23.350399
550 -0.337161 34.840513 1185  1302  21.661667 1170  6.38  867 21.548  435 21.820799
345 -0.331813 35.264581 2043  1758  17.913666 2026  5.54  1207  17.827429 551 18.034401
912 -0.783025 37.1129 1378  1168  19.633333 1382  5.84  714 19.402857 454 19.955999
1157  -0.32571  36.339505 2381  869 14.297  2415  5.84  587 14.398857 282 14.1544
1271  -0.324361 37.6542 1383  1481  19.514334 1402  5.52  752 19.4  729 19.6744
1161  -0.323075 36.694137 3015  1357  10.020333 3027  5.13  832 10.069143 525 9.952
1356  0.842441  35.155202 1924  1057  18.020332 1923  5.69  799 18.041714 258 17.9904
1146  -0.315616 36.48666  2374  893 14.39 2374  5.97  588 14.501143 305 14.2344
1039  -0.31085  36.065083 1787  846 17.651333 1790  7.02  578 17.782286 268 17.468
546 -0.310655 34.915967 1154  1165  22.722666 1160  6.18  777 22.593143 388 22.903999
1031  -0.309871 36.07294  1801  846 17.651333 1789  6.79  578 17.782286 268 17.468
1038  -0.308192 36.053701 1794  846 17.651333 1799  7.13  578 17.782286 268 17.468
343 -0.304239 35.217435 1916  1778  17.953667 1910  5.53  1213  17.862286 565 18.0816
369 -0.303556 35.120246 1562  1417  20.737  1553  5.75  937 20.654285 480 20.8528
1021  -0.30248  35.73304  2653  1170  13.201  2674  5.65  811 13.257143 359 13.1224
1278  -0.301197 37.667342 1264  1286  20.306334 1287  5.52  628 20.170286 658 20.496799
1018  -0.300759 35.804338 2434  1086  14.456  2453  5.89  746 14.577143 340 14.2864
1032  -0.299572 36.085637 1792  839 17.521667 1795  6.68  570 17.650858 269 17.340799
1156  -0.299084 36.256922 2393  966 14.168333 2404  5.82  654 14.293715 312 13.9928
358 -0.294972 35.405972 2273  1580  16.487667 2214  5.54  1098  16.454857 482 16.5336
1030  -1.156997 36.94865  1537  822 19.837666 1543  6.74  497 19.712572 325 20.0128
1040  -0.293742 36.056018 1834  846 17.651333 1831  7.13  578 17.782286 268 17.468
1167  -0.29192  37.028627 1906  957 16.938334 1912  6.46  534 16.962856 423 16.904001
1365  0.560709  35.224594 2006  1081  17.681667 1997  5.82  802 17.654858 279 17.7192
1279  -0.288817 37.731538 1114  1181  20.861334 1135  5.83  568 20.700001 613 21.0872
1004  -0.288358 36.186215 1954  852 16.123333 1954  6.21  594 16.281143 258 15.9024
1150  -0.28549  36.586947 3492  1442  8.172 3497  5.67  874 8.230857  568 8.0896
1034  -0.281919 36.108734 1865  868 16.872334 1863  6.58  604 17.022285 264 16.662399
1227  -0.280343 34.291626 1197  1053  22.566334 1199  6.64  674 22.426285 379 22.7624
547 -0.278761 34.954955 1162  1147  22.979668 1163  6.31  760 22.850857 387 23.160002
1165  -0.278456 36.879251 2078  856 16.336334 2054  6.31  477 16.429714 379 16.205601
1162  -0.276876 37.138102 2214  1181  14.521  2205  5.68  634 14.530286 547 14.507999
1272  -0.273488 37.498108 2098  1790  15.198667 2135  5.07  1069  15.086286 721 15.356
1173  -0.271825 37.238645 2931  1679  11.214334 2929  5.15  986 11.208  693 11.2232
1013  -0.269788 35.682458 2698  1227  13.482667 2679  5.69  865 13.541715 362 13.4
1033  -0.269558 36.065437 1926  888 16.827667 1923  6.36  618 16.973143 270 16.624001
340 -0.26771  35.280719 1685  1542  19.324333 1774  5.62  1042  19.255428 500 19.420799
1048  -0.262034 35.927053 2094  931 16.338667 2092  6.45  646 16.486856 285 16.131201
1277  -0.255423 37.71357  1214  1181  20.861334 1195  5.66  568 20.700001 613 21.0872
1224  -0.255148 34.363961 1188  1087  22.441334 1182  6.7 704 22.292  383 22.6504
1001  -0.24707  36.202698 2143  970 15.386333 2138  5.83  685 15.541714 285 15.1688
596 -0.245673 38.331985 572 536 24.127001 579 6.99  217 23.984571 319 24.326401
1003  -0.233064 36.085926 2000  910 16.551332 1999  6.19  638 16.712  272 16.326401
1276  -0.230568 37.578047 1832  1953  16.564667 1794  4.88  1083  16.397142 870 16.7992
1280  -0.223016 37.745219 1115  1263  20.653334 1105  5.77  596 20.493143 667 20.8776
359 -0.222448 35.561351 2136  1244  15.858  2158  5.51  877 15.870857 367 15.84
553 -0.221431 34.991291 1159  1154  23.025  1158  6.21  762 22.893715 392 23.208801
1020  -0.221014 35.780393 2252  1087  15.535334 2251  5.54  763 15.614285 324 15.4248
1159  -0.214108 36.383036 2413  849 14.382  2428  5.77  579 14.523429 270 14.184
1002  -0.212305 36.151476 2003  893 16.394001 2009  6.16  628 16.558857 265 16.1632
551 -0.210814 34.90699  1146  1186  23.077999 1147  5.97  786 22.923429 400 23.294399
187 -0.205828 39.610788 239 337 28.014  241 7.6 140 28.017143 197 28.0096
1047  -0.203189 35.99499  1990  923 17.101999 1985  6.52  642 17.252571 281 16.891201
1163  -0.200643 36.755045 2259  839 15.254  2266  5.81  481 15.374857 358 15.0848
1158  -0.194235 36.23385  2641  1152  13.091001 2628  5.6 787 13.202857 365 12.934401
552 -0.18357  35.05648  1205  1206  22.585333 1208  6.13  795 22.471428 411 22.744801
1213  -0.930852 34.560374 1434  1468  20.542667 1451  5.56  898 20.465714 570 20.6504
797 -0.178789 37.612074 1675  1851  17.805666 1685  5.36  932 17.621143 919 18.063999
796 -0.178114 37.700561 1212  1408  20.215  1226  5.59  665 20.073715 743 20.4128
362 -0.167648 35.362762 1867  1445  19.787666 1843  5.66  976 19.704  469 19.9048
555 -0.164614 34.849311 1146  1234  23.026001 1147  6.25  810 22.860571 424 23.257599
1000  -0.164521 36.132408 1990  1030  16.011667 1960  6.08  745 16.172571 285 15.7864
1051  -0.1604 35.872367 1860  958 17.775  1860  6.48  658 17.843428 300 17.679199
1211  -0.86107  34.541535 1438  1453  20.960333 1436  5.64  898 20.883429 555 21.068001
1010  -0.149851 35.664901 2548  1147  14.467333 2518  5.29  823 14.486857 324 14.44
1226  -0.148601 34.338048 1237  1198  22.462999 1240  6.55  775 22.326857 423 22.653601
1452  -0.147855 37.94214  636 595 23.459  640 6.65  271 23.280571 324 23.708799
1151  -0.141834 36.280566 2775  1170  12.388  2770  5.51  787 12.491428 383 12.2432
364 -0.140579 35.498048 2352  1295  16.204332 2377  5.47  914 16.191999 381 16.2216
363 -0.138991 35.43335  1979  1354  17.799334 1953  5.67  934 17.750856 420 17.867201
1282  -0.133502 38.111505 572 549 23.743334 574 6.58  235 23.568571 314 23.988001
529 -0.133234 34.74549  1140  1277  22.764999 1142  5.95  837 22.604572 440 22.989599
559 -0.132412 34.467597 1231  1239  22.693001 1175  6.19  812 22.543428 427 22.902399
365 -0.131039 35.29692  1674  1498  19.406334 1686  5.6 1019  19.323429 479 19.5224
1223  -0.129343 34.409101 1204  1203  22.612333 1216  6.06  785 22.473715 418 22.8064
1154  -0.126034 36.376697 2368  902 14.324667 2370  5.88  622 14.491428 280 14.0912
556 -0.124094 34.524973 1170  1373  22.410667 1171  6.35  899 22.252001 474 22.632801
794 -0.123743 37.709382 1169  1383  20.623667 1156  5.72  639 20.44857  744 20.868799
534 -0.122938 34.846466 1148  1306  22.954  1149  6.31  859 22.787428 447 23.187201
622 -0.122798 36.908541 1840  769 16.754334 1841  6.68  442 16.908571 327 16.538401
545 -0.121869 34.925536 1160  1223  22.802334 1161  6.08  802 22.665142 421 22.9944
360 -0.119056 35.562838 2333  1165  14.935  2336  5.63  843 14.972  322 14.8832
528 -0.115693 34.773848 1142  1389  22.950333 1146  6.3 911 22.777714 478 23.191999
533 -0.114428 34.801307 1150  1310  23.046  1152  6.22  857 22.874857 453 23.285601
798 -0.113758 37.804526 948 913 21.957333 955 5.95  431 21.758858 482 22.235199
795 -0.111266 37.526877 2465  1477  12.730667 2462  5.16  825 12.721143 652 12.744
526 -0.110262 34.756753 1179  1389  22.950333 1171  5.96  911 22.777714 478 23.191999
1052  -0.109173 36.148664 2075  1083  16.153  1968  6.09  784 16.305714 299 15.9392
539 -0.106471 34.639751 1202  1329  22.759666 1197  6.14  870 22.573713 459 23.02
531 -0.099404 34.771174 1158  1389  22.950333 1180  6.35  911 22.777714 478 23.191999
535 -0.096969 34.785413 1155  1389  22.950333 1155  6.41  911 22.777714 478 23.191999
557 -0.096509 34.567362 1272  1400  22.387001 1274  6.15  916 22.220572 484 22.620001
1212  -0.803011 34.498499 1304  1424  21.334999 1300  5.9 881 21.254286 543 21.448
525 -0.089889 34.777445 1174  1389  22.950333 1172  6.52  911 22.777714 478 23.191999
19  -0.089583 35.706128 2636  1178  13.759  2645  5.41  846 13.792  332 13.7128
16  -0.089344 35.7829 2189  1118  14.568  2220  5.36  792 14.599999 326 14.5232
541 -0.083759 35.148512 1284  1250  22.289  1282  5.98  830 22.193714 420 22.4224
1214  -0.841236 34.501103 1360  1453  20.960333 1323  5.83  898 20.883429 555 21.068001
536 -0.07992  34.698919 1153  1488  22.167667 1160  6.24  968 21.977715 520 22.433599
527 -0.076772 34.782493 1171  1457  22.521  1179  6.52  950 22.335428 507 22.7808
530 -0.075275 34.765519 1160  1457  22.521  1157  6.3 950 22.335428 507 22.7808
1160  -0.074301 37.084157 2078  922 15.287  2069  6.02  537 15.433143 385 15.0824
543 -0.064838 34.907798 1187  1324  22.625668 1194  6.21  868 22.461714 456 22.8552
799 -0.062897 37.261932 3148  1626  9.064667  3163  5.37  953 9.098286  673 9.0176
1215  -0.062793 34.062705 1156  910 22.505333 1154  6.03  570 22.401714 340 22.6504
765 -0.062297 37.838955 896 868 22.159  902 6.33  407 21.968571 461 22.4256
540 -0.060526 34.626431 1351  1492  22.057667 1289  6.04  972 21.869143 520 22.3216
558 -0.056035 34.502618 1342  1578  21.662001 1347  5.77  1027  21.500572 551 21.888
1284  -0.054166 37.969384 709 629 23.318001 712 6.86  287 23.146858 342 23.5576
186 -0.050523 39.287095 265 324 27.515667 264 7.52  128 27.496  196 27.5432
1152  -0.048714 36.302646 2505  1062  13.421667 2504  5.55  734 13.562858 328 13.224
1147  -0.985632 38.102811 942 767 21.757334 938 6.36  315 21.569714 452 22.02
1049  -0.218716 35.159043 1353  1354  21.511667 1370  6.19  900 21.414858 454 21.6472
361 -0.042754 35.523793 2476  1250  13.997666 2490  5.19  911 13.985714 339 14.0144
537 -0.036906 34.719634 1465  1756  20.756332 1459  5.9 1141  20.590857 615 20.988001
620 -0.035787 36.662222 2129  749 15.834666 2128  6.76  455 15.967428 294 15.6488
1084  -0.034013 35.370274 2025  1536  17.595333 2033  5.37  1081  17.563429 455 17.639999
772 -0.029975 37.471364 3055  1335  11.521  3015  5.73  726 11.570857 609 11.4512
771 -0.028423 37.675573 1434  1585  19.714001 1431  5.48  732 19.534285 853 19.965599
773 -0.027752 37.775274 1083  1235  21.343  1054  5.93  577 21.166286 658 21.590401
1220  -0.02631  34.438111 1299  1650  22.008333 1301  5.93  1083  21.874285 567 22.195999
1153  -0.02368  36.380437 2380  960 14.155666 2381  5.83  667 14.304571 293 13.9472
532 -0.023641 34.784238 1221  1586  21.600334 1232  5.97  1036  21.426287 550 21.844
538 -0.023127 34.615023 1434  1734  20.944334 1466  5.62  1115  20.774286 619 21.1824
191 -0.022582 39.829637 201 332 28.232666 202 7.74  148 28.247999 184 28.211201
1216  -0.018202 34.114691 1190  955 22.405334 1184  6.28  603 22.301714 352 22.5504
190 -0.01691  40.715771 128 354 28.149  129 7.58  185 28.128  169 28.1784
1083  -0.016559 35.259447 1483  1465  20.455334 1519  5.73  998 20.381714 467 20.558399
1081  -0.015589 35.039394 1556  1588  20.479668 1596  5.65  1058  20.350857 530 20.66
1380  -0.012179 34.563101 1459  1701  20.994333 1472  5.58  1091  20.829714 610 21.2248
1053  -0.00756  36.2031 23302 1035  15.524333 2302  5.699 749 15.679426 286 15.307
###################################################################################################################

ward
1321
1337
1325
1338
1335
719
758
757
728
715
1322
727
717
1336
716
725
733
1333
722
740
1326
1332
724
731
755
742
753
752
1314
739
750
1410
760
726
1334
1409
1407
730
759
1318
751
1313
743
721
720
1408
1315
754
749
1311
1406
1447
756
1317
735
1411
1312
1399
1412
1331
1398
1310
761
745
1394
1327
763
1320
1424
1396
1395
764
1401
762
1329
1199
1328
1427
1400
1421
1403
1426
1432
1330
746
1425
1397
1405
1430
1198
1197
1442
1428
1435
1196
1441
747
257
1418
1319
1463
1429
30
1437
1436
1440
1191
1431
1439
1433
1414
1434
1456
155
1292
1416
1303
156
1290
1201
1302
162
256
1288
1202
1294
25
1438
1291
157
1195
1293
28
1301
1193
1286
27
1308
1190
1306
1304
93
1289
1285
1287
1299
1307
158
160
1300
1297
1204
1296
1305
1200
1472
7
89
263
1192
1298
91
1417
1362
88
1471
1351
29
90
75
78
24
212
102
145
1353
101
79
98
76
1357
99
147
65
77
96
94
8
1469
1361
95
97
64
87
109
11
105
80
1466
103
137
63
258
71
9
86
60
108
1354
148
136
66
1358
84
104
303
146
138
62
59
1366
1364
1368
1367
1415
141
67
626
68
107
1355
143
15
131
72
1352
140
313
211
139
631
302
106
61
144
56
1070
1342
779
1340
1075
3
1073
2
782
130
261
58
57
1348
1343
153
4
132
151
314
1413
780
125
330
1074
321
311
1072
783
1071
129
255
317
318
128
207
316
126
13
124
1341
624
210
778
312
1345
5
320
315
117
1462
1347
260
114
777
149
800
319
332
127
327
336
116
115
118
322
806
1076
803
326
1344
781
333
305
122
1062
119
308
307
623
209
154
632
123
6
14
335
304
1064
325
339
1229
150
309
1350
1228
289
625
21
292
788
630
1061
193
306
296
334
338
787
328
1339
807
633
1233
337
1069
1231
290
152
785
1067
805
1230
1234
627
188
294
1063
801
291
1232
300
1068
121
295
192
1349
1377
1375
183
784
768
297
22
1384
298
184
786
301
1388
1077
1066
766
111
629
809
775
1210
1219
1079
1385
1055
1054
17
1376
1389
1222
804
1387
331
1386
1370
1206
1
23
793
1369
802
1205
1078
18
1371
791
1217
185
1209
329
1391
1050
1149
789
1372
1383
1373
1082
808
1207
1390
189
792
790
1381
112
1058
1057
1378
1392
770
1374
1379
1382
20
621
619
1060
1283
1208
1393
1148
609
606
617
616
618
615
607
610
611
612
604
613
869
870
867
601
866
868
605
874
871
879
878
875
854
862
852
851
876
861
858
855
853
860
877
857
1448
863
856
865
864
859
458
444
457
442
1246
603
456
459
431
441
443
602
1236
600
430
1247
440
432
436
427
437
1237
434
1243
438
425
426
1244
1239
1245
435
1240
1238
1254
1251
1248
1252
1250
1242
428
433
439
1241
1249
450
451
453
452
446
448
283
1253
447
449
281
445
280
691
689
279
1269
1266
692
1268
575
690
267
1267
637
639
695
1264
698
642
694
643
696
271
266
641
635
577
697
638
1265
693
285
703
268
578
702
699
269
264
707
287
1105
634
704
701
700
580
685
636
708
687
688
570
576
579
205
686
1261
653
270
1113
711
652
712
204
571
568
713
1262
673
705
272
1263
677
655
574
656
669
670
273
569
564
675
567
561
657
681
678
1114
648
276
278
206
275
647
1260
645
572
274
817
1089
966
969
277
945
560
942
941
991
968
944
644
961
943
963
960
935
816
962
931
965
565
989
922
971
646
921
583
972
925
919
954
923
949
1092
990
951
918
994
916
970
920
948
953
928
917
402
933
680
992
952
950
924
926
993
998
667
929
995
947
927
946
978
668
815
977
930
999
1363
818
403
1449
936
940
976
404
392
959
988
987
958
985
819
937
562
405
997
938
939
822
986
676
996
982
389
388
203
956
955
395
1459
1096
957
1093
665
419
983
821
1461
979
391
406
390
1458
397
581
980
1112
396
981
1095
825
682
394
826
399
398
416
386
664
824
666
384
415
393
418
843
683
413
1099
1104
380
414
840
385
1235
842
412
422
829
599
383
628
420
841
598
382
423
379
387
838
684
1090
845
1094
195
1295
590
1091
374
381
407
839
832
847
883
410
588
1087
377
1257
1025
1097
827
659
1086
411
886
882
849
831
597
375
41
408
661
370
660
376
1100
850
44
846
662
910
1088
522
1256
491
890
885
587
38
881
490
911
833
523
1098
488
889
1028
489
372
371
45
837
586
486
888
54
848
517
409
514
896
887
1107
1138
39
518
892
481
485
900
43
484
520
174
516
909
36
591
898
589
1115
1110
830
1027
1102
177
519
1023
37
884
907
243
515
482
1142
244
510
32
53
40
198
1024
508
1137
834
1118
903
34
899
512
835
524
494
1124
1029
511
483
904
476
902
175
35
1109
173
906
509
242
1120
250
1119
897
55
893
472
31
51
497
836
894
33
475
474
52
495
1007
1101
913
901
513
498
249
895
1122
469
915
176
507
241
1123
353
1132
50
506
1135
1136
471
496
1014
354
470
1221
503
1131
1043
477
1117
1174
171
914
593
1103
216
1016
1177
473
504
214
1218
1116
48
1183
356
1130
594
215
172
1175
502
500
351
1005
501
1128
357
235
213
466
1184
1176
592
232
1185
478
1259
167
499
49
1141
1127
246
1139
1171
1186
247
352
1133
230
1126
460
1044
166
165
231
46
479
1144
233
467
1187
355
1008
461
164
1006
202
219
180
1189
229
170
1017
1129
1170
1041
468
1015
234
47
1168
220
228
1125
1169
197
200
462
222
196
463
182
1178
1179
367
348
163
1042
1188
224
218
217
1145
1255
347
1182
346
1019
1172
1143
227
1180
1045
179
223
1036
1404
181
549
344
548
225
1274
595
199
1012
350
1011
366
341
465
1035
1273
1258
1046
1225
1164
1155
1270
550
345
912
1157
1271
1161
1356
1146
1039
546
1031
1038
343
369
1021
1278
1018
1032
1156
358
1030
1040
1167
1365
1279
1004
1150
1034
1227
547
1165
1162
1272
1173
1013
1033
340
1048
1277
1224
1001
596
1003
1276
1280
359
553
1020
1159
1002
551
187
1047
1163
1158
552
1213
797
796
362
555
1000
1051
1211
1010
1226
1452
1151
364
363
1282
529
559
365
1223
1154
556
794
534
622
545
360
528
533
798
795
526
1052
539
531
535
557
1212
525
19
16
541
1214
536
527
530
1160
543
799
1215
765
540
558
1284
186
1152
1147
1049
361
537
620
1084
772
771
773
1220
1153
532
538
191
1216
190
1083
1081
1380
1053
#################################################################################################################
WARD 
#################################################################################################################
ward_id ward_name county  subcounty
1472  Sinoko  30  293
1471  Nzoia 30  293
1469  Sango 30  293
1468  Likuyani  30  293
1467  Embobut Ward  5 32
1466  Lugari  3 17
1465  Vyulya  1 137
1464  Mwala 1 137
1463  Riwo  47  288
1462  Kinna 19  53
1461  Gatongora 28  85
1459  Mwihoko 28  85
1458  Kahawa Wendani  28  85
1457  Kahawa Sukari 28  85
1456  Keiyo 32  262
1455  Kebaroti  42  165
1454  Kinamba 36  128
1452  Marimanti 21  258
1451  Suba North  45  245
1450  Barani  12  92
1449  Ngei  9 197
1448  Kasemeni  11  122
1447  Elwak North 17  149
1443  Weiwei  47  290
1442  Sekerr  47  290
1441  Masool  47  290
1440  Lomut 47  290
1439  Tapach  47  289
1438  Lelan 47  289
1437  Chepareria  47  289
1436  Batei 47  289
1435  Sook  47  288
1434  Siyoi 47  288
1433  Mnagei  47  288
1432  Lokori/Kochodin 47  288
1431  Kapenguria  47  288
1430  Endugh  47  288
1429  Suam  47  287
1428  Kodich  47  287
1427  Kiwawa  47  287
1426  Kasei 47  287
1425  Kapchok 47  287
1424  Alale 47  287
1423  Hadado/Athibohol  47  286
1422  Ganyure/Wagalla 47  286
1421  Arbajahan 16  286
1420  Adamasajide 16  286
1419  Lagboghol South 16  285
1418  Ibrahim Ure 16  285
1417  Habasswein  16  285
1416  Diif  16  285
1415  Dadaja Bulla  16  285
1414  Burder  16  285
1413  Benane  16  285
1412  Malkagufu 16  284
1411  Korondile 16  284
1410  Gurar 16  284
1409  Godoma  16  284
1408  Danaba  16  284
1407  Bute  16  284
1406  Batalu  16  284
1405  Wagberi 16  283
1404  Township  16  283
1403  Khorof/Harar  16  283
1402  Barwago 16  283
1401  Wargadud  16  282
1400  Tarbaj  16  282
1399  Sarman  16  282
1398  Elben 16  282
1397  Lakoley South/Basir 16  281
1396  Elnur/Tula Tula 16  281
1395  Eldas 16  281
1394  Della 16  281
1393  South Maragoli  46  280
1392  Mungoma 46  280
1391  Lugaga-Wamuluma 46  280
1390  Central Maragoli  46  280
1389  Wodanga 46  279
1388  West Sabatia  46  279
1387  North Maragoli  46  279
1386  Lyaduywa/Izava  46  279
1385  Chavakali 46  279
1384  Busali  46  279
1383  Wemilabi  46  278
1382  Mwibona 46  278
1381  Luanda Township 46  278
1380  Luanda South  46  278
1379  Emabungo  46  278
1378  Tambua  46  277
1377  Shiru 46  277
1376  Shamakhokho 46  277
1375  Muhudu  46  277
1374  Jepkoyai  46  277
1373  Gisambai  46  277
1372  Banja 46  277
1371  West Bunyore  46  276
1370  North East Bunyore  46  276
1369  Central Bunyore 46  276
1368  Tapsagoi  33  275
1367  Ngenyilel 33  275
1366  Kiplombe  33  275
1365  Kapsaos 33  275
1364  Kamagut 33  275
1363  Huruma  33  275
1362  Ziwa  33  274
1361  Soy 33  274
1360  Segero/Barsombe 33  274
1359  MoiS Bridge 33  274
1358  Kuinet/Kapsuswa 33  274
1357  Kipsomba  33  274
1356  Kapkures  33  274
1355  Tembelio  33  273
1354  Sergoit 33  273
1353  Moiben  33  273
1352  Kimumu  33  273
1351  Karuna/Meibeki  33  273
1350  Tulwet/Chiyat 33  272
1349  Tarakwa 33  272
1348  Racecourse  33  272
1347  Cheptiret/Kipchamo  33  272
1346  Simat/Kapseret  33  271
1345  Ngeria  33  271
1344  Megun 33  271
1343  Langas  33  271
1342  Kipkenyo  33  271
1341  Kaptagat  33  270
1340  Kapsoya 33  270
1339  Ainabkoi/Olare  33  270
1338  Songot  29  269
1337  Nanaam  29  269
1336  Lopur 29  269
1335  Lokichoggio 29  269
1334  Letea 29  269
1333  Kalobeyei 29  269
1332  Kakuma  29  269
1331  Lokichar  29  268
1330  Lobokat 29  268
1329  Katilu  29  268
1328  Kaputir 29  268
1327  Kalapata  29  268
1326  Nakalale  29  267
1325  Lapur 29  267
1324  Lake Zone 29  267
1323  Kibish  29  267
1322  Kaeris  29  267
1321  Kaaleng/Kaikor  29  267
1320  Katilia 29  266
1319  Kapedo/Napeitom 29  266
1318  Lodwar Township 29  265
1317  Kerio Delta 29  265
1316  KangAtotha  29  265
1315  Kanamkemer  29  265
1314  Kalokol 29  265
1313  Turkwel 29  264
1312  Lokiriama/Lorengippi  29  264
1311  Loima 29  264
1310  Kotaruk/Lobei 29  264
1308  Tuwani  32  263
1307  Saboti  32  263
1306  Matisi  32  263
1305  Machewa 32  263
1304  Kinyoro 32  263
1303  Kwanza  32  262
1302  Kapomboi  32  262
1301  Bidii 32  262
1300  Waitaluk  32  261
1299  Sirende 32  261
1298  Sikhendu  32  261
1297  Nabiswa 32  261
1296  Kiminini  32  261
1295  Hospital  32  261
1294  Matumbei  32  260
1293  Endebess  32  260
1292  Chepchoina  32  260
1291  Sitatunga 32  259
1290  Sinyerere 32  259
1289  Motosiet  32  259
1288  Makutano  32  259
1287  Kaplamai  32  259
1286  Cherangany/Suwerwa  32  259
1285  Chepsiro/Kiptoror 32  259
1284  Nkondi  21  258
1283  Mukothima 21  258
1282  Gatunga 21  258
1281  Chiakariga  21  258
1280  Mwimbi  21  257
1279  Muthambi  21  257
1278  Mitheru 21  257
1277  Ganga 21  257
1276  Chogoria  21  257
1274  Mugwe 21  256
1273  Mariani 21  256
1272  Magumoni  21  256
1271  Karingani 21  256
1270  Igambangombe 21  256
1269  Kipini West 13  255
1268  Kipini East 13  255
1267  Garsen West 13  255
1266  Garsen South  13  255
1265  Garsen North  13  255
1264  Garsen Central  13  255
1263  Wayu  13  254
1262  Mikinduni 13  254
1261  Kinakomba 13  254
1260  Chewani 13  254
1259  Sala  13  253
1258  Madogo  13  253
1257  Hirimani  13  253
1256  Chewele 13  253
1255  Bangale 13  253
1254  Wundanyi/Mbale  15  252
1253  Wumingu/Kishushe  15  252
1252  Werugha 15  252
1251  Mwanda/Mgange 15  252
1250  Sagala  15  251
1249  Ngolia  15  251
1248  Mbololo 15  251
1247  Marungu 15  251
1246  Kasigau 15  251
1245  Kaloleni  15  251
1244  Mboghoni  15  250
1243  Mata  15  250
1242  Mahoo 15  250
1241  Chala 15  250
1240  Bomani  15  250
1239  Wusi/Kishamba 15  249
1238  Ronge 15  249
1237  Mwatate 15  249
1236  Chawia  15  249
1235  Bura  15  249
1234  Ugunja  15  248
1233  Sigomere  45  248
1232  Sidindi 45  248
1231  West Ugenya 45  247
1230  Ukwala  45  247
1229  North Ugenya  45  247
1228  East Ugenya 45  247
1227  West Uyoma  45  246
1226  West Asembo 45  246
1225  South Uyoma 45  246
1224  North Uyoma 45  246
1223  East Asembo 45  246
1222  Yala Township 45  245
1221  West Gem  45  245
1220  South Gem 45  245
1219  North Gem 45  245
1218  East Gem  45  245
1217  Central Gem 45  245
1216  Yimbo East  45  244
1215  West Yimbo  45  244
1214  West Sakwa  45  244
1213  South Sakwa 45  244
1212  North Sakwa 45  244
1211  Central Sakwa 45  244
1210  West Alego  45  243
1209  Usonga  45  243
1208  South East Alego  45  243
1207  Siaya Township  45  243
1206  North Alego 45  243
1205  Central Alego 45  243
1204  Suguta Marmar 31  242
1203  Poro  31  242
1202  Maralal 31  242
1201  Loosuk  31  242
1200  Lodokejek 31  242
1199  Nyiro 31  241
1198  Ndoto 31  241
1197  Nachola 31  241
1196  El-Barta  31  241
1195  Baawa 31  241
1194  Angata Nanyokie 31  241
1193  Waso  31  240
1192  Wamba West  31  240
1191  Wamba North 31  240
1190  Wamba East  31  240
1189  Wamagana  25  239
1188  Dedan Kimathi 25  239
1187  Aguthi-Gaaki  25  239
1186  Mahiga  25  238
1185  Karima  25  238
1184  Iria-Ini  25  238
1183  Chinga  25  238
1182  Rware 25  237
1181  RuringU 25  237
1180  Kiganjo/Mathari 25  237
1179  Kamakwa/Mukaro  25  237
1178  Gatitu/Muruguru 25  237
1177  Rugi  25  236
1176  Mukurwe-Ini West  25  236
1175  Mukurwe-Ini Central 25  236
1174  Gikondi 25  236
1173  Ruguru  25  235
1172  Magutu  25  235
1171  Konyu 25  235
1170  Kirimukuyu  25  235
1169  Karatina Town 25  235
1168  Iriaini 25  235
1167  Thegu River 25  234
1166  Naromoru Kiamathaga 25  234
1165  Mwiyogo/Endarasha 25  234
1164  Mweiga  25  234
1163  Mugunda 25  234
1162  Kabaru  25  234
1161  Gatarakwa 25  234
1160  Gakawa  25  234
1159  Rurii 24  233
1158  Mirangine 24  233
1157  Karau 24  233
1156  Kanjuiri Range  24  233
1155  Kaimbaga  24  233
1154  Weru  24  232
1153  Gatimu  24  232
1152  Gathanji  24  232
1151  Charagita 24  232
1150  Shamata 24  231
1149  Leshau/Pondo  24  231
1148  Kiritta 24  231
1147  Central 24  231
1146  Wanjohi 24  230
1145  Kipipiri  24  230
1144  Githioro  24  230
1143  Geta  24  230
1142  Nyakio  24  229
1141  North Kinangop  24  229
1140  NjabiniKiburu 24  229
1139  Murungaru 24  229
1138  Magumu  24  229
1137  Githabai  24  229
1136  Gathara 24  229
1135  Engineer  24  229
1134  Township  44  228
1133  Nyamaiya  44  228
1132  Bosamaro  44  228
1131  Bonyamatuta 44  228
1130  Bogichora 44  228
1129  Magwagwa  44  227
1128  Itibo 44  227
1127  Ekerenyo  44  227
1126  Bomwagamo 44  227
1125  Bokeira 44  227
1124  Rigoma  44  226
1123  Manga 44  226
1122  Magombo 44  226
1121  Kemera  44  226
1120  Gesima  44  226
1119  Gachuba 44  226
1118  Nyansiongo  44  225
1117  Mekenene  44  225
1116  Kiabonyoru  44  225
1115  Esise 38  225
1114  Siana 38  224
1113  Naikarra  38  224
1112  Mara  38  224
1111  Ilmotiok  38  224
1110  Sogoo 38  223
1109  Sagamian  38  223
1108  OlolulungA  38  223
1107  Melelo  38  223
1106  Majimoto/Naroosura  38  223
1105  Loita 38  223
1104  Ildamat 38  223
1103  Olposimoru  38  222
1102  Olorropil 38  222
1101  Olokurto  38  222
1100  Nkareta 38  222
1099  Narok Town  38  222
1098  Melili  38  222
1097  Suswa 38  221
1096  Mosiro  38  221
1095  Keekonyokie 38  221
1094  Shankoe 38  220
1093  Lolgorian 38  220
1092  Kimintet  38  220
1091  Kilgoris Central  38  220
1090  Keyian  38  220
1089  Angata Barikoi  38  220
1088  Ololmasani  38  219
1087  Mogondo 38  219
1086  Kapsasian 38  219
1085  Ilkerin 38  219
1084  Tinderet  34  218
1083  Songhor/Soba  34  218
1082  Kapsimotwo  34  218
1081  Chemelil/Chemase  34  218
1080  OlLessos  34  217
1079  Nandi Hills 34  217
1078  Kapchorua 34  217
1077  Chepkunyuk  34  217
1076  Sangalo/Kebulonik 34  216
1075  Ndalat  34  216
1074  Kurgung/Surungai  34  216
1073  Kipkaren  34  216
1072  Kabiyet 34  216
1071  Kabisaga  34  216
1070  Chepterwai  34  216
1069  Kilibwoni 34  215
1068  Kapsabet  34  215
1067  Kapkangani  34  215
1066  Chepkumia 34  215
1065  Lelmoko/ngechek 34  214
1064  Kosirai 34  214
1063  Kiptuiya  34  214
1062  Kaptel/Kamoiywo 34  214
1061  Chemundu/Kapng'etunyi 34  214
1060  Terik 34  213
1059  Koyo-Ndurio 34  213
1058  Kobujoi 34  213
1057  Kemeloi-Maraba  34  213
1056  Kaptumo-Kaboi 34  213
1055  Kabwareng 34  213
1054  Waseges 37  212
1053  Subukia 37  212
1052  Kabazi  37  212
1051  Visoi 37  211
1050  Solai 37  211
1049  Soin  37  211
1048  Mosop 37  211
1047  Menengai West 37  211
1046  Njoro 37  210
1045  Nessuit 37  210
1044  Mauche  37  210
1043  Mau Narok 37  210
1042  Lare  37  210
1041  Kihingo 37  210
1040  Shaabab 37  209
1039  Rhoda 37  209
1038  Kaptembwo 37  209
1037  Kapkures  37  209
1036  Barut 37  209
1035  Nakuru East 37  208
1034  Menengai  37  208
1033  London  37  208
1032  Kivumbini 37  208
1031  Flamingo  37  208
1030  Biashara  37  208
1029  Viwandani 37  207
1028  Olkaria 37  207
1027  Naivasha East 37  207
1026  Maiella 37  207
1025  Mai Mahiu 37  207
1024  Lake View 37  207
1023  Hells Gate  37  207
1022  Biashara  37  207
1021  Turi  37  206
1020  Molo  37  206
1019  Mariashoni  37  206
1018  Elburgon  37  206
1017  Tinet 37  205
1016  Kiptagich 37  205
1015  Keringet  37  205
1014  Amalo 37  205
1013  Sirikwa 37  204
1012  Nyota 37  204
1011  Kiptororo 37  204
1010  Kamara  37  204
1009  Murindati 37  203
1008  Mbaruk/Eburu  37  203
1007  Malewa West 37  203
1006  Gilgil  37  203
1005  Elementaita 37  203
1004  Lanet/Umoja 37  202
1003  Kiamaina  37  202
1002  Kabatini  37  202
1001  Dundori 37  202
1000  Bahati  37  202
999 Parklands/Highridge 9 201
998 Mountain View 9 201
997 Kitisuru  9 201
996 Karura  9 201
995 Kangemi 9 201
994 Ziwani/Kariokor 9 200
993 Pangani 9 200
992 Ngara 9 200
991 Nairobi South 9 200
990 Nairobi Central 9 200
989 Landimawe 9 200
988 Utalii  9 199
987 Mathare North 9 199
986 Lucky Summer  9 199
985 Korogocho 9 199
984 Baba Dogo 9 199
983 Zimmerman 9 198
982 Roysambu  9 198
981 Kahawa West 9 198
980 Kahawa  9 198
979 Githurai  9 198
978 Mlango Kubwa  9 197
977 Mabatini  9 197
976 Kiamaiko  9 197
975 Huruma  9 197
974 Hospital  9 197
973 Viwandani 9 196
972 Maringo/Hamza 9 196
971 Makongeni 9 196
970 Harambee  9 196
969 South C 9 195
968 Nairobi West  9 195
967 Mugumu-Ini  9 195
966 Karen 9 195
965 Woodley/Kenyatta Golf Course  9 194
964 Sarangombe  9 194
963 Nyayo Highrise  9 194
962 Makina  9 194
961 Lindi 9 194
960 Laini Saba  9 194
959 Ruai  9 193
958 Njiru 9 193
957 Mwiki 9 193
956 Kasarani  9 193
955 Clay City 9 193
954 Pumwani 9 192
953 Eastleigh South 9 192
952 Eastleigh North 9 192
951 California  9 192
950 Airbase 9 192
949 Umoja Ii  9 191
948 Umoja I 9 191
947 Mowlem  9 191
946 Kariobangi South  9 191
945 Pipeline  9 190
944 Kware 9 190
943 Kwa Reuben  9 190
942 Kwa Njenga  9 190
941 Imara Daima 9 190
940 Kariobangi North  9 190
939 Dandora Area Iv 9 189
938 Dandora Area Iii  9 189
937 Dandora Area Ii 9 189
936 Dandora Area I  9 189
935 Utawala 9 188
934 Upper Savannah  9 188
933 Mihango 9 188
932 Lower Savannah  9 188
931 Embakasi  9 188
930 Matopeni/Spring Valley  9 187
929 Komarock  9 187
928 Kayole South  9 187
927 Kayole North  9 187
926 Kayole Central  9 187
925 Waithaka  9 186
924 Uthiru/Ruthimitu  9 186
923 Riruta  9 186
922 Ngando  9 186
921 Mutu-Ini  9 186
920 Kawangware  9 186
919 Kabiro  9 186
918 Kilimani  9 185
917 Kileleshwa  9 185
916 Gatina  9 185
915 Kiru  27  184
914 Kamacharia  27  184
913 Gitugi  27  184
912 Nginda  27  183
911 Makuyu  27  183
910 Kimorori/Wempa  27  183
909 Kambiti 27  183
908 Kamahuha  27  183
907 Ichagaki  27  183
906 Wangu 27  182
905 Township  27  182
904 Murarandia  27  182
903 Mugoiri 27  182
902 Mbiri 27  182
901 Gaturi  27  182
900 Muthithi  27  181
899 Kinyona 27  181
898 Kigumo  27  181
897 Kangari 27  181
896 Kahumbu 27  181
895 Rwathia 27  180
894 Muguru  27  180
893 Kanyenya-Ini  27  180
892 Ruchu 27  179
891 NgAraria  27  179
890 Muruka  27  179
889 Kagundu-Ini 27  179
888 Ithiru  27  179
887 Gaichanjiru 27  179
886 Mugumo-Ini  27  178
885 Kihumbu-Ini 27  178
884 Kariara 27  178
883 Kakuzi/Mitubiri 27  178
882 Ithanga 27  178
881 Gatanga 27  178
880 Ziwa La Ngombe  10  177
879 Mkomani 10  177
878 Kongowea  10  177
877 Kadzandani  10  177
876 Frere Town  10  177
875 Tudor 10  176
874 Tononoka  10  176
873 Ganjoni-shimanzi  10  176
872 Mji Wa Kale/Makadara  10  176
871 Majengo 10  176
870 Timbwani  10  175
869 Shika Adabu 10  175
868 Mtongwe 10  175
867 Likoni  10  175
866 Bofu  10  175
865 Shanzu  10  174
864 Mwakirunge  10  174
863 Mtopanga  10  174
862 Mjambere  10  174
861 Magogoni  10  174
860 Junda 10  174
859 Bamburi 10  174
858 Miritini  10  173
857 Mikindani 10  173
856 Jomvu Kuu 10  173
855 Port Reitz  10  172
854 Kipevu  10  172
853 Changamwe 10  172
852 Chaani  10  172
851 Airport 10  172
850 West Kanyamkago 42  171
849 South Kanyamkago  42  171
848 North Kanyamkago  42  171
847 East Kanyamkago 42  171
846 Central Kanyamkago  42  171
845 Wiga  42  170
844 Wasweta II  42  170
843 Wasimbete 42  170
842 Ragana-Oruba  42  170
841 Suna Central  42  169
840 Kwa 42  169
839 Kakrao  42  169
838 God Jope  42  169
837 South Kamagambo 42  168
836 North Kamagambo 42  168
835 East Kamagambo  42  168
834 Central Kamagambo 42  168
833 North Kadem 42  167
832 Muhuru  42  167
831 Macalder/Kanyarwanda  42  167
830 Kanyasa 42  167
829 Kaler 42  167
828 KachienG  42  167
827 Got Kachola 42  167
826 Tagare  42  166
825 Nyamosense/Komosoko 42  166
824 Masaba  42  166
823 Makerero  42  166
822 Isibania  42  166
821 Bukira East 42  166
820 Bukira Central / Ikerege  42  166
819 Nyabasi West  42  165
818 Nyabasi East  42  165
817 Ntimaru West  42  165
816 Ntimaru East  42  165
815 Gokeharaka/Getambwega 42  165
809 Nkomo 20  163
808 Mbeu  20  163
807 Kianjai 20  163
806 Athwana 20  163
805 Akithii 20  163
804 Thangatha 20  162
803 Muthara 20  162
802 Mikinduri 20  162
801 Kiguchwa  20  162
800 Karama  20  162
799 Nkuene  20  161
798 Mitunguu  20  161
797 Igoji West  20  161
796 Igoji East  20  161
795 Abogeta West  20  161
794 Abogeta East  20  161
793 Nyaki West  20  160
792 Nyaki East  20  160
791 Ntima West  20  160
790 Ntima East  20  160
789 Municipality  20  160
788 Maua  20  159
787 Kiegoi/Antubochiu 20  159
786 Kanuni  20  159
785 Athiru Gaiti  20  159
784 Akachiu 20  159
783 Ntunene 20  158
782 Naathu  20  158
781 Antubetwe Kiongo  20  158
780 Antuambui 20  158
779 Amwathi 20  158
778 Njia  20  157
777 Kangeta 20  157
776 Igembe East 20  157
775 Athiru Ruujine  20  157
774 AkirangOndu 20  157
773 Mwangathia  20  156
772 Abothuguchi West  20  156
771 Abothuguchi Central 20  156
770 Timau 20  155
769 Ruiru Rwarera 20  155
768 Kisima  20  155
767 Kiirua/Naari  20  155
766 Kibirichia  20  156
765 Kiagu 20  156
764 Sagante/Jaldesa 18  154
763 Marsabit Central  18  154
762 Karare  18  154
761 Turbi 18  153
760 North Horr  18  153
759 Maikona 18  153
758 Illeret 18  153
757 Dukana  18  153
756 Uran  18  152
755 Sololo  18  152
754 Obbu  18  152
753 Moyale Township 18  152
752 Heillu/Manyatta 18  152
751 Golbo 18  152
750 Butiye  18  152
749 Loiyangalani  18  151
748 Logo Logo 18  151
747 Laisamis  18  151
746 Korr/Ngurunit 18  151
745 Kargi/South Horr  18  151
743 Takaba South  17  150
742 Takaba  17  150
741 Lagsure 17  150
740 Gither  17  150
739 Dandu 17  150
738 Wargadadad  17  149
737 Shimbir Fatuma  17  149
736 Kutulo  17  149
735 Elwak South 17  149
734 Rhamu-Dimtu 17  148
733 Rhamu 17  148
732 Morothile 17  148
731 Guticha 17  148
730 Ashabito  17  148
729 Township  17  147
728 Neboi 17  147
727 Khalalio  17  147
726 Fino  17  147
725 Bulla Mpya  17  147
724 Arabia  17  147
723 Waranqara 17  146
722 Libehia 17  146
721 Lafey 17  146
720 Alango Gof  17  146
719 Malkamari 17  145
718 Kiliwehiri  17  145
717 Guba  17  145
716 Derkhale  17  145
715 Banissa 17  145
714 Waia-Kako 23  144
713 Tulimani  23  144
712 Mbooni  23  144
711 Kithungo/Kitundu  23  144
710 Kiteta/Kisau  23  144
709 Kalawa  23  144
708 Wote  23  143
707 Nzaui/Kilili/Kalamba  23  143
706 Muvau/Kikuumini 23  143
705 Mbitini 23  143
704 Mavindini 23  143
703 Kitise/Kithuki  23  143
702 Kathonzweni 23  143
701 Mukaa 23  142
700 Kiima Kiu/Kalanzoni 23  142
699 Kasikeu 23  142
698 Nguumo  23  141
697 Nguu/Masumba  23  141
696 Makindu 23  141
695 Kikumbulyu South  23  141
694 Kikumbulyu North  23  141
693 Emali/Mulala  23  141
692 Thange  23  140
691 Mtito Andei 23  140
690 Masongaleni 23  140
689 Ivingoni/Nzambani 23  140
688 Ukia  23  139
687 Kilungu 23  139
686 Kee 23  139
685 Ilima 23  139
684 Ndalani 1 138
683 Matuu 1 138
682 Kithimani 1 138
681 Katangi 1 138
680 Ikombe  1 138
678 Wamunyu 1 137
677 Muthetheni  1 137
676 Mbiuni  1 137
675 Masii 1 137
674 Makutano/Mwala  1 137
673 Kibauni 1 137
672 Syokimau/Mulolongo  1 136
671 Muthwani  1 136
670 Kinanie 1 136
669 Athi River  1 136
668 Tala  1 135
667 Matungulu West  1 135
666 Matungulu North 1 135
665 Matungulu East  1 135
664 Kyeleni 1 135
663 Ndithini  1 134
662 Muthesya  1 134
661 Masinga Central 1 134
660 Kivaa 1 134
659 Ekalakala 1 134
658 Muvuti/Kiima-Kimwe  1 133
657 Mutituni  1 133
656 Mumbuni North 1 133
655 Mua 1 133
654 Machakos Central  1 133
653 Kola  1 133
652 Kalama  1 133
651 Upper Kaewa/Iveti 1 132
650 Mitaboni  1 132
649 Lower Kaewa/Kaani 1 132
648 Kathiani Central  1 132
647 Kangundo West 1 131
646 Kangundo North  1 131
645 Kangundo East 1 131
644 Kangundo Central  1 131
643 Witu  14  130
642 Shella  14  130
641 Mkunumbi  14  130
640 Mkomani 14  130
639 Hongwe  14  130
638 Hindi 14  130
637 Bahari  14  130
636 Kiunga  14  129
635 Faza  14  129
634 Basuba  14  129
633 Salama  36  128
632 Rumuruti Township 36  128
631 Ol-Moran  36  128
630 Marmanet  36  128
629 Igwamiti  36  128
628 Githiga 36  128
627 Umande  36  126
626 Sosian  36  127
625 Segera  36  127
624 Mugogodo West 36  127
623 Mugogodo East 36  127
622 Tigithi 36  126
621 Thingithu 36  126
620 Ngobit  36  126
619 Nanyuki 36  126
618 Ukunda  11  125
617 Ramisi  11  125
616 Kinondo 11  125
615 Gombato Bongwe  11  125
614 Waa 11  124
613 Tsimba Golini 11  124
612 Tiwi  11  124
611 Mkongani  11  124
610 Kubo South  11  124
609 Vanga 11  123
608 Pongwe/Kikoneni 11  123
607 Mwereni 11  123
606 Dzombo  11  123
605 Puma  11  122
604 Ndavaya 11  122
603 Mwavumbo  11  122
602 Mackinon Road 11  122
601 Kinango 11  122
600 Chengoni/Samburu  11  122
599 Nguutani  22  121
598 Migwani 22  121
597 Kyome/Thaana  22  121
596 Tseikuru  22  120
595 Tharaka 22  120
594 Ngomeni 22  120
593 Mumoni  22  120
592 Kyuso 22  120
591 Waita 22  119
590 Nuu 22  119
589 Nguni 22  119
588 Mui 22  119
587 Kivou 22  119
586 Kiomo/Kyethani  22  119
585 Central 22  119
584 Mutonguni 22  118
583 Matinyani 22  118
582 Kwa Mutonga/Kithumula 22  118
581 Kauwi 22  118
580 Mutomo  22  117
579 Mutha 22  117
578 Kanziko 22  117
577 Ikutha  22  117
576 Ikanga/Kyatune  22  117
575 Athi  22  117
574 Mulango 22  116
573 Mbitini 22  116
572 Kwavonza/Yatta  22  116
571 Kisasi  22  116
570 Kanyangi  22  116
569 Zombe/Mwitika 22  115
568 Voo/Kyamatu 22  115
567 Nzambani  22  115
566 Mutito/Kaliku 22  115
565 Endau/Malalani  22  115
564 Chuluni 22  115
563 Township  22  114
562 Miambani  22  114
561 Kyangwithya West  41  114
560 Kyangwithya East  41  114
559 West Seme 41  113
558 North Seme  41  113
557 East Seme 41  113
556 Central Seme  41  113
555 Kobura  41  112
554 Kabonyo/Kanyagwal 41  112
553 East Kano/Wawidhi 41  112
552 Awasi/Onjiko  41  112
551 Ahero 41  112
550 West Nyakach  41  111
549 South West Nyakach  41  111
548 South East Nyakach  41  111
547 North Nyakach 41  111
546 Central Nyakach 41  111
545 Ombeyi  41  110
544 Muhoroni/Koru 41  110
543 Miwani  41  110
542 Masogo/NyangOma 41  110
541 Chemelil  41  110
540 West Kisumu 41  109
539 South West Kisumu 41  109
538 North West Kisumu 41  109
537 North Kisumu  41  109
536 Central Kisumu  41  109
535 Manyatta B  41  108
534 Kolwa East  41  108
533 Kolwa Central 41  108
532 Kajulu  41  108
531 Shauri Moyo Kaloleni  41  107
530 Railways  41  107
529 Nyalenda B  41  107
528 Nyalenda A  41  108
527 Migosi  41  107
526 Market Milimani 41  107
525 Kondele 41  107
524 Tabaka  43  106
523 Moticho 43  106
522 Getenga 43  106
521 Borabu / Chitago  43  106
520 BoikangA  43  106
519 Bogetenga 43  106
518 Nyamasibi 43  105
517 Masimba 43  105
516 Kiamokama 43  105
515 Ichuni  43  105
514 Gesusu  43  105
513 Kisii Central 43  104
512 Kiogoro 43  104
511 Keumbu  43  104
510 Ibeno 43  104
509 Bobaracho 43  104
508 Birongo 43  104
507 Nyatieko  43  103
506 Nyakoe  43  103
505 Kitutu   Central  43  103
504 Bogusero  43  103
503 Bogeka  43  103
502 Sensi 43  102
501 Monyerero 43  102
500 Marani  43  102
499 Kegogi  43  102
498 Riana 43  101
497 Bomorenda 43  101
496 Bomariba  43  101
495 Bogiakumu 43  101
494 Majoge Basi 43  100
493 Bosoti/Sengera  43  100
492 Boochi/Tendere  43  100
491 Magenche  43  99
490 Boochi Borabu 43  99
489 Bombaba Borabu  43  99
488 Bokimonge 43  99
487 Sameta/Mokwerero  43  98
486 Nyacheki  43  98
485 Masige West 43  98
484 Masige East 43  98
483 Bobasi Chache 43  98
482 Bobasi Boitangare 43  98
481 Basi Central  43  98
480 Basi Bogetaorio 43  98
479 Mukure  26  97
478 Kiine 26  97
477 Kariti  26  97
476 Wamumu  26  96
475 Thiba 26  96
474 Tebere  26  96
473 Nyangati  26  96
472 Mutithi 26  96
471 Murinduko 26  96
470 Kangai  26  96
469 Gathigiriri 26  96
468 Mutira  26  95
467 Kerugoya  26  95
466 Kanyekini 26  95
465 Inoi  26  95
464 Njukiini  26  94
463 Ngariama  26  94
462 Karumandi 26  94
461 Kabare  26  94
460 Baragwi 26  94
459 Ruruma  12  93
458 Rabai/Kisurutini  12  93
457 Mwawesa 12  93
456 Kambe/Ribe  12  93
455 Shella  12  92
454 Sabaku  12  91
453 Malindi Town  12  92
452 Kakuyuni  12  92
451 Jilore  12  92
450 Ganda 12  92
449 Marafa  12  91
448 Magarini  12  91
447 Gongoni 12  91
446 Garashi 12  91
445 Adu 12  91
444 Shimo La Tewa 12  90
443 Mwarakaya 12  90
442 Mtepeni 12  90
441 Junju 12  90
440 Chasimba  12  90
439 Watamu  12  89
438 Tezo  12  89
437 Sokoni  12  89
436 Mnarani 12  89
435 Matsangoni  12  89
434 Kibarani  12  89
433 Dabaso  12  89
432 Mwanamwinga 12  88
431 Mariakani 12  88
430 Kayafungo 12  88
429 Kaloleni  12  88
428 Sokoke  12  87
427 Jaribuni  12  87
426 Ganze 12  87
425 Bamba 12  87
424 Township  28  86
423 Ngoliba 28  86
422 Kamenu  28  86
421 Hospital  28  86
420 Gatuanyaga  28  86
419 Kiuu  28  85
418 Gitothua  28  85
417 Biashara  28  85
416 Ngecha Tigoni 28  84
415 Ndeiya  28  84
414 Limuru East 28  84
413 Limuru Central  28  84
412 Bibirioni 28  84
411 Nyanduma  28  83
410 Lari/Kirenga  28  83
409 Kinale  28  83
408 Kijabe  28  83
407 Kamburu 28  83
406 Sigona  28  82
405 Nachu 28  82
404 Kinoo 28  82
403 Kikuyu  28  82
402 Karai 28  82
401 Township  28  81
400 TingAngA  28  81
399 Riabai  28  81
398 Ndumberi  28  81
397 Ndenderu  28  80
396 Muchatha  28  80
395 Kihara  28  80
394 Karuri  28  80
393 Cianda  28  80
392 Uthiru  28  79
391 Nyadhuna  28  79
390 Muguga  28  79
389 Kabete  28  79
388 Gitaru  28  79
387 Witeithie 28  78
386 Theta 28  78
385 Murera  28  78
384 Kalimoni  28  78
383 Juja  28  78
382 Ngewa 28  77
381 Komothai  28  77
380 Ikinu 28  77
379 Githunguri  28  77
378 Githiga 28  77
377 Ngenda  28  76
376 Ndarugu 28  76
375 Kiganjo 28  76
374 Kiamwangi 28  76
373 MangU 28  75
372 Gituamba  28  75
371 Githobokoni 28  75
370 Chania  28  75
369 Soliat  40  74
368 Soin  40  74
367 Sigowet 40  74
366 Kaplelartet 40  74
365 Kunyak  40  73
364 Kipkelion 40  73
363 Kamasian  40  73
362 Chilchila 40  73
361 Tendeno/Sorget  40  72
360 Londiani  40  72
359 Kedowa/Kimugul  40  72
358 Chepseon  40  72
357 Tebesonik 40  71
356 Litein  40  71
355 Kisiara 40  71
354 Kapkatet  40  71
353 Cheplanget  40  71
352 Chemosot  40  71
351 Cheboin 40  71
350 Waldai  40  70
349 Kapsuser  40  70
348 Kabianga  40  70
347 Cheptororiet/Seretut  40  70
346 Chaik 40  70
345 Kipchimchim 40  69
344 Kipchebor 40  69
343 Kapsoit 40  69
342 Kapsaos 40  69
341 Kapkugerwet 40  69
340 Ainamoi 40  69
339 Murhanda  30  68
338 Isukha West 30  68
337 Isukha South  30  68
336 Isukha North  30  68
335 Isukha East 30  68
334 Isukha Central  30  68
333 Shinoyi-shikomari-esumeiya  30  67
332 Ingoste-Matiha  30  67
331 Bunyala West  30  67
330 Bunyala East  30  67
329 Bunyala Central 30  67
328 Musanda 30  66
327 Mumias North  30  66
326 Mumias Central  30  66
325 Etenje  30  66
324 Malaha/Isongo/Makunga 30  65
323 Lusheya/Lubinu  30  65
322 East Wanga  30  65
321 Namamali  30  64
320 Mayoni  30  64
319 Koyonzo 30  64
318 Kholera 30  64
317 Khalaba 30  64
316 West Kabras 30  63
315 South Kabras  30  63
314 Shirungu-Mugai  30  63
313 Manda-Shivanga  30  63
312 East Kabras 30  63
311 Chemuche  30  63
310 Butali/Chegulo  30  63
309 Shirere 30  62
308 Sheywe  30  62
307 Mahiakalo 30  62
306 Butsotso South  30  62
305 Butsotso East 30  62
304 Butsotso Central  30  62
303 Lwandeti  30  17
302 Chevaywa  30  17
301 Kisa West 30  61
300 Kisa North  30  61
298 Kisa Central  30  61
297 Idakho South  30  60
296 Idakho North  30  60
295 Idakho East 30  60
294 Idakho Central  30  60
293 Marenyo - Shianda 30  59
292 Marama West 30  59
291 Marama South  30  59
290 Marama North  30  59
289 Marama Central  30  59
288 Mosiro  39  58
287 Magadi  39  58
286 Keekonyokie 39  58
285 Iloodokilani  39  58
284 Ewuaso OonkidongI 39  58
283 Rombo 39  57
282 Mbirikani/Eselenkei 39  57
281 Kuku  39  57
280 Kimana  39  57
279 Entonet/Lenkism 39  57
278 Ongata Rongai 39  56
277 Oloolua 39  56
276 Olkeri  39  56
275 Nkaimurunya 39  56
274 Ngong 39  56
273 Oloosirkon/Sholinke 39  55
272 Kitengela 39  55
271 Kenyawa-Poka  39  55
270 Kaputiei North  39  55
269 Imaroro 39  55
268 Purko 39  54
267 Matapato South  39  54
266 Matapato North  39  54
265 Ildamat 39  54
264 Dalalekutuk 19  54
263 Sericho 19  53
261 Garbatulla  19  53
260 Wabera  19  53
259 Oldo/Nyiro  19  53
258 Ngare Mara  19  52
257 Cherab  19  52
256 Chari 19  52
255 Burat 19  52
254 Bulla Pesa  19  52
252 Ruma-Kaksingri  8 52
251 Kaksingiri  West  8 51
250 Gwassi South  8 51
249 Gwassi North  8 51
248 West Gem  8 51
247 Kochia  8 50
246 Kagan 8 50
245 East Gem  8 50
244 Kwabwai 8 50
243 Kanyikela 8 49
242 Kanyamwa Kosewe 8 49
241 Kanyamwa Kologi 8 49
238 Kabuoch North 8 49
235 Lambwe  8 48
234 Kasgunga  8 48
233 Gembe 8 48
232 West Kasipul  8 48
231 West Kamagak  8 47
230 South Kasipul 8 47
229 East Kamagak  8 47
228 Central Kasipul 8 47
227 West Karachuonyo  8 46
226 Wangchieng  8 46
225 North Karachuonyo 8 46
224 Kibiri  8 46
223 Kendu Bay Town  8 46
222 Kanyaluo  8 46
221 Central 8 46
220 Kokwanyo/Kakelo 8 46
219 Kojwach 8 45
218 Kabondo West  8 45
217 Kabondo East  8 45
216 Homa Bay West 8 44
215 Homa Bay East 8 44
214 Homa Bay Central  8 44
213 Homa Bay Arujo  8 44
212 Sabena  7 43
211 Modogashe 7 43
210 Maalimin  7 43
209 Goreale 7 43
208 Benane  7 43
207 Baraki  7 43
206 Sangailu  7 42
205 Masalani  7 42
204 Ijara 7 42
203 Hulugho 7 42
202 Waberi  7 41
201 Township  7 41
200 Iftin 7 41
199 Galbet  7 41
198 Nanighi 7 40
197 Jarajila  7 40
196 Fafi  7 40
195 Dekaharia 7 40
194 Bura  7 40
193 Liboi 7 39
192 Labisgale 7 39
191 Dertu 7 39
190 Damajale  7 39
189 Dadaab  7 39
188 Abakaile  7 39
187 Sankuri 7 38
186 Saka  7 38
185 JaraJara  6 38
184 Danyere 6 38
183 Balambala 6 38
182 Kyeni South 6 37
181 Kyeni North 6 37
180 Kaagari South 6 37
179 Kaagari North 6 37
178 Central  Ward 6 37
177 Mwea  6 36
176 Mbeti South 6 36
175 Mavuria 6 35
174 Makima  6 36
173 Kiambere  6 36
172 Nthawa  6 35
171 Muminji 6 35
170 Evurore 6 35
169 Ruguru/Ngandori 6 34
168 Nginda  6 34
167 Mbeti North 6 34
166 Kithimu 6 34
165 Kirimari  6 34
164 Gaturi South  6 34
163 Gaturi North  6 34
162 Sengwer 5 33
161 Moiben/Kuserwo  5 33
160 Kapsowar  5 33
159 CherangAny/Chebororwa 5 33
158 Arror 5 33
157 Sambirir  5 32
156 Kapyego 5 32
155 Endo  5 32
154 Soy South 5 31
153 Soy North 5 31
152 Metkei  5 31
151 Kaptarakwa  5 31
150 Kabiemit  5 31
149 Chepkorio 5 31
148 Tambach 5 30
147 Kapchemutwa 5 30
146 Kamariny  5 30
145 Emsoo 5 30
144 Chakol South  4 29
143 Chakol North  4 29
142 AngOrom 4 29
141 Amukura West  4 29
140 Amukura East  4 29
139 Amukura Central 4 29
138 Malaba South  4 28
137 Malaba North  4 28
136 Malaba Central  4 28
135 AngUrai South 4 28
134 AngUrai North 4 28
133 AngUrai East  4 28
132 Nambale Township  4 27
131 Bukhayo North Walatsi 4 27
130 Bukhayo East  4 27
129 Bukhayo Central 4 27
128 Mayenje 4 26
127 Matayos South 4 26
126 Busibwabo 4 26
125 Burumba 4 26
124 Bukhayo West  4 26
123 Nangina 4 25
122 Namboboto Nambuku 4 25
121 Bwiri 4 25
120 AgengA Nanguba  4 25
119 Marachi West  4 24
118 Marachi North 4 24
117 Marachi East  4 24
116 Marachi Central 4 24
115 Kingandole  4 24
114 Elugulu 4 24
113 Bunyala West  4 23
112 Bunyala South 4 23
111 Bunyala North 4 23
110 Bunyala Central 4 23
109 Ndivisi 3 22
108 Mihuu 3 22
107 Maraka  3 22
106 Sitikho 3 21
105 Misikhu 3 21
104 Matulo  3 21
103 Bokoli  3 21
102 Tongaren  3 20
101 Soysambu/ Mitua 3 20
99  Naitiri/Kabuyefwe 3 20
98  Milima  3 20
97  Mbakalo 3 20
96  Namwela 3 19
95  Malakisi/South Kulisiru 3 19
94  Lwandanyi 3 19
93  Kaptama 3 18
92  Kapkateny 3 18
91  Elgon 3 18
90  Chesikaki 3 18
89  Chepyuk 3 18
88  Cheptais  3 18
87  Mautuma 3 17
86  Lumakanda 3 17
84  Chekalini 3 17
80  Likuyani  3 16
79  Kongoni 3 16
78  Maeni 3 15
77  Kimilili  3 15
76  Kibingei  3 15
75  Kamukuywa 3 15
74  West SangAlo  3 14
73  Township  3 14
72  Musikoma  3 14
71  Marakaru/Tuuti  3 14
70  Khalaba 3 14
69  East SangAlo  3 14
68  Bukembe West  3 14
67  Bukembe East  3 14
66  West Nalondo  3 13
65  Mukuyuni  3 13
64  Kabuchai/Chwele 3 13
63  Bwake/Luuya 3 13
62  West Bukusu 3 12
61  South Bukusu  3 12
60  Siboti  3 12
59  Kimaeti 3 12
58  Khasoko 3 12
57  Kabula  3 12
56  Bumula  3 12
55  Rongena/Manaret 2 11
54  Ndanai/Abosi  2 11
53  Kipsonoi  2 11
52  Kapletundo  2 11
51  Chemagel  2 11
50  Mogogosiek  2 10
49  Kimulot 2 10
48  Embomos 2 10
47  Chepchabas  2 10
46  Boito 2 10
45  Siongiroi 2 9
44  Sigor 2 9
43  Nyangores 2 9
42  KongAsis  2 9
41  Chebunyo  2 9
40  Merigi  2 8
39  Longisa 2 8
38  Kipreres  2 8
37  Kembu 2 8
36  Chemaner  2 8
35  Singorwet 2 7
34  Silibwet Township 2 7
33  Ndaraweta 2 7
32  Mutarakwa 2 7
31  Chesoen 2 7
30  Tirioko 35  6
29  Tangulbei/Korossi 35  6
28  Silale  35  6
27  Ribkwo  35  6
26  Loiyamorock 35  6
25  Kolowa  35  6
24  Churo/Amaya 35  6
23  Mogotio 35  5
22  Kisanana  35  5
21  Emining 35  5
20  Ravine  35  4
19  Mumberes/Maji Mazuri  35  4
18  Lembus/Perkerra 35  4
17  Lembus Kwen 35  4
16  Koibatek  35  4
15  Mukutani  35  3
14  Mochongoi 35  3
13  Marigat 35  3
12  Ilchamus  35  3
11  Saimo/Soi 35  2
10  Saimo/Kipsaraman  35  2
9 Kabartonjo  35  2
8 Barwessa  35  2
7 Bartabwa  35  2
6 Tenges  35  1
5 Sacho 35  1
4 Kapropita 35  1
3 Kabarnet  35  1
2 Ewalel/Chapchap 35  1
1 Lembus  35  1

#######################################################################################################################
WARDS
#####################################################################################################################
[
  { "name": "Subukia Ward"},
  { "name": "Mauche Ward"},
  { "name": "Njoro Ward"},
  { "name": "Molo Ward"},
  { "name": "Elburgon Ward"},
  { "name": "Naivasha East Ward"},
  { "name": "Naivasha Central Ward"},
  { "name": "Gilgil Ward"},
  { "name": "Nakuru Town East Ward"},
  { "name": "Nakuru Town West Ward"},
  { "name": "Bahati Ward"},
  { "name": "Kuresoi South Ward"},

  { "name": "Luanda South Ward"},
  { "name": "Luanda East Ward"},
  { "name": "Emuhaya Ward"},
  { "name": "Hamisi Ward"},
  { "name": "Sabatia Ward"},

  { "name": "Chemelil/Chemase Ward"},
  { "name": "Kapsabet Ward"},
  { "name": "Nandi Hills Ward"},
  { "name": "Aldai Ward"},
  { "name": "Chesumei Ward"},
  { "name": "Mosop Ward"},

  { "name": "Eldoret East Ward"},
  { "name": "Chepkoilel Ward"},
  { "name": "Kapsoya Ward"},
  { "name": "Langas Ward"},
  { "name": "Turbo Ward"},
  { "name": "Ainabkoi Ward"},
  { "name": "Soy Ward"},
  { "name": "Sotik Ward"},
  { "name": "Bomet Central Ward"},
  { "name": "Bomet East Ward"},
  { "name": "Chepalungu Ward"},
  { "name": "Konoin Ward"},

  { "name": "Kabazi Ward"},
  { "name": "Nanyuki Ward"},
  { "name": "Rumuruti Ward"},
  { "name": "Nyahururu Ward"},

  { "name": "Mwea Ward"},
  { "name": "Kerugoya Ward"},
  { "name": "Gichugu Ward"},
  { "name": "Ndia Ward"},

  { "name": "Githunguri Ward"},
  { "name": "Ruiru Ward"},
  { "name": "Thika Ward"},
  { "name": "Limuru Ward"},
  { "name": "Kikuyu Ward"},
  { "name": "Kabete Ward"},
  { "name": "Gatundu South Ward"},
  { "name": "Gatundu North Ward"},
  { "name": "Juja Ward"},
  { "name": "Kiambaa Ward"},
  { "name": "Lari Ward"},

  { "name": "Kitale Ward"},
  { "name": "Endebess Ward"},
  { "name": "Kwanza Ward"},
  { "name": "Saboti Ward"},
  { "name": "Cherangany Ward"},

  { "name": "Bungoma Central Ward"},
  { "name": "Webuye East Ward"},
  { "name": "Webuye West Ward"},
  { "name": "Kimilili Ward"},
  { "name": "Kanduyi Ward"},
  { "name": "Mt Elgon Ward"},
  { "name": "Tongaren Ward"},
  { "name": "Kakamega Central Ward"},
  { "name": "Lurambi Ward"},
  { "name": "Navakholo Ward"},
  { "name": "Likuyani Ward"},
  { "name": "Malava Ward"},
  { "name": "Butere Ward"},
  { "name": "Mumias East Ward"},
  { "name": "Mumias West Ward"},
  { "name": "Kisumu Central Ward"},
  { "name": "Kisumu East Ward"},
  { "name": "Kisumu West Ward"},
  { "name": "Nyakach Ward"},
  { "name": "Muhoroni Ward"},
  { "name": "Nyando Ward"},

  { "name": "Kericho Ward"},
  { "name": "Ainamoi Ward"},
  { "name": "Bureti Ward"},
  { "name": "Belgut Ward"},
  { "name": "Sigowet/Soin Ward"" },
  { "name": "Kipkelion East Ward"},
  { "name": "Kipkelion West Ward"},
  { "name": "Nyeri Town Ward"},
  { "name": "Mathira East Ward"},
  { "name": "Mathira West Ward"},
  { "name": "Othaya Ward"},
  { "name": "Tetu Ward"},
  { "name": "Kieni East Ward"},
  { "name": "Kieni West Ward"},
  { "name": "Mukurweini Ward"},

  { "name": "Westlands Ward"},
  { "name": "Dagoretti North Ward"},
  { "name": "Dagoretti South Ward"},
  { "name": "Langata Ward"},
  { "name": "Kibra Ward"},
  { "name": "Roysambu Ward"},
  { "name": "Kasarani Ward"},
  { "name": "Ruaraka Ward"},
  { "name": "Embakasi South Ward"},
  { "name": "Embakasi North Ward"},
  { "name": "Embakasi Central Ward"},
  { "name": "Embakasi East Ward"},
  { "name": "Embakasi West Ward"},
  { "name": "Makadara Ward"},
  { "name": "Kamukunji Ward"},
  { "name": "Starehe Ward"},
  { "name": "Mathare Ward"},

  { "name": "Meru Town Ward"},
  { "name": "Imenti Central Ward"},
  { "name": "Imenti South Ward"},
  { "name": "Buuri Ward"},
  { "name": "Igembe South Ward"},
  { "name": "Igembe Central Ward"},
  { "name": "Igembe North Ward"},
  { "name": "Tigania West Ward"},
  { "name": "Tigania East Ward"},

  { "name": "Embu Town Ward"},
  { "name": "Runyenjes Ward"},
  { "name": "Mbeere South Ward"},
  { "name": "Mbeere North Ward"},

  { "name": "Machakos Town Ward"},
  { "name": "Mavoko Ward"},
  { "name": "Kangundo Ward"},
  { "name": "Matungulu Ward"},
  { "name": "Kathiani Ward"},
  { "name": "Yatta Ward"},
  { "name": "Masinga Ward"},
  { "name": "Mwala Ward"},

  { "name": "Wote Ward"},
  { "name": "Mbooni Ward"},
  { "name": "Kilome Ward"},
  { "name": "Kaiti Ward"},
  { "name": "Kibwezi West Ward"},
  { "name": "Kibwezi East Ward"},

  { "name": "Kitui Central Ward"},
  { "name": "Kitui South Ward"},
  { "name": "Kitui East Ward"},
  { "name": "Kitui West Ward"},
  { "name": "Mwingi North Ward"},
  { "name": "Mwingi Central Ward"},
  { "name": "Mwingi West Ward"},

  { "name": "Murang'a Town Ward"},
  { "name": "Kangema Ward"},
  { "name": "Mathioya Ward"},
  { "name": "Kahuro Ward"},
  { "name": "Maragua Ward"},
  { "name": "Kandara Ward"},
  { "name": "Gatanga Ward"},
  { "name": "Kigumo Ward"},

  { "name": "Ol Kalou Ward"},
  { "name": "Ol Joro Orok Ward"},
  { "name": "Ndaragwa Ward"},
  { "name": "Kipipiri Ward"},
  { "name": "Kinangop Ward"},

  { "name": "Kajiado Central Ward"},
  { "name": "Kajiado North Ward"" },
  { "name": "Kajiado East Ward"},
  { "name": "Kajiado West Ward"},
  { "name": "Loitokitok Ward"},
  { "name": "Isinya Ward"},

  { "name": "Narok Town Ward"},
  { "name": "Narok North Ward"},
  { "name": "Narok East Ward"},
  { "name": "Narok South Ward"},
  { "name": "Narok West Ward"},
  { "name": "Trans Mara East Ward"},
  { "name": "Trans Mara West Ward"},

  { "name": "Kisii Central Ward"},
  { "name": "Kitutu Chache South Ward"},
  { "name": "Kitutu Chache North Ward"},
  { "name": "Nyaribari Masaba Ward"},
  { "name": "Nyaribari Chache Ward"},
  { "name": "Bomachoge Borabu Ward"},
  { "name": "Bomachoge Chache Ward"},
  { "name": "South Mugirango Ward"},
  { "name": "Bonchari Ward"},

  { "name": "Nyamira Town Ward"},
  { "name": "Manga Ward"},
  { "name": "Masaba North Ward"},
  { "name": "Borabu Ward"},

  { "name": "Siaya Town Ward"},
  { "name": "Gem Ward"},
  { "name": "Ugenya Ward"},
  { "name": "Ugunja Ward"},
  { "name": "Bondo Ward"},
  { "name": "Rarieda Ward"},

  { "name": "Homa Bay Town Ward"},
  { "name": "Rachuonyo North Ward"},
  { "name": "Rachuonyo East Ward"},
  { "name": "Rachuonyo South Ward"},
  { "name": "Rangwe Ward"},
  { "name": "Suba North Ward"},
  { "name": "Suba South Ward"},
  { "name": "Ndhiwa Ward"},
  { "name": "Mbita Ward"},

  { "name": "Migori Town Ward"},
  { "name": "Suna West Ward"},
  { "name": "Awendo Ward"},
  { "name": "Rongo Ward"},
  { "name": "Uriri Ward"},
  { "name": "Nyatike Ward"},
  { "name": "Kuria West Ward"},
  { "name": "Kuria East Ward"},

  { "name": "Mvita Ward"},
  { "name": "Changamwe Ward"},
  { "name": "Jomvu Ward"},
  { "name": "Kisauni Ward"},
  { "name": "Likoni Ward"},
  { "name": "Nyali Ward"},

  { "name": "Kilifi Town Ward"},
  { "name": "Kilifi South Ward"},
  { "name": "Malindi Ward"},
  { "name": "Magarini Ward"},
  { "name": "Ganze Ward"},
  { "name": "Rabai Ward"},
  { "name": "Kaloleni Ward"},

  { "name": "Kwale Town Ward"},
  { "name": "Msambweni Ward"},
  { "name": "Lunga Lunga Ward"},
  { "name": "Kinango Ward"},

  { "name": "Wundanyi Ward"},
  { "name": "Voi Ward"},
  { "name": "Taveta Ward"},
  { "name": "Mwatate Ward"},

  { "name": "Lamu Town Ward"},
  { "name": "Mpeketoni Ward"},

  { "name": "Hola Ward"},
  { "name": "Garsen Ward"},
  { "name": "Bura Ward"},

  { "name": "Garissa Town Ward"},
  { "name": "Balambala Ward"},
  { "name": "Dadaab Ward"},
  { "name": "Lagdera Ward"},
  { "name": "Fafi Ward"},
  { "name": "Ijara Ward"},

  { "name": "Wajir Town Ward"},
  { "name": "Wajir North Ward"},
  { "name": "Wajir South Ward"},
  { "name": "Wajir West Ward"},
  { "name": "Eldas Ward"},
  { "name": "Tarbaj Ward"},

  { "name": "Mandera Town Ward"},
  { "name": "Mandera North Ward"},
  { "name": "Mandera South Ward"},
  { "name": "Mandera West Ward"},
  { "name": "Banissa Ward"},
  { "name": "Lafey Ward"},

  { "name": "Marsabit Town Ward"},
  { "name": "North Horr Ward"},
  { "name": "Laisamis Ward"},
  { "name": "Moyale Ward"},

  { "name": "Isiolo Town Ward"},
  { "name": "Garbatulla Ward"},
  { "name": "Merti Ward"},

  { "name": "Maralal Ward"},
  { "name": "Samburu North Ward"},
  { "name": "Samburu East Ward"},

  { "name": "Lodwar Ward"},
  { "name": "Turkana North Ward"},
  { "name": "Turkana South Ward"},
  { "name": "Turkana East Ward"},
  { "name": "Turkana West Ward"},
  { "name": "Loima Ward"},

  { "name": "Kapenguria Ward"},
  { "name": "Pokot South Ward"},
  { "name": "Pokot North Ward"},
  { "name": "Pokot Central Ward"},

  { "name": "Iten Ward"},
  { "name": "Keiyo South Ward"},
  { "name": "Marakwet East Ward"},
  { "name": "Marakwet West Ward"},

  { "name": "Kabarnet Ward"},
  { "name": "Baringo North Ward"},
  { "name": "Baringo South Ward"},
  { "name": "Eldama Ravine Ward"},
  { "name": "Mogotio Ward"},
  { "name": "Tiaty Ward"},

  { "name": "Busia Town Ward"},
  { "name": "Teso North Ward"},
  { "name": "Teso South Ward"},
  { "name": "Nambale Ward"},
  { "name": "Butula Ward"},
  { "name": "Samia Ward"},
  { "name": "Budalangi Ward"},

  { "name": "Chuka Town Ward"},
  { "name": "Tharaka North Ward"},
  { "name": "Tharaka South Ward"},
  { "name": "Maara Ward"},
]

####################################################################################################################
WARDS AND SUBCOUNTIES
###################################################################################################################

data = [
  { "name": "Subukia Ward", "subCounty": "Subukia"},
  { "name": "Mauche Ward", "subCounty": "Njoro"},
  { "name": "Njoro Ward", "subCounty": "Njoro"},
  { "name": "Molo Ward", "subCounty": "Molo"},
  { "name": "Elburgon Ward", "subCounty": "Molo"},
  { "name": "Naivasha East Ward", "subCounty": "Naivasha"},
  { "name": "Naivasha Central Ward", "subCounty": "Naivasha"},
  { "name": "Gilgil Ward", "subCounty": "Gilgil"},
  { "name": "Nakuru Town East Ward", "subCounty": "Nakuru Town East"},
  { "name": "Nakuru Town West Ward", "subCounty": "Nakuru Town West"},
  { "name": "Bahati Ward", "subCounty": "Bahati"},
  { "name": "Kuresoi South Ward", "subCounty": "Kuresoi South"},

  { "name": "Luanda South Ward", "subCounty": "Luanda"},
  { "name": "Luanda East Ward", "subCounty": "Luanda"},
  { "name": "Emuhaya Ward", "subCounty": "Emuhaya"},
  { "name": "Hamisi Ward", "subCounty": "Hamisi"},
  { "name": "Sabatia Ward", "subCounty": "Sabatia"},

  { "name": "Chemelil/Chemase Ward", "subCounty": "Tinderet"},
  { "name": "Kapsabet Ward", "subCounty": "Kapsabet"},
  { "name": "Nandi Hills Ward", "subCounty": "Nandi Hills"},
  { "name": "Aldai Ward", "subCounty": "Aldai"},
  { "name": "Chesumei Ward", "subCounty": "Chesumei"},
  { "name": "Mosop Ward", "subCounty": "Mosop"},

  { "name": "Eldoret East Ward", "subCounty": "Moiben"},
  { "name": "Chepkoilel Ward", "subCounty": "Moiben"},
  { "name": "Kapsoya Ward", "subCounty": "Kapsaret"},
  { "name": "Langas Ward", "subCounty": "Kapsaret"},
  { "name": "Turbo Ward", "subCounty": "Turbo"},
  { "name": "Ainabkoi Ward", "subCounty": "Ainabkoi"},
  { "name": "Soy Ward", "subCounty": "Soy"},
  { "name": "Sotik Ward", "subCounty": "Sotik"},
  { "name": "Bomet Central Ward", "subCounty": "Bomet Central"},
  { "name": "Bomet East Ward", "subCounty": "Bomet East"},
  { "name": "Chepalungu Ward", "subCounty": "Chepalungu"},
  { "name": "Konoin Ward", "subCounty": "Konoin"},

  { "name": "Kabazi Ward", "subCounty": "Laikipia East"},
  { "name": "Nanyuki Ward", "subCounty": "Laikipia East"},
  { "name": "Rumuruti Ward", "subCounty": "Laikipia North"},
  { "name": "Nyahururu Ward", "subCounty": "Laikipia West"},

  { "name": "Mwea Ward", "subCounty": "Mwea"},
  { "name": "Kerugoya Ward", "subCounty": "Kirinyaga Central"},
  { "name": "Gichugu Ward", "subCounty": "Gichugu"},
  { "name": "Ndia Ward", "subCounty": "Ndia"},

  { "name": "Githunguri Ward", "subCounty": "Githunguri"},
  { "name": "Ruiru Ward", "subCounty": "Ruiru"},
  { "name": "Thika Ward", "subCounty": "Thika Town"},
  { "name": "Limuru Ward", "subCounty": "Limuru"},
  { "name": "Kikuyu Ward", "subCounty": "Kikuyu"},
  { "name": "Kabete Ward", "subCounty": "Kabete"},
  { "name": "Gatundu South Ward", "subCounty": "Gatundu South"},
  { "name": "Gatundu North Ward", "subCounty": "Gatundu North"},
  { "name": "Juja Ward", "subCounty": "Juja"},
  { "name": "Kiambaa Ward", "subCounty": "Kiambaa"},
  { "name": "Lari Ward", "subCounty": "Lari"},

  { "name": "Kitale Ward", "subCounty": "Kitale"},
  { "name": "Endebess Ward", "subCounty": "Endebess"},
  { "name": "Kwanza Ward", "subCounty": "Kwanza"},
  { "name": "Saboti Ward", "subCounty": "Saboti"},
  { "name": "Cherangany Ward", "subCounty": "Cherangany"},

  { "name": "Bungoma Central Ward", "subCounty": "Bungoma Central"},
  { "name": "Webuye East Ward", "subCounty": "Webuye East"},
  { "name": "Webuye West Ward", "subCounty": "Webuye West"},
  { "name": "Kimilili Ward", "subCounty": "Kimilili"},
  { "name": "Kanduyi Ward", "subCounty": "Kanduyi"},
  { "name": "Mt Elgon Ward", "subCounty": "Mt Elgon"},
  { "name": "Tongaren Ward", "subCounty": "Tongaren"},
  { "name": "Kakamega Central Ward", "subCounty": "Kakamega Central"},
  { "name": "Lurambi Ward", "subCounty": "Lurambi"},
  { "name": "Navakholo Ward", "subCounty": "Navakholo"},
  { "name": "Likuyani Ward", "subCounty": "Likuyani"},
  { "name": "Malava Ward", "subCounty": "Malava"},
  { "name": "Butere Ward", "subCounty": "Butere"},
  { "name": "Mumias East Ward", "subCounty": "Mumias East"},
  { "name": "Mumias West Ward", "subCounty": "Mumias West"},
  { "name": "Kisumu Central Ward", "subCounty": "Kisumu Central"},
  { "name": "Kisumu East Ward", "subCounty": "Kisumu East"},
  { "name": "Kisumu West Ward", "subCounty": "Kisumu West"},
  { "name": "Nyakach Ward", "subCounty": "Nyakach"},
  { "name": "Muhoroni Ward", "subCounty": "Muhoroni"},
  { "name": "Nyando Ward", "subCounty": "Nyando"},

  { "name": "Kericho Ward", "subCounty": "Kericho"},
  { "name": "Ainamoi Ward", "subCounty": "Ainamoi"},
  { "name": "Bureti Ward", "subCounty": "Bureti"},
  { "name": "Belgut Ward", "subCounty": "Belgut"},
  { "name": "Sigowet/Soin Ward", "subCounty": "Sigowet/Soin"},
  { "name": "Kipkelion East Ward", "subCounty": "Kipkelion East"},
  { "name": "Kipkelion West Ward", "subCounty": "Kipkelion West"},
  { "name": "Nyeri Town Ward", "subCounty": "Nyeri Central"},
  { "name": "Mathira East Ward", "subCounty": "Mathira East"},
  { "name": "Mathira West Ward", "subCounty": "Mathira West"},
  { "name": "Othaya Ward", "subCounty": "Othaya"},
  { "name": "Tetu Ward", "subCounty": "Tetu"},
  { "name": "Kieni East Ward", "subCounty": "Kieni East"},
  { "name": "Kieni West Ward", "subCounty": "Kieni West"},
  { "name": "Mukurweini Ward", "subCounty": "Mukurweini"},

  { "name": "Westlands Ward", "subCounty": "Westlands"},
  { "name": "Dagoretti North Ward", "subCounty": "Dagoretti North"},
  { "name": "Dagoretti South Ward", "subCounty": "Dagoretti South"},
  { "name": "Langata Ward", "subCounty": "Langata"},
  { "name": "Kibra Ward", "subCounty": "Kibra"},
  { "name": "Roysambu Ward", "subCounty": "Roysambu"},
  { "name": "Kasarani Ward", "subCounty": "Kasarani"},
  { "name": "Ruaraka Ward", "subCounty": "Ruaraka"},
  { "name": "Embakasi South Ward", "subCounty": "Embakasi South"},
  { "name": "Embakasi North Ward", "subCounty": "Embakasi North"},
  { "name": "Embakasi Central Ward", "subCounty": "Embakasi Central"},
  { "name": "Embakasi East Ward", "subCounty": "Embakasi East"},
  { "name": "Embakasi West Ward", "subCounty": "Embakasi West"},
  { "name": "Makadara Ward", "subCounty": "Makadara"},
  { "name": "Kamukunji Ward", "subCounty": "Kamukunji"},
  { "name": "Starehe Ward", "subCounty": "Starehe"},
  { "name": "Mathare Ward", "subCounty": "Mathare"},

  { "name": "Meru Town Ward", "subCounty": "Imenti North"},
  { "name": "Imenti Central Ward", "subCounty": "Imenti Central"},
  { "name": "Imenti South Ward", "subCounty": "Imenti South"},
  { "name": "Buuri Ward", "subCounty": "Buuri"},
  { "name": "Igembe South Ward", "subCounty": "Igembe South"},
  { "name": "Igembe Central Ward", "subCounty": "Igembe Central"},
  { "name": "Igembe North Ward", "subCounty": "Igembe North"},
  { "name": "Tigania West Ward", "subCounty": "Tigania West"},
  { "name": "Tigania East Ward", "subCounty": "Tigania East"},

  { "name": "Embu Town Ward", "subCounty": "Manyatta"},
  { "name": "Runyenjes Ward", "subCounty": "Runyenjes"},
  { "name": "Mbeere South Ward", "subCounty": "Mbeere South"},
  { "name": "Mbeere North Ward", "subCounty": "Mbeere North"},

  { "name": "Machakos Town Ward", "subCounty": "Machakos Town"},
  { "name": "Mavoko Ward", "subCounty": "Mavoko"},
  { "name": "Kangundo Ward", "subCounty": "Kangundo"},
  { "name": "Matungulu Ward", "subCounty": "Matungulu"},
  { "name": "Kathiani Ward", "subCounty": "Kathiani"},
  { "name": "Yatta Ward", "subCounty": "Yatta"},
  { "name": "Masinga Ward", "subCounty": "Masinga"},
  { "name": "Mwala Ward", "subCounty": "Mwala"},

  { "name": "Wote Ward", "subCounty": "Makueni"},
  { "name": "Mbooni Ward", "subCounty": "Mbooni"},
  { "name": "Kilome Ward", "subCounty": "Kilome"},
  { "name": "Kaiti Ward", "subCounty": "Kaiti"},
  { "name": "Kibwezi West Ward", "subCounty": "Kibwezi West"},
  { "name": "Kibwezi East Ward", "subCounty": "Kibwezi East"},

  { "name": "Kitui Central Ward", "subCounty": "Kitui Central"},
  { "name": "Kitui South Ward", "subCounty": "Kitui South"},
  { "name": "Kitui East Ward", "subCounty": "Kitui East"},
  { "name": "Kitui West Ward", "subCounty": "Kitui West"},
  { "name": "Mwingi North Ward", "subCounty": "Mwingi North"},
  { "name": "Mwingi Central Ward", "subCounty": "Mwingi Central"},
  { "name": "Mwingi West Ward", "subCounty": "Mwingi West"},

  { "name": "Murang'a Town Ward", "subCounty": "Murang'a"},
  { "name": "Kangema Ward", "subCounty": "Kangema"},
  { "name": "Mathioya Ward", "subCounty": "Mathioya"},
  { "name": "Kahuro Ward", "subCounty": "Kahuro"},
  { "name": "Maragua Ward", "subCounty": "Maragua"},
  { "name": "Kandara Ward", "subCounty": "Kandara"},
  { "name": "Gatanga Ward", "subCounty": "Gatanga"},
  { "name": "Kigumo Ward", "subCounty": "Kigumo"},

  { "name": "Ol Kalou Ward", "subCounty": "Ol Kalou"},
  { "name": "Ol Joro Orok Ward", "subCounty": "Ol Joro Orok"},
  { "name": "Ndaragwa Ward", "subCounty": "Ndaragwa"},
  { "name": "Kipipiri Ward", "subCounty": "Kipipiri"},
  { "name": "Kinangop Ward", "subCounty": "Kinangop"},

  { "name": "Kajiado Central Ward", "subCounty": "Kajiado Central"},
  { "name": "Kajiado North Ward", "subCounty": "Kajiado North"},
  { "name": "Kajiado East Ward", "subCounty": "Kajiado East"},
  { "name": "Kajiado West Ward", "subCounty": "Kajiado West"},
  { "name": "Loitokitok Ward", "subCounty": "Loitokitok"},
  { "name": "Isinya Ward", "subCounty": "Kajiado East"},

  { "name": "Narok Town Ward", "subCounty": "Narok Town"},
  { "name": "Narok North Ward", "subCounty": "Narok North"},
  { "name": "Narok East Ward", "subCounty": "Narok East"},
  { "name": "Narok South Ward", "subCounty": "Narok South"},
  { "name": "Narok West Ward", "subCounty": "Narok West"},
  { "name": "Trans Mara East Ward", "subCounty": "Trans Mara East"},
  { "name": "Trans Mara West Ward", "subCounty": "Trans Mara West"},

  { "name": "Kisii Central Ward", "subCounty": "Kisii Central"},
  { "name": "Kitutu Chache South Ward", "subCounty": "Kitutu Chache South"},
  { "name": "Kitutu Chache North Ward", "subCounty": "Kitutu Chache North"},
  { "name": "Nyaribari Masaba Ward", "subCounty": "Nyaribari Masaba"},
  { "name": "Nyaribari Chache Ward", "subCounty": "Nyaribari Chache"},
  { "name": "Bomachoge Borabu Ward", "subCounty": "Bomachoge Borabu"},
  { "name": "Bomachoge Chache Ward", "subCounty": "Bomachoge Chache"},
  { "name": "South Mugirango Ward", "subCounty": "South Mugirango"},
  { "name": "Bonchari Ward", "subCounty": "Bonchari"},

  { "name": "Nyamira Town Ward", "subCounty": "Nyamira North"},
  { "name": "Manga Ward", "subCounty": "Manga"},
  { "name": "Masaba North Ward", "subCounty": "Masaba North"},
  { "name": "Borabu Ward", "subCounty": "Borabu"},

  { "name": "Siaya Town Ward", "subCounty": "Alego Usonga"},
  { "name": "Gem Ward", "subCounty": "Gem"},
  { "name": "Ugenya Ward", "subCounty": "Ugenya"},
  { "name": "Ugunja Ward", "subCounty": "Ugunja"},
  { "name": "Bondo Ward", "subCounty": "Bondo"},
  { "name": "Rarieda Ward", "subCounty": "Rarieda"},

  { "name": "Homa Bay Town Ward", "subCounty": "Homa Bay Town"},
  { "name": "Rachuonyo North Ward", "subCounty": "Rachuonyo North"},
  { "name": "Rachuonyo East Ward", "subCounty": "Rachuonyo East"},
  { "name": "Rachuonyo South Ward", "subCounty": "Rachuonyo South"},
  { "name": "Rangwe Ward", "subCounty": "Rangwe"},
  { "name": "Suba North Ward", "subCounty": "Suba North"},
  { "name": "Suba South Ward", "subCounty": "Suba South"},
  { "name": "Ndhiwa Ward", "subCounty": "Ndhiwa"},
  { "name": "Mbita Ward", "subCounty": "Mbita"},

  { "name": "Migori Town Ward", "subCounty": "Suna East"},
  { "name": "Suna West Ward", "subCounty": "Suna West"},
  { "name": "Awendo Ward", "subCounty": "Awendo"},
  { "name": "Rongo Ward", "subCounty": "Rongo"},
  { "name": "Uriri Ward", "subCounty": "Uriri"},
  { "name": "Nyatike Ward", "subCounty": "Nyatike"},
  { "name": "Kuria West Ward", "subCounty": "Kuria West"},
  { "name": "Kuria East Ward", "subCounty": "Kuria East"},

  { "name": "Mvita Ward", "subCounty": "Mvita"},
  { "name": "Changamwe Ward", "subCounty": "Changamwe"},
  { "name": "Jomvu Ward", "subCounty": "Jomvu"},
  { "name": "Kisauni Ward", "subCounty": "Kisauni"},
  { "name": "Likoni Ward", "subCounty": "Likoni"},
  { "name": "Nyali Ward", "subCounty": "Nyali"},

  { "name": "Kilifi Town Ward", "subCounty": "Kilifi North"},
  { "name": "Kilifi South Ward", "subCounty": "Kilifi South"},
  { "name": "Malindi Ward", "subCounty": "Malindi"},
  { "name": "Magarini Ward", "subCounty": "Magarini"},
  { "name": "Ganze Ward", "subCounty": "Ganze"},
  { "name": "Rabai Ward", "subCounty": "Rabai"},
  { "name": "Kaloleni Ward", "subCounty": "Kaloleni"},

  { "name": "Kwale Town Ward", "subCounty": "Matuga"},
  { "name": "Msambweni Ward", "subCounty": "Msambweni"},
  { "name": "Lunga Lunga Ward", "subCounty": "Lunga Lunga"},
  { "name": "Kinango Ward", "subCounty": "Kinango"},

  { "name": "Wundanyi Ward", "subCounty": "Wundanyi"},
  { "name": "Voi Ward", "subCounty": "Voi"},
  { "name": "Taveta Ward", "subCounty": "Taveta"},
  { "name": "Mwatate Ward", "subCounty": "Mwatate"},

  { "name": "Lamu Town Ward", "subCounty": "Lamu East"},
  { "name": "Mpeketoni Ward", "subCounty": "Lamu West"},

  { "name": "Hola Ward", "subCounty": "Galole"},
  { "name": "Garsen Ward", "subCounty": "Garsen"},
  { "name": "Bura Ward", "subCounty": "Bura"},

  { "name": "Garissa Town Ward", "subCounty": "Garissa Township"},
  { "name": "Balambala Ward", "subCounty": "Balambala"},
  { "name": "Dadaab Ward", "subCounty": "Dadaab"},
  { "name": "Lagdera Ward", "subCounty": "Lagdera"},
  { "name": "Fafi Ward", "subCounty": "Fafi"},
  { "name": "Ijara Ward", "subCounty": "Ijara"},

  { "name": "Wajir Town Ward", "subCounty": "Wajir East"},
  { "name": "Wajir North Ward", "subCounty": "Wajir North"},
  { "name": "Wajir South Ward", "subCounty": "Wajir South"},
  { "name": "Wajir West Ward", "subCounty": "Wajir West"},
  { "name": "Eldas Ward", "subCounty": "Eldas"},
  { "name": "Tarbaj Ward", "subCounty": "Tarbaj"},

  { "name": "Mandera Town Ward", "subCounty": "Mandera East"},
  { "name": "Mandera North Ward", "subCounty": "Mandera North"},
  { "name": "Mandera South Ward", "subCounty": "Mandera South"},
  { "name": "Mandera West Ward", "subCounty": "Mandera West"},
  { "name": "Banissa Ward", "subCounty": "Banissa"},
  { "name": "Lafey Ward", "subCounty": "Lafey"},

  { "name": "Marsabit Town Ward", "subCounty": "Saku"},
  { "name": "North Horr Ward", "subCounty": "North Horr"},
  { "name": "Laisamis Ward", "subCounty": "Laisamis"},
  { "name": "Moyale Ward", "subCounty": "Moyale"},

  { "name": "Isiolo Town Ward", "subCounty": "Isiolo"},
  { "name": "Garbatulla Ward", "subCounty": "Garbatulla"},
  { "name": "Merti Ward", "subCounty": "Merti"},

  { "name": "Maralal Ward", "subCounty": "Samburu Central"},
  { "name": "Samburu North Ward", "subCounty": "Samburu North"},
  { "name": "Samburu East Ward", "subCounty": "Samburu East"},

  { "name": "Lodwar Ward", "subCounty": "Turkana Central"},
  { "name": "Turkana North Ward", "subCounty": "Turkana North"},
  { "name": "Turkana South Ward", "subCounty": "Turkana South"},
  { "name": "Turkana East Ward", "subCounty": "Turkana East"},
  { "name": "Turkana West Ward", "subCounty": "Turkana West"},
  { "name": "Loima Ward", "subCounty": "Loima"},

  { "name": "Kapenguria Ward", "subCounty": "West Pokot"},
  { "name": "Pokot South Ward", "subCounty": "Pokot South"},
  { "name": "Pokot North Ward", "subCounty": "Pokot North"},
  { "name": "Pokot Central Ward", "subCounty": "Pokot Central"},

  { "name": "Iten Ward", "subCounty": "Keiyo North"},
  { "name": "Keiyo South Ward", "subCounty": "Keiyo South"},
  { "name": "Marakwet East Ward", "subCounty": "Marakwet East"},
  { "name": "Marakwet West Ward", "subCounty": "Marakwet West"},

  { "name": "Kabarnet Ward", "subCounty": "Baringo Central"},
  { "name": "Baringo North Ward", "subCounty": "Baringo North"},
  { "name": "Baringo South Ward", "subCounty": "Baringo South"},
  { "name": "Eldama Ravine Ward", "subCounty": "Koibatek"},
  { "name": "Mogotio Ward", "subCounty": "Mogotio"},
  { "name": "Tiaty Ward", "subCounty": "Tiaty"},

  { "name": "Busia Town Ward", "subCounty": "Busia"},
  { "name": "Teso North Ward", "subCounty": "Teso North"},
  { "name": "Teso South Ward", "subCounty": "Teso South"},
  { "name": "Nambale Ward", "subCounty": "Nambale"},
  { "name": "Butula Ward", "subCounty": "Butula"},
  { "name": "Samia Ward", "subCounty": "Samia"},
  { "name": "Budalangi Ward", "subCounty": "Budalangi"},

  { "name": "Chuka Town Ward", "subCounty": "Chuka/Igambangombe"},
  { "name": "Tharaka North Ward", "subCounty": "Tharaka North"},
  { "name": "Tharaka South Ward", "subCounty": "Tharaka South"},
  { "name": "Maara Ward", "subCounty": "Maara"},
]

#########################################################################################################################
WARDS, SUBCOUNTIES, COUNTIES

data = [
  { "name": "Subukia Ward", "subCounty": "Subukia", "county": "Nakuru"},
  { "name": "Mauche Ward", "subCounty": "Njoro", "county": "Nakuru"},
  { "name": "Njoro Ward", "subCounty": "Njoro", "county": "Nakuru"},
  { "name": "Molo Ward", "subCounty": "Molo", "county": "Nakuru"},
  { "name": "Elburgon Ward", "subCounty": "Molo", "county": "Nakuru"},
  { "name": "Naivasha East Ward", "subCounty": "Naivasha", "county": "Nakuru"},
  { "name": "Naivasha Central Ward", "subCounty": "Naivasha", "county": "Nakuru"},
  { "name": "Gilgil Ward", "subCounty": "Gilgil", "county": "Nakuru"},
  { "name": "Nakuru Town East Ward", "subCounty": "Nakuru Town East", "county": "Nakuru"},
  { "name": "Nakuru Town West Ward", "subCounty": "Nakuru Town West", "county": "Nakuru"},
  { "name": "Bahati Ward", "subCounty": "Bahati", "county": "Nakuru"},
  { "name": "Kuresoi South Ward", "subCounty": "Kuresoi South", "county": "Nakuru"},

  { "name": "Luanda South Ward", "subCounty": "Luanda", "county": "Vihiga"},
  { "name": "Luanda East Ward", "subCounty": "Luanda", "county": "Vihiga"},
  { "name": "Emuhaya Ward", "subCounty": "Emuhaya", "county": "Vihiga"},
  { "name": "Hamisi Ward", "subCounty": "Hamisi", "county": "Vihiga"},
  { "name": "Sabatia Ward", "subCounty": "Sabatia", "county": "Vihiga"},

  { "name": "Chemelil/Chemase Ward", "subCounty": "Tinderet", "county": "Nandi"},
  { "name": "Kapsabet Ward", "subCounty": "Kapsabet", "county": "Nandi"},
  { "name": "Nandi Hills Ward", "subCounty": "Nandi Hills", "county": "Nandi"},
  { "name": "Aldai Ward", "subCounty": "Aldai", "county": "Nandi"},
  { "name": "Chesumei Ward", "subCounty": "Chesumei", "county": "Nandi"},
  { "name": "Mosop Ward", "subCounty": "Mosop", "county": "Nandi"},

  { "name": "Eldoret East Ward", "subCounty": "Moiben", "county": "Uasin Gishu"},
  { "name": "Chepkoilel Ward", "subCounty": "Moiben", "county": "Uasin Gishu"},
  { "name": "Kapsoya Ward", "subCounty": "Kapsaret", "county": "Uasin Gishu"},
  { "name": "Langas Ward", "subCounty": "Kapsaret", "county": "Uasin Gishu"},
  { "name": "Turbo Ward", "subCounty": "Turbo", "county": "Uasin Gishu"},
  { "name": "Ainabkoi Ward", "subCounty": "Ainabkoi", "county": "Uasin Gishu"},
  { "name": "Soy Ward", "subCounty": "Soy", "county": "Uasin Gishu"},
  { "name": "Sotik Ward", "subCounty": "Sotik", "county": "Bomet"},
  { "name": "Bomet Central Ward", "subCounty": "Bomet Central", "county": "Bomet"},
  { "name": "Bomet East Ward", "subCounty": "Bomet East", "county": "Bomet"},
  { "name": "Chepalungu Ward", "subCounty": "Chepalungu", "county": "Bomet"},
  { "name": "Konoin Ward", "subCounty": "Konoin", "county": "Bomet"},

  { "name": "Kabazi Ward", "subCounty": "Laikipia East", "county": "Laikipia"},
  { "name": "Nanyuki Ward", "subCounty": "Laikipia East", "county": "Laikipia"},
  { "name": "Rumuruti Ward", "subCounty": "Laikipia North", "county": "Laikipia"},
  { "name": "Nyahururu Ward", "subCounty": "Laikipia West", "county": "Laikipia"},

  { "name": "Mwea Ward", "subCounty": "Mwea", "county": "Kirinyaga"},
  { "name": "Kerugoya Ward", "subCounty": "Kirinyaga Central", "county": "Kirinyaga"},
  { "name": "Gichugu Ward", "subCounty": "Gichugu", "county": "Kirinyaga"},
  { "name": "Ndia Ward", "subCounty": "Ndia", "county": "Kirinyaga"},

  { "name": "Githunguri Ward", "subCounty": "Githunguri", "county": "Kiambu"},
  { "name": "Ruiru Ward", "subCounty": "Ruiru", "county": "Kiambu"},
  { "name": "Thika Ward", "subCounty": "Thika Town", "county": "Kiambu"},
  { "name": "Limuru Ward", "subCounty": "Limuru", "county": "Kiambu"},
  { "name": "Kikuyu Ward", "subCounty": "Kikuyu", "county": "Kiambu"},
  { "name": "Kabete Ward", "subCounty": "Kabete", "county": "Kiambu"},
  { "name": "Gatundu South Ward", "subCounty": "Gatundu South", "county": "Kiambu"},
  { "name": "Gatundu North Ward", "subCounty": "Gatundu North", "county": "Kiambu"},
  { "name": "Juja Ward", "subCounty": "Juja", "county": "Kiambu"},
  { "name": "Kiambaa Ward", "subCounty": "Kiambaa", "county": "Kiambu"},
  { "name": "Lari Ward", "subCounty": "Lari", "county": "Kiambu"},

  { "name": "Kitale Ward", "subCounty": "Kitale", "county": "Trans-Nzoia"},
  { "name": "Endebess Ward", "subCounty": "Endebess", "county": "Trans-Nzoia"},
  { "name": "Kwanza Ward", "subCounty": "Kwanza", "county": "Trans-Nzoia"},
  { "name": "Saboti Ward", "subCounty": "Saboti", "county": "Trans-Nzoia"},
  { "name": "Cherangany Ward", "subCounty": "Cherangany", "county": "Trans-Nzoia"},

  { "name": "Bungoma Central Ward", "subCounty": "Bungoma Central", "county": "Bungoma"},
  { "name": "Webuye East Ward", "subCounty": "Webuye East", "county": "Bungoma"},
  { "name": "Webuye West Ward", "subCounty": "Webuye West", "county": "Bungoma"},
  { "name": "Kimilili Ward", "subCounty": "Kimilili", "county": "Bungoma"},
  { "name": "Kanduyi Ward", "subCounty": "Kanduyi", "county": "Bungoma"},
  { "name": "Mt Elgon Ward", "subCounty": "Mt Elgon", "county": "Bungoma"},
  { "name": "Tongaren Ward", "subCounty": "Tongaren", "county": "Bungoma"},
  { "name": "Kakamega Central Ward", "subCounty": "Kakamega Central", "county": "Kakamega"},
  { "name": "Lurambi Ward", "subCounty": "Lurambi", "county": "Kakamega"},
  { "name": "Navakholo Ward", "subCounty": "Navakholo", "county": "Kakamega"},
  { "name": "Likuyani Ward", "subCounty": "Likuyani", "county": "Kakamega"},
  { "name": "Malava Ward", "subCounty": "Malava", "county": "Kakamega"},
  { "name": "Butere Ward", "subCounty": "Butere", "county": "Kakamega"},
  { "name": "Mumias East Ward", "subCounty": "Mumias East", "county": "Kakamega"},
  { "name": "Mumias West Ward", "subCounty": "Mumias West", "county": "Kakamega"},
  { "name": "Kisumu Central Ward", "subCounty": "Kisumu Central", "county": "Kisumu"},
  { "name": "Kisumu East Ward", "subCounty": "Kisumu East", "county": "Kisumu"},
  { "name": "Kisumu West Ward", "subCounty": "Kisumu West", "county": "Kisumu"},
  { "name": "Nyakach Ward", "subCounty": "Nyakach", "county": "Kisumu"},
  { "name": "Muhoroni Ward", "subCounty": "Muhoroni", "county": "Kisumu"},
  { "name": "Nyando Ward", "subCounty": "Nyando", "county": "Kisumu"},

  { "name": "Kericho Ward", "subCounty": "Kericho", "county": "Kericho"},
  { "name": "Ainamoi Ward", "subCounty": "Ainamoi", "county": "Kericho"},
  { "name": "Bureti Ward", "subCounty": "Bureti", "county": "Kericho"},
  { "name": "Belgut Ward", "subCounty": "Belgut", "county": "Kericho"},
  { "name": "Sigowet/Soin Ward", "subCounty": "Sigowet/Soin", "county": "Kericho"},
  { "name": "Kipkelion East Ward", "subCounty": "Kipkelion East", "county": "Kericho"},
  { "name": "Kipkelion West Ward", "subCounty": "Kipkelion West", "county": "Kericho"},
  { "name": "Nyeri Town Ward", "subCounty": "Nyeri Central", "county": "Nyeri"},
  { "name": "Mathira East Ward", "subCounty": "Mathira East", "county": "Nyeri"},
  { "name": "Mathira West Ward", "subCounty": "Mathira West", "county": "Nyeri"},
  { "name": "Othaya Ward", "subCounty": "Othaya", "county": "Nyeri"},
  { "name": "Tetu Ward", "subCounty": "Tetu", "county": "Nyeri"},
  { "name": "Kieni East Ward", "subCounty": "Kieni East", "county": "Nyeri"},
  { "name": "Kieni West Ward", "subCounty": "Kieni West", "county": "Nyeri"},
  { "name": "Mukurweini Ward", "subCounty": "Mukurweini", "county": "Nyeri"},

  { "name": "Westlands Ward", "subCounty": "Westlands", "county": "Nairobi"},
  { "name": "Dagoretti North Ward", "subCounty": "Dagoretti North", "county": "Nairobi"},
  { "name": "Dagoretti South Ward", "subCounty": "Dagoretti South", "county": "Nairobi"},
  { "name": "Langata Ward", "subCounty": "Langata", "county": "Nairobi"},
  { "name": "Kibra Ward", "subCounty": "Kibra", "county": "Nairobi"},
  { "name": "Roysambu Ward", "subCounty": "Roysambu", "county": "Nairobi"},
  { "name": "Kasarani Ward", "subCounty": "Kasarani", "county": "Nairobi"},
  { "name": "Ruaraka Ward", "subCounty": "Ruaraka", "county": "Nairobi"},
  { "name": "Embakasi South Ward", "subCounty": "Embakasi South", "county": "Nairobi"},
  { "name": "Embakasi North Ward", "subCounty": "Embakasi North", "county": "Nairobi"},
  { "name": "Embakasi Central Ward", "subCounty": "Embakasi Central", "county": "Nairobi"},
  { "name": "Embakasi East Ward", "subCounty": "Embakasi East", "county": "Nairobi"},
  { "name": "Embakasi West Ward", "subCounty": "Embakasi West", "county": "Nairobi"},
  { "name": "Makadara Ward", "subCounty": "Makadara", "county": "Nairobi"},
  { "name": "Kamukunji Ward", "subCounty": "Kamukunji", "county": "Nairobi"},
  { "name": "Starehe Ward", "subCounty": "Starehe", "county": "Nairobi"},
  { "name": "Mathare Ward", "subCounty": "Mathare", "county": "Nairobi"},

  { "name": "Meru Town Ward", "subCounty": "Imenti North", "county": "Meru"},
  { "name": "Imenti Central Ward", "subCounty": "Imenti Central", "county": "Meru"},
  { "name": "Imenti South Ward", "subCounty": "Imenti South", "county": "Meru"},
  { "name": "Buuri Ward", "subCounty": "Buuri", "county": "Meru"},
  { "name": "Igembe South Ward", "subCounty": "Igembe South", "county": "Meru"},
  { "name": "Igembe Central Ward", "subCounty": "Igembe Central", "county": "Meru"},
  { "name": "Igembe North Ward", "subCounty": "Igembe North", "county": "Meru"},
  { "name": "Tigania West Ward", "subCounty": "Tigania West", "county": "Meru"},
  { "name": "Tigania East Ward", "subCounty": "Tigania East", "county": "Meru"},

  { "name": "Embu Town Ward", "subCounty": "Manyatta", "county": "Embu"},
  { "name": "Runyenjes Ward", "subCounty": "Runyenjes", "county": "Embu"},
  { "name": "Mbeere South Ward", "subCounty": "Mbeere South", "county": "Embu"},
  { "name": "Mbeere North Ward", "subCounty": "Mbeere North", "county": "Embu"},

  { "name": "Machakos Town Ward", "subCounty": "Machakos Town", "county": "Machakos"},
  { "name": "Mavoko Ward", "subCounty": "Mavoko", "county": "Machakos"},
  { "name": "Kangundo Ward", "subCounty": "Kangundo", "county": "Machakos"},
  { "name": "Matungulu Ward", "subCounty": "Matungulu", "county": "Machakos"},
  { "name": "Kathiani Ward", "subCounty": "Kathiani", "county": "Machakos"},
  { "name": "Yatta Ward", "subCounty": "Yatta", "county": "Machakos"},
  { "name": "Masinga Ward", "subCounty": "Masinga", "county": "Machakos"},
  { "name": "Mwala Ward", "subCounty": "Mwala", "county": "Machakos"},

  { "name": "Wote Ward", "subCounty": "Makueni", "county": "Makueni"},
  { "name": "Mbooni Ward", "subCounty": "Mbooni", "county": "Makueni"},
  { "name": "Kilome Ward", "subCounty": "Kilome", "county": "Makueni"},
  { "name": "Kaiti Ward", "subCounty": "Kaiti", "county": "Makueni"},
  { "name": "Kibwezi West Ward", "subCounty": "Kibwezi West", "county": "Makueni"},
  { "name": "Kibwezi East Ward", "subCounty": "Kibwezi East", "county": "Makueni"},

  { "name": "Kitui Central Ward", "subCounty": "Kitui Central", "county": "Kitui"},
  { "name": "Kitui South Ward", "subCounty": "Kitui South", "county": "Kitui"},
  { "name": "Kitui East Ward", "subCounty": "Kitui East", "county": "Kitui"},
  { "name": "Kitui West Ward", "subCounty": "Kitui West", "county": "Kitui"},
  { "name": "Mwingi North Ward", "subCounty": "Mwingi North", "county": "Kitui"},
  { "name": "Mwingi Central Ward", "subCounty": "Mwingi Central", "county": "Kitui"},
  { "name": "Mwingi West Ward", "subCounty": "Mwingi West", "county": "Kitui"},

  { "name": "Murang'a Town Ward", "subCounty": "Murang'a", "county": "Murang'a"},
  { "name": "Kangema Ward", "subCounty": "Kangema", "county": "Murang'a"},
  { "name": "Mathioya Ward", "subCounty": "Mathioya", "county": "Murang'a"},
  { "name": "Kahuro Ward", "subCounty": "Kahuro", "county": "Murang'a"},
  { "name": "Maragua Ward", "subCounty": "Maragua", "county": "Murang'a"},
  { "name": "Kandara Ward", "subCounty": "Kandara", "county": "Murang'a"},
  { "name": "Gatanga Ward", "subCounty": "Gatanga", "county": "Murang'a"},
  { "name": "Kigumo Ward", "subCounty": "Kigumo", "county": "Murang'a"},

  { "name": "Ol Kalou Ward", "subCounty": "Ol Kalou", "county": "Nyandarua"},
  { "name": "Ol Joro Orok Ward", "subCounty": "Ol Joro Orok", "county": "Nyandarua"},
  { "name": "Ndaragwa Ward", "subCounty": "Ndaragwa", "county": "Nyandarua"},
  { "name": "Kipipiri Ward", "subCounty": "Kipipiri", "county": "Nyandarua"},
  { "name": "Kinangop Ward", "subCounty": "Kinangop", "county": "Nyandarua"},

  { "name": "Kajiado Central Ward", "subCounty": "Kajiado Central", "county": "Kajiado"},
  { "name": "Kajiado North Ward", "subCounty": "Kajiado North", "county": "Kajiado"},
  { "name": "Kajiado East Ward", "subCounty": "Kajiado East", "county": "Kajiado"},
  { "name": "Kajiado West Ward", "subCounty": "Kajiado West", "county": "Kajiado"},
  { "name": "Loitokitok Ward", "subCounty": "Loitokitok", "county": "Kajiado"},
  { "name": "Isinya Ward", "subCounty": "Kajiado East", "county": "Kajiado"},

  { "name": "Narok Town Ward", "subCounty": "Narok Town", "county": "Narok"},
  { "name": "Narok North Ward", "subCounty": "Narok North", "county": "Narok"},
  { "name": "Narok East Ward", "subCounty": "Narok East", "county": "Narok"},
  { "name": "Narok South Ward", "subCounty": "Narok South", "county": "Narok"},
  { "name": "Narok West Ward", "subCounty": "Narok West", "county": "Narok"},
  { "name": "Trans Mara East Ward", "subCounty": "Trans Mara East", "county": "Narok"},
  { "name": "Trans Mara West Ward", "subCounty": "Trans Mara West", "county": "Narok"},

  { "name": "Kisii Central Ward", "subCounty": "Kisii Central", "county": "Kisii"},
  { "name": "Kitutu Chache South Ward", "subCounty": "Kitutu Chache South", "county": "Kisii"},
  { "name": "Kitutu Chache North Ward", "subCounty": "Kitutu Chache North", "county": "Kisii"},
  { "name": "Nyaribari Masaba Ward", "subCounty": "Nyaribari Masaba", "county": "Kisii"},
  { "name": "Nyaribari Chache Ward", "subCounty": "Nyaribari Chache", "county": "Kisii"},
  { "name": "Bomachoge Borabu Ward", "subCounty": "Bomachoge Borabu", "county": "Kisii"},
  { "name": "Bomachoge Chache Ward", "subCounty": "Bomachoge Chache", "county": "Kisii"},
  { "name": "South Mugirango Ward", "subCounty": "South Mugirango", "county": "Kisii"},
  { "name": "Bonchari Ward", "subCounty": "Bonchari", "county": "Kisii"},

  { "name": "Nyamira Town Ward", "subCounty": "Nyamira North", "county": "Nyamira"},
  { "name": "Manga Ward", "subCounty": "Manga", "county": "Nyamira"},
  { "name": "Masaba North Ward", "subCounty": "Masaba North", "county": "Nyamira"},
  { "name": "Borabu Ward", "subCounty": "Borabu", "county": "Nyamira"},

  { "name": "Siaya Town Ward", "subCounty": "Alego Usonga", "county": "Siaya"},
  { "name": "Gem Ward", "subCounty": "Gem", "county": "Siaya"},
  { "name": "Ugenya Ward", "subCounty": "Ugenya", "county": "Siaya"},
  { "name": "Ugunja Ward", "subCounty": "Ugunja", "county": "Siaya"},
  { "name": "Bondo Ward", "subCounty": "Bondo", "county": "Siaya"},
  { "name": "Rarieda Ward", "subCounty": "Rarieda", "county": "Siaya"},

  { "name": "Homa Bay Town Ward", "subCounty": "Homa Bay Town", "county": "Homa Bay"},
  { "name": "Rachuonyo North Ward", "subCounty": "Rachuonyo North", "county": "Homa Bay"},
  { "name": "Rachuonyo East Ward", "subCounty": "Rachuonyo East", "county": "Homa Bay"},
  { "name": "Rachuonyo South Ward", "subCounty": "Rachuonyo South", "county": "Homa Bay"},
  { "name": "Rangwe Ward", "subCounty": "Rangwe", "county": "Homa Bay"},
  { "name": "Suba North Ward", "subCounty": "Suba North", "county": "Homa Bay"},
  { "name": "Suba South Ward", "subCounty": "Suba South", "county": "Homa Bay"},
  { "name": "Ndhiwa Ward", "subCounty": "Ndhiwa", "county": "Homa Bay"},
  { "name": "Mbita Ward", "subCounty": "Mbita", "county": "Homa Bay"},

  { "name": "Migori Town Ward", "subCounty": "Suna East", "county": "Migori"},
  { "name": "Suna West Ward", "subCounty": "Suna West", "county": "Migori"},
  { "name": "Awendo Ward", "subCounty": "Awendo", "county": "Migori"},
  { "name": "Rongo Ward", "subCounty": "Rongo", "county": "Migori"},
  { "name": "Uriri Ward", "subCounty": "Uriri", "county": "Migori"},
  { "name": "Nyatike Ward", "subCounty": "Nyatike", "county": "Migori"},
  { "name": "Kuria West Ward", "subCounty": "Kuria West", "county": "Migori"},
  { "name": "Kuria East Ward", "subCounty": "Kuria East", "county": "Migori"},

  { "name": "Mvita Ward", "subCounty": "Mvita", "county": "Mombasa"},
  { "name": "Changamwe Ward", "subCounty": "Changamwe", "county": "Mombasa"},
  { "name": "Jomvu Ward", "subCounty": "Jomvu", "county": "Mombasa"},
  { "name": "Kisauni Ward", "subCounty": "Kisauni", "county": "Mombasa"},
  { "name": "Likoni Ward", "subCounty": "Likoni", "county": "Mombasa"},
  { "name": "Nyali Ward", "subCounty": "Nyali", "county": "Mombasa"},

  { "name": "Kilifi Town Ward", "subCounty": "Kilifi North", "county": "Kilifi"},
  { "name": "Kilifi South Ward", "subCounty": "Kilifi South", "county": "Kilifi"},
  { "name": "Malindi Ward", "subCounty": "Malindi", "county": "Kilifi"},
  { "name": "Magarini Ward", "subCounty": "Magarini", "county": "Kilifi"},
  { "name": "Ganze Ward", "subCounty": "Ganze", "county": "Kilifi"},
  { "name": "Rabai Ward", "subCounty": "Rabai", "county": "Kilifi"},
  { "name": "Kaloleni Ward", "subCounty": "Kaloleni", "county": "Kilifi"},

  { "name": "Kwale Town Ward", "subCounty": "Matuga", "county": "Kwale"},
  { "name": "Msambweni Ward", "subCounty": "Msambweni", "county": "Kwale"},
  { "name": "Lunga Lunga Ward", "subCounty": "Lunga Lunga", "county": "Kwale"},
  { "name": "Kinango Ward", "subCounty": "Kinango", "county": "Kwale"},

  { "name": "Wundanyi Ward", "subCounty": "Wundanyi", "county": "Taita-Taveta"},
  { "name": "Voi Ward", "subCounty": "Voi", "county": "Taita-Taveta"},
  { "name": "Taveta Ward", "subCounty": "Taveta", "county": "Taita-Taveta"},
  { "name": "Mwatate Ward", "subCounty": "Mwatate", "county": "Taita-Taveta"},

  { "name": "Lamu Town Ward", "subCounty": "Lamu East", "county": "Lamu"},
  { "name": "Mpeketoni Ward", "subCounty": "Lamu West", "county": "Lamu"},

  { "name": "Hola Ward", "subCounty": "Galole", "county": "Tana River"},
  { "name": "Garsen Ward", "subCounty": "Garsen", "county": "Tana River"},
  { "name": "Bura Ward", "subCounty": "Bura", "county": "Tana River"},

  { "name": "Garissa Town Ward", "subCounty": "Garissa Township", "county": "Garissa"},
  { "name": "Balambala Ward", "subCounty": "Balambala", "county": "Garissa"},
  { "name": "Dadaab Ward", "subCounty": "Dadaab", "county": "Garissa"},
  { "name": "Lagdera Ward", "subCounty": "Lagdera", "county": "Garissa"},
  { "name": "Fafi Ward", "subCounty": "Fafi", "county": "Garissa"},
  { "name": "Ijara Ward", "subCounty": "Ijara", "county": "Garissa"},

  { "name": "Wajir Town Ward", "subCounty": "Wajir East", "county": "Wajir"},
  { "name": "Wajir North Ward", "subCounty": "Wajir North", "county": "Wajir"},
  { "name": "Wajir South Ward", "subCounty": "Wajir South", "county": "Wajir"},
  { "name": "Wajir West Ward", "subCounty": "Wajir West", "county": "Wajir"},
  { "name": "Eldas Ward", "subCounty": "Eldas", "county": "Wajir"},
  { "name": "Tarbaj Ward", "subCounty": "Tarbaj", "county": "Wajir"},

  { "name": "Mandera Town Ward", "subCounty": "Mandera East", "county": "Mandera"},
  { "name": "Mandera North Ward", "subCounty": "Mandera North", "county": "Mandera"},
  { "name": "Mandera South Ward", "subCounty": "Mandera South", "county": "Mandera"},
  { "name": "Mandera West Ward", "subCounty": "Mandera West", "county": "Mandera"},
  { "name": "Banissa Ward", "subCounty": "Banissa", "county": "Mandera"},
  { "name": "Lafey Ward", "subCounty": "Lafey", "county": "Mandera"},

  { "name": "Marsabit Town Ward", "subCounty": "Saku", "county": "Marsabit"},
  { "name": "North Horr Ward", "subCounty": "North Horr", "county": "Marsabit"},
  { "name": "Laisamis Ward", "subCounty": "Laisamis", "county": "Marsabit"},
  { "name": "Moyale Ward", "subCounty": "Moyale", "county": "Marsabit"},

  { "name": "Isiolo Town Ward", "subCounty": "Isiolo", "county": "Isiolo"},
  { "name": "Garbatulla Ward", "subCounty": "Garbatulla", "county": "Isiolo"},
  { "name": "Merti Ward", "subCounty": "Merti", "county": "Isiolo"},

  { "name": "Maralal Ward", "subCounty": "Samburu Central", "county": "Samburu"},
  { "name": "Samburu North Ward", "subCounty": "Samburu North", "county": "Samburu"},
  { "name": "Samburu East Ward", "subCounty": "Samburu East", "county": "Samburu"},

  { "name": "Lodwar Ward", "subCounty": "Turkana Central", "county": "Turkana"},
  { "name": "Turkana North Ward", "subCounty": "Turkana North", "county": "Turkana"},
  { "name": "Turkana South Ward", "subCounty": "Turkana South", "county": "Turkana"},
  { "name": "Turkana East Ward", "subCounty": "Turkana East", "county": "Turkana"},
  { "name": "Turkana West Ward", "subCounty": "Turkana West", "county": "Turkana"},
  { "name": "Loima Ward", "subCounty": "Loima", "county": "Turkana"},

  { "name": "Kapenguria Ward", "subCounty": "West Pokot", "county": "West Pokot"},
  { "name": "Pokot South Ward", "subCounty": "Pokot South", "county": "West Pokot"},
  { "name": "Pokot North Ward", "subCounty": "Pokot North", "county": "West Pokot"},
  { "name": "Pokot Central Ward", "subCounty": "Pokot Central", "county": "West Pokot"},

  { "name": "Iten Ward", "subCounty": "Keiyo North", "county": "Elgeyo-Marakwet"},
  { "name": "Keiyo South Ward", "subCounty": "Keiyo South", "county": "Elgeyo-Marakwet"},
  { "name": "Marakwet East Ward", "subCounty": "Marakwet East", "county": "Elgeyo-Marakwet"},
  { "name": "Marakwet West Ward", "subCounty": "Marakwet West", "county": "Elgeyo-Marakwet"},

  { "name": "Kabarnet Ward", "subCounty": "Baringo Central", "county": "Baringo"},
  { "name": "Baringo North Ward", "subCounty": "Baringo North", "county": "Baringo"},
  { "name": "Baringo South Ward", "subCounty": "Baringo South", "county": "Baringo"},
  { "name": "Eldama Ravine Ward", "subCounty": "Koibatek", "county": "Baringo"},
  { "name": "Mogotio Ward", "subCounty": "Mogotio", "county": "Baringo"},
  { "name": "Tiaty Ward", "subCounty": "Tiaty", "county": "Baringo"},

  { "name": "Busia Town Ward", "subCounty": "Busia", "county": "Busia"},
  { "name": "Teso North Ward", "subCounty": "Teso North", "county": "Busia"},
  { "name": "Teso South Ward", "subCounty": "Teso South", "county": "Busia"},
  { "name": "Nambale Ward", "subCounty": "Nambale", "county": "Busia"},
  { "name": "Butula Ward", "subCounty": "Butula", "county": "Busia"},
  { "name": "Samia Ward", "subCounty": "Samia", "county": "Busia"},
  { "name": "Budalangi Ward", "subCounty": "Budalangi", "county": "Busia"},

  { "name": "Chuka Town Ward", "subCounty": "Chuka/Igambangombe", "county": "Tharaka-Nithi"},
  { "name": "Tharaka North Ward", "subCounty": "Tharaka North", "county": "Tharaka-Nithi"},
  { "name": "Tharaka South Ward", "subCounty": "Tharaka South", "county": "Tharaka-Nithi"},
  { "name": "Maara Ward", "subCounty": "Maara", "county": "Tharaka-Nithi"},
]

############################################################################################################################
COUNTY AND SUBCOUNTY
############################################################################################################################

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