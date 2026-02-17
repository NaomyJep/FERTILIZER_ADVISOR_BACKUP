import random
from django.utils.text import slugify
from django.db import transaction
from decimal import Decimal
from apps.core.models import (
    County, SubCounty, Ward, SoilTestingCentre, 
    Fertilizer, CentreFertilizerStock
) 

soiltesting_centres_data = [
  {
    "No": 1,
    "County": "Nairobi",
    "SubCounty": "Dagoretti South",
    "Ward": "Mutu-ini",
    "Organization": "KALRO",
    "Lab Name": "KALRO National Soil Lab",
    "Lat": -1.2986,
    "Long": 36.7598,
    "Ownership": "Government/Research",
    "Contact": "info@kalro.org",
    "Website": "www.kalro.org"
  },
  {
    "No": 2,
    "County": "Nairobi",
    "SubCounty": "Westlands",
    "Ward": "Parklands/highridge",
    "Organization": "UoN",
    "Lab Name": "UoN Soil & Plant Lab",
    "Lat": -1.263,
    "Long": 36.807,
    "Ownership": "Research",
    "Contact": "soil@uonbi.ac.ke",
    "Website": "www.uonbi.ac.ke"
  },
  {
    "No": 3,
    "County": "Nairobi",
    "SubCounty": "Kasarani",
    # "Ward": "Ruaraka",
    "Ward": "Mathare North",
    "Organization": "ILRI",
    "Lab Name": "ILRI Soil Lab",
    "Lat": -1.2285,
    "Long": 36.8876,
    "Ownership": "International",
    "Contact": "ilri@cgiar.org",
    "Website": "www.ilri.org"
  },
  {
    "No": 4,
    "County": "Nairobi",
    "SubCounty": "Embakasi South",
    "Ward": "Pipeline",
    "Organization": "CNLS",
    "Lab Name": "CNLS Nairobi",
    "Lat": -1.3201,
    "Long": 36.9123,
    "Ownership": "Private",
    "Contact": "info@cnls.co.ke",
    "Website": "www.cnls.co.ke"
  },
  {
    "No": 5,
    "County": "Nairobi",
    "SubCounty": "Langata",
    "Ward": "Karen",
    "Organization": "SGS",
    "Lab Name": "SGS Agriculture Lab",
    "Lat": -1.3195,
    "Long": 36.7073,
    "Ownership": "International",
    "Contact": "ke.agri@sgs.com",
    "Website": "www.sgs.co.ke"
  },
  {
    "No": 6,
    "County": "Nairobi",
    "SubCounty": "Langata",
    "Ward": "Karen",
    "Organization": "Bureau Veritas",
    "Lab Name": "BV Soil Lab",
    "Lat": -1.3211,
    "Long": 36.706,
    "Ownership": "International",
    "Contact": "info.ke@bureauveritas.com",
    "Website": "www.bureauveritas.co.ke"
  },
  {
    "No": 7,
    "County": "Nairobi",
    "SubCounty": "Embakasi East",
    "Ward": "Upper Savanna",
    "Organization": "MEA Ltd",
    "Lab Name": "MEA Soil Lab Nairobi",
    "Lat": -1.3324,
    "Long": 36.9341,
    "Ownership": "Private",
    "Contact": "info@mea.co.ke",
    "Website": "www.mea.co.ke"
  },
  {
    "No": 8,
    "County": "Nairobi",
    "SubCounty": "Starehe",
    "Ward": "Nairobi South",
    "Organization": "CropCare",
    "Lab Name": "CropCare Soil Lab",
    "Lat": -1.3004,
    "Long": 36.8241,
    "Ownership": "Private",
    "Contact": "info@cropcare.co.ke",
    "Website": "www.cropcare.co.ke"
  },
  {
    "No": 9,
    "County": "Nairobi",
    "SubCounty": "Roysambu",
    "Ward": "Githurai",
    "Organization": "County Govt",
    "Lab Name": "Githurai Soil Centre",
    "Lat": -1.2132,
    "Long": 36.8976,
    "Ownership": "Government",
    "Contact": "agri@nairobi.go.ke",
    "Website": "www.nairobi.go.ke"
  },
  {
    "No": 10,
    "County": "Nairobi",
    "SubCounty": "Mathare",
    "Ward": "Hospital",
    "Organization": "County Govt",
    "Lab Name": "Mathare Soil Unit",
    "Lat": -1.2589,
    "Long": 36.8602,
    "Ownership": "Government",
    "Contact": "agri@nairobi.go.ke",
    "Website": "www.nairobi.go.ke"
  },
  {
    "No": 11,
    "County": "Kiambu",
    "SubCounty": "Kiambu Town",
    "Ward": "Kiambu Township",
    "Organization": "KALRO",
    "Lab Name": "KALRO Kiambu Soil Lab",
    "Lat": -1.1714,
    "Long": 36.8356,
    "Ownership": "Government/Research",
    "Contact": "kiambu@kalro.org",
    "Website": "www.kalro.org"
  },
  {
    "No": 12,
    "County": "Kiambu",
    "SubCounty": "Ruiru",
    "Ward": "Gatongora",
    "Organization": "MEA",
    "Lab Name": "MEA Ruiru Soil Lab",
    "Lat": -1.1483,
    "Long": 36.9635,
    "Ownership": "Private",
    "Contact": "info@mea.co.ke",
    "Website": "www.mea.co.ke"
  },
  {
    "No": 13,
    "County": "Kiambu",
    "SubCounty": "Limuru",
    "Ward": "Limuru Central",
    "Organization": "County Govt",
    "Lab Name": "Limuru Soil Centre",
    "Lat": -1.1067,
    "Long": 36.6428,
    "Ownership": "Government",
    "Contact": "agri@kiambu.go.ke",
    "Website": "www.kiambu.go.ke"
  },
  {
    "No": 14,
    "County": "Kiambu",
    # "SubCounty": "Gatundu North",
    "SubCounty": "Gatundu South",
    "Ward": "Kiganjo",
    "Organization": "County Govt",
    "Lab Name": "Gatundu Soil Lab",
    "Lat": -0.9914,
    "Long": 36.8611,
    "Ownership": "Government",
    "Contact": "agri@kiambu.go.ke",
    "Website": "www.kiambu.go.ke"
  },
  {
    "No": 15,
    "County": "Kiambu",
    "SubCounty": "Thika Town",
    "Ward": "Thika Township",
    "Organization": "MKU",
    "Lab Name": "MKU Soil Testing Lab",
    "Lat": -1.0396,
    "Long": 37.0901,
    "Ownership": "Research",
    "Contact": "soil@mku.ac.ke",
    "Website": "www.mku.ac.ke"
  },
  {
    "No": 16,
    "County": "Kiambu",
    "SubCounty": "Kikuyu",
    # "Ward": "Zambezi",
    "Ward": "Kikuyu",
    "Organization": "Private Agrovet",
    "Lab Name": "Zambezi Soil Point",
    "Lat": -1.2498,
    "Long": 36.6672,
    "Ownership": "Private",
    "Contact": "zambezisoil@gmail.com",
    "Website": "N/A"
  },
  {
    "No": 17,
    "County": "Nakuru",
    "SubCounty": "Njoro",
    "Ward": "Njoro",
    "Organization": "Egerton Univ",
    "Lab Name": "Egerton Soil Lab",
    "Lat": -0.3347,
    "Long": 35.9451,
    "Ownership": "Research",
    "Contact": "soil@egerton.ac.ke",
    "Website": "www.egerton.ac.ke"
  },
  {
    "No": 18,
    "County": "Nakuru",
    "SubCounty": "Naivasha",
    "Ward": "Viwandani",
    "Organization": "KALRO",
    "Lab Name": "KALRO Naivasha Soil Lab",
    "Lat": -0.7164,
    "Long": 36.4317,
    "Ownership": "Government/Research",
    "Contact": "naivasha@kalro.org",
    "Website": "www.kalro.org"
  },
  {
    "No": 19,
    "County": "Nakuru",
    "SubCounty": "Molo",
    "Ward": "Molo",
    "Organization": "County Govt",
    "Lab Name": "Molo Soil Centre",
    "Lat": -0.2503,
    "Long": 35.7364,
    "Ownership": "Government",
    "Contact": "agri@nakuru.go.ke",
    "Website": "www.nakuru.go.ke"
  },
  {
    "No": 20,
    "County": "Nakuru",
    # "SubCounty": "Rongai",
    "SubCounty": "Nakuru East",
    "Ward": "Menengai",
    "Organization": "County Govt",
    "Lab Name": "Rongai Soil Lab",
    "Lat": -0.2194,
    "Long": 35.8612,
    "Ownership": "Government",
    "Contact": "agri@nakuru.go.ke",
    "Website": "www.nakuru.go.ke"
  },
  {
    "No": 21,
    "County": "Nakuru",
    "SubCounty": "Kuresoi South",
    "Ward": "Amalo",
    "Organization": "County Govt",
    "Lab Name": "Amalo Soil Unit",
    "Lat": -0.4311,
    "Long": 35.6593,
    "Ownership": "Government",
    "Contact": "agri@nakuru.go.ke",
    "Website": "www.nakuru.go.ke"
  },
  {
    "No": 22,
    "County": "Kakamega",
    "SubCounty": "Lurambi",
    "Ward": "Butsotso East",
    "Organization": "KALRO",
    "Lab Name": "KALRO Kakamega Soil Lab",
    "Lat": 0.2847,
    "Long": 34.7523,
    "Ownership": "Government/Research",
    "Contact": "kakamega@kalro.org",
    "Website": "www.kalro.org"
  },
  {
    "No": 23,
    "County": "Kakamega",
    "SubCounty": "Mumias East",
    # "Ward": "Malaha",
    "Ward": "Malaha Isongo Makunga",
    "Organization": "County Govt",
    "Lab Name": "Mumias Soil Centre",
    "Lat": 0.3417,
    "Long": 34.4863,
    "Ownership": "Government",
    "Contact": "agri@kakamega.go.ke",
    "Website": "www.kakamega.go.ke"
  },
  {
    "No": 24,
    "County": "Kakamega",
    "SubCounty": "Shinyalu",
    "Ward": "Isukha South",
    "Organization": "County Govt",
    "Lab Name": "Shinyalu Soil Lab",
    "Lat": 0.1629,
    "Long": 34.8144,
    "Ownership": "Government",
    "Contact": "agri@kakamega.go.ke",
    "Website": "www.kakamega.go.ke"
  },
  {
    "No": 25,
    "County": "Machakos",
    "SubCounty": "Machakos",
    "Ward": "Mua",
    "Organization": "County Govt",
    "Lab Name": "Machakos Soil Lab",
    "Lat": -1.5174,
    "Long": 37.2638,
    "Ownership": "Government",
    "Contact": "agri@machakos.go.ke",
    "Website": "www.machakos.go.ke"
  },
  {
    "No": 26,
    "County": "Machakos",
    "SubCounty": "Kangundo",
    # "Ward": "Kivaani",
    "Ward": "Kangundo East",
    "Organization": "County Govt",
    "Lab Name": "Kangundo Soil Centre",
    "Lat": -1.3032,
    "Long": 37.3486,
    "Ownership": "Government",
    "Contact": "agri@machakos.go.ke",
    "Website": "www.machakos.go.ke"
  },
  {
    "No": 27,
    "County": "Machakos",
    "SubCounty": "Masinga",
    "Ward": "Ekalakala",
    "Organization": "County Govt",
    "Lab Name": "Ekalakala Soil Lab",
    "Lat": -1.3054,
    "Long": 37.4882,
    "Ownership": "Government",
    "Contact": "agri@machakos.go.ke",
    "Website": "www.machakos.go.ke"
  }
]

def get_realistic_pricing(centre_type, organization):
    """
    Generate realistic pricing based on centre type and organization
    """
    base_prices = {
        'government': {
            'basic': (800, 1200),
            'full': (2000, 3000)
        },
        'private': {
            'basic': (1500, 2500),
            'full': (3500, 6000)
        },
        'university': {
            'basic': (1000, 1800),
            'full': (2500, 4000)
        },
        'ngo': {
            'basic': (1000, 2000),
            'full': (3000, 5000)
        }
    }
    
    # Default to private if not found
    price_range = base_prices.get(centre_type, base_prices['private'])
    
    # Adjust for specific high-end organizations
    if organization in ['SGS', 'Bureau Veritas']:
        price_range = {
            'basic': (2000, 3000),
            'full': (5000, 8000)
        }
    
    basic_min, basic_max = price_range['basic']
    full_min, full_max = price_range['full']
    
    return {
        'basic': round(random.uniform(basic_min, basic_max), 2),
        'full': round(random.uniform(full_min, full_max), 2)
    }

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
    
    # Mapping of Ownership from JSON to TYPE_CHOICES in model
    ownership_type_mapping = {
        'Government/Research': 'government',
        'Research': 'university',
        'International': 'private',
        'Private': 'private',
        'Government': 'government',
        'NGO/Research Centre': 'ngo'
    }

    # Default values for missing fields in your data
    default_values = {
        'operating_hours': 'Mon-Fri 8:00 AM - 5:00 PM',
        'turnaround_days': 7,
        'basic_test_price_kes': 1500.00,  # Default basic test price
        'full_test_price_kes': 3500.00,   # Default full test price
        'contact_phone': '020-0000000',  # Default contact phone
        'accreditation': 'Ministry of Agriculture'
    }

    # Services offered based on organization type
    services_mapping = {
        'KALRO': ['NPK_testing', 'micronutrient_analysis', 'organic_matter', 'ph_testing', 'recommendations'],
        'UoN': ['NPK_testing', 'heavy_metal_testing', 'texture_analysis', 'ph_testing', 'research_analysis'],
        'ILRI': ['NPK_testing', 'soil_health_assessment', 'research_analysis', 'international_standards'],
        'CNLS': ['NPK_testing', 'ph_testing', 'basic_soil_analysis', 'commercial_testing'],
        'SGS': ['NPK_testing', 'certified_analysis', 'export_compliance', 'full_spectrum_testing'],
        'Bureau Veritas': ['certified_testing', 'export_documentation', 'full_soil_analysis', 'quality_assurance'],
        'MEA Ltd': ['NPK_testing', 'ph_testing', 'basic_analysis', 'fertilizer_recommendations'],
        'CropCare': ['NPK_testing', 'disease_screening', 'ph_testing', 'crop_specific_recommendations'],
        'County Govt': ['NPK_testing', 'basic_soil_test', 'government_subsidized', 'extension_advice'],
        'MKU': ['NPK_testing', 'academic_research', 'student_projects', 'ph_testing'],
        'Private Agrovet': ['basic_soil_test', 'rapid_testing', 'fertilizer_advice'],
        'Egerton Univ': ['NPK_testing', 'academic_research', 'advanced_analysis', 'student_supervised'],
        'UoN': ['NPK_testing', 'research_analysis', 'phd_research', 'advanced_laboratory']
    }

    for item in soiltesting_centres_data:
        try:
            # --------------------
            # Map county name
            # --------------------
            county_name = item['County']

            # Standardize county names
            county_name_mapping = {
                'Nairobi': 'Nairobi',
                'Kiambu': 'Kiambu',
                'Nakuru': 'Nakuru',
                'Kakamega': 'Kakamega',
                'Machakos': 'Machakos'
            }
            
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
            # sub_county_name = item['SubCounty']
            # sub_county, sub_created = SubCounty.objects.get_or_create(
            #     name=sub_county_name,
            #     county=county,
            #     defaults={'code': f"{county.code}_{sub_county_name.replace(' ', '_').upper()}"}
            # )
            sub_county_name = item['SubCounty']

            try:
                sub_county = SubCounty.objects.get(name__iexact=item['SubCounty'], county=county)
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
            # Map Ownership to centre_type
            # --------------------
            ownership = item.get('Ownership', 'Private')
            centre_type = ownership_type_mapping.get(ownership, 'private')
            
            # Special cases for specific organizations
            if item['Organization'] == 'UoN' or item['Organization'] == 'Egerton Univ' or item['Organization'] == 'MKU':
                centre_type = 'university'
            elif item['Organization'] == 'ILRI':
                centre_type = 'ngo'
            elif 'KALRO' in item['Organization']:
                centre_type = 'government'
            
            # --------------------
            # Map services offered based on organization
            # --------------------
            organization = item['Organization']
            services = services_mapping.get(organization, ['NPK_testing', 'basic_soil_analysis', 'ph_testing'])
            
            # Add specific services based on ownership
            if centre_type == 'government':
                services.append('government_subsidized')
                services.append('extension_services')
            elif centre_type == 'university':
                services.append('academic_research')
                services.append('student_projects')
            elif centre_type == 'private':
                services.append('commercial_testing')
            
            # --------------------
            # Create or update SoilTestingCentre
            # --------------------
            # Prepare address
            address = f"{item.get('Ward', '')}, {sub_county_name}, {county_name}"
            
            # Check if centre already exists
            existing_centre = SoilTestingCentre.objects.filter(
                name=item['Lab Name'],
                county=county,
                sub_county=sub_county
            ).first()
            
            if existing_centre:
                # Update existing centre
                existing_centre.centre_type = centre_type
                existing_centre.address = address
                existing_centre.latitude = item['Lat']
                existing_centre.longitude = item['Long']
                existing_centre.contact_email = item.get('Contact', '')
                existing_centre.website = item.get('Website', '')
                existing_centre.services_offered = services
                existing_centre.save()
                updated_count += 1
                print(f"Updated: {existing_centre.name}")
            
            else:
                # Instead of using default values, use realistic pricing:
                pricing = get_realistic_pricing(centre_type, organization)

                # Create new centre
                SoilTestingCentre.objects.create(
                    name=item['Lab Name'],
                    centre_type=centre_type,
                    county=county,
                    sub_county=sub_county,
                    address=address,
                    latitude=item['Lat'],
                    longitude=item['Long'],
                    contact_phone=default_values['contact_phone'],
                    contact_email=item.get('Contact', ''),
                    website=item.get('Website', ''),
                    operating_hours=default_values['operating_hours'],
                    services_offered=services,
                    turnaround_days=default_values['turnaround_days'],
                    basic_test_price_kes=pricing['basic'],  # Use realistic pricing
                    full_test_price_kes=pricing['full'],    # Use realistic pricing
                    accreditation=default_values['accreditation']
                )
                created_count += 1
                print(f"Created: {item['Lab Name']}")
                
        except Exception as e:
            print(f"Error processing {item.get('Lab Name', 'Unknown')}: {str(e)}")
            skipped_count += 1
            continue
    
    # Print summary
    print("\n" + "="*50)
    print("SOIL TESTING CENTRES SEEDING SUMMARY")
    print("="*50)
    print(f"Total records in soiltesting_centres_data: {len(soiltesting_centres_data)}")
    print(f"Created: {created_count}")
    print(f"Updated: {updated_count}")
    print(f"Skipped: {skipped_count}")
    print(f"Successfully processed: {created_count + updated_count}")
    print("="*50)


####################
### RUN IN SHELL ###
####################

# exec(open("apps/utils/seed_soil_testing_centres.py", encoding='utf-8').read())
# run()