export interface Ward {
  name: string;
  subCounty: string;
  county: string;
  latitude: number;
  longitude: number;
}

export const counties = [
  "Baringo", "Bomet", "Bungoma", "Busia", "Elgeyo-Marakwet", "Embu", "Garissa",
  "Homa Bay", "Isiolo", "Kajiado", "Kakamega", "Kericho", "Kiambu", "Kilifi",
  "Kirinyaga", "Kisii", "Kisumu", "Kitui", "Kwale", "Laikipia", "Lamu",
  "Machakos", "Makueni", "Mandera", "Marsabit", "Meru", "Migori", "Mombasa",
  "Murang'a", "Nairobi", "Nakuru", "Nandi", "Narok", "Nyamira", "Nyandarua",
  "Nyeri", "Samburu", "Siaya", "Taita-Taveta", "Tana River", "Tharaka-Nithi",
  "Trans-Nzoia", "Turkana", "Uasin Gishu", "Vihiga", "Wajir", "West Pokot"
];

// Comprehensive wards data covering all 47 counties
export const sampleWards: Ward[] = [
  // Nakuru County
  { name: "Subukia Ward", subCounty: "Subukia", county: "Nakuru", latitude: -0.0076, longitude: 36.2031 },
  { name: "Mauche Ward", subCounty: "Njoro", county: "Nakuru", latitude: -0.3422, longitude: 35.9486 },
  { name: "Njoro Ward", subCounty: "Njoro", county: "Nakuru", latitude: -0.3333, longitude: 35.9500 },
  { name: "Molo Ward", subCounty: "Molo", county: "Nakuru", latitude: -0.2500, longitude: 35.7333 },
  { name: "Elburgon Ward", subCounty: "Molo", county: "Nakuru", latitude: -0.2667, longitude: 35.7167 },
  { name: "Naivasha East Ward", subCounty: "Naivasha", county: "Nakuru", latitude: -0.7167, longitude: 36.4333 },
  { name: "Naivasha Central Ward", subCounty: "Naivasha", county: "Nakuru", latitude: -0.7180, longitude: 36.4310 },
  { name: "Gilgil Ward", subCounty: "Gilgil", county: "Nakuru", latitude: -0.4953, longitude: 36.3189 },
  { name: "Nakuru Town East Ward", subCounty: "Nakuru Town East", county: "Nakuru", latitude: -0.2833, longitude: 36.0667 },
  { name: "Nakuru Town West Ward", subCounty: "Nakuru Town West", county: "Nakuru", latitude: -0.2900, longitude: 36.0600 },
  { name: "Bahati Ward", subCounty: "Bahati", county: "Nakuru", latitude: -0.1333, longitude: 36.1167 },
  { name: "Kuresoi South Ward", subCounty: "Kuresoi South", county: "Nakuru", latitude: -0.3500, longitude: 35.6500 },

  // Vihiga County
  { name: "Luanda South Ward", subCounty: "Luanda", county: "Vihiga", latitude: -0.0122, longitude: 34.5631 },
  { name: "Luanda East Ward", subCounty: "Luanda", county: "Vihiga", latitude: -0.0100, longitude: 34.5700 },
  { name: "Emuhaya Ward", subCounty: "Emuhaya", county: "Vihiga", latitude: 0.0167, longitude: 34.6000 },
  { name: "Hamisi Ward", subCounty: "Hamisi", county: "Vihiga", latitude: 0.0500, longitude: 34.7833 },
  { name: "Sabatia Ward", subCounty: "Sabatia", county: "Vihiga", latitude: 0.1000, longitude: 34.7500 },

  // Nandi County
  { name: "Chemelil/Chemase Ward", subCounty: "Tinderet", county: "Nandi", latitude: -0.0156, longitude: 35.0394 },
  { name: "Kapsabet Ward", subCounty: "Kapsabet", county: "Nandi", latitude: 0.2006, longitude: 35.1003 },
  { name: "Nandi Hills Ward", subCounty: "Nandi Hills", county: "Nandi", latitude: 0.0500, longitude: 35.1833 },
  { name: "Aldai Ward", subCounty: "Aldai", county: "Nandi", latitude: 0.1167, longitude: 35.0167 },
  { name: "Chesumei Ward", subCounty: "Chesumei", county: "Nandi", latitude: 0.3000, longitude: 35.1167 },
  { name: "Mosop Ward", subCounty: "Mosop", county: "Nandi", latitude: 0.4500, longitude: 35.0500 },

  // Uasin Gishu County
  { name: "Eldoret East Ward", subCounty: "Moiben", county: "Uasin Gishu", latitude: 0.5143, longitude: 35.2698 },
  { name: "Chepkoilel Ward", subCounty: "Moiben", county: "Uasin Gishu", latitude: 0.5617, longitude: 35.3246 },
  { name: "Kapsoya Ward", subCounty: "Kapsaret", county: "Uasin Gishu", latitude: 0.5000, longitude: 35.2500 },
  { name: "Langas Ward", subCounty: "Kapsaret", county: "Uasin Gishu", latitude: 0.4833, longitude: 35.2667 },
  { name: "Turbo Ward", subCounty: "Turbo", county: "Uasin Gishu", latitude: 0.6333, longitude: 35.0667 },
  { name: "Ainabkoi Ward", subCounty: "Ainabkoi", county: "Uasin Gishu", latitude: 0.3833, longitude: 35.4333 },
  { name: "Soy Ward", subCounty: "Soy", county: "Uasin Gishu", latitude: 0.7000, longitude: 35.1167 },

  // Bomet County
  { name: "Sotik Ward", subCounty: "Sotik", county: "Bomet", latitude: -0.6818, longitude: 35.1141 },
  { name: "Bomet Central Ward", subCounty: "Bomet Central", county: "Bomet", latitude: -0.7833, longitude: 35.3333 },
  { name: "Bomet East Ward", subCounty: "Bomet East", county: "Bomet", latitude: -0.7500, longitude: 35.4000 },
  { name: "Chepalungu Ward", subCounty: "Chepalungu", county: "Bomet", latitude: -0.9000, longitude: 35.2000 },
  { name: "Konoin Ward", subCounty: "Konoin", county: "Bomet", latitude: -0.6000, longitude: 35.3500 },

  // Laikipia County
  { name: "Kabazi Ward", subCounty: "Laikipia East", county: "Laikipia", latitude: 0.0156, longitude: 36.8761 },
  { name: "Nanyuki Ward", subCounty: "Laikipia East", county: "Laikipia", latitude: 0.0167, longitude: 37.0667 },
  { name: "Rumuruti Ward", subCounty: "Laikipia North", county: "Laikipia", latitude: 0.2667, longitude: 36.5333 },
  { name: "Nyahururu Ward", subCounty: "Laikipia West", county: "Laikipia", latitude: 0.0333, longitude: 36.3667 },

  // Kirinyaga County
  { name: "Mwea Ward", subCounty: "Mwea", county: "Kirinyaga", latitude: -0.6590, longitude: 37.3537 },
  { name: "Kerugoya Ward", subCounty: "Kirinyaga Central", county: "Kirinyaga", latitude: -0.4989, longitude: 37.2833 },
  { name: "Gichugu Ward", subCounty: "Gichugu", county: "Kirinyaga", latitude: -0.4500, longitude: 37.3333 },
  { name: "Ndia Ward", subCounty: "Ndia", county: "Kirinyaga", latitude: -0.5000, longitude: 37.2500 },

  // Kiambu County
  { name: "Githunguri Ward", subCounty: "Githunguri", county: "Kiambu", latitude: -1.0456, longitude: 36.7891 },
  { name: "Ruiru Ward", subCounty: "Ruiru", county: "Kiambu", latitude: -1.1489, longitude: 36.9604 },
  { name: "Thika Ward", subCounty: "Thika Town", county: "Kiambu", latitude: -1.0334, longitude: 37.0693 },
  { name: "Limuru Ward", subCounty: "Limuru", county: "Kiambu", latitude: -1.1061, longitude: 36.6453 },
  { name: "Kikuyu Ward", subCounty: "Kikuyu", county: "Kiambu", latitude: -1.2500, longitude: 36.6833 },
  { name: "Kabete Ward", subCounty: "Kabete", county: "Kiambu", latitude: -1.2500, longitude: 36.7333 },
  { name: "Gatundu South Ward", subCounty: "Gatundu South", county: "Kiambu", latitude: -1.0000, longitude: 36.9333 },
  { name: "Gatundu North Ward", subCounty: "Gatundu North", county: "Kiambu", latitude: -0.9500, longitude: 36.9500 },
  { name: "Juja Ward", subCounty: "Juja", county: "Kiambu", latitude: -1.1000, longitude: 37.0167 },
  { name: "Kiambaa Ward", subCounty: "Kiambaa", county: "Kiambu", latitude: -1.1833, longitude: 36.8167 },
  { name: "Lari Ward", subCounty: "Lari", county: "Kiambu", latitude: -1.1000, longitude: 36.5833 },

  // Trans-Nzoia County
  { name: "Kitale Ward", subCounty: "Kitale", county: "Trans-Nzoia", latitude: 1.0167, longitude: 35.0000 },
  { name: "Endebess Ward", subCounty: "Endebess", county: "Trans-Nzoia", latitude: 1.0833, longitude: 34.7833 },
  { name: "Kwanza Ward", subCounty: "Kwanza", county: "Trans-Nzoia", latitude: 0.8833, longitude: 34.9500 },
  { name: "Saboti Ward", subCounty: "Saboti", county: "Trans-Nzoia", latitude: 1.0500, longitude: 34.8500 },
  { name: "Cherangany Ward", subCounty: "Cherangany", county: "Trans-Nzoia", latitude: 1.0333, longitude: 35.1333 },

  // Bungoma County
  { name: "Bungoma Central Ward", subCounty: "Bungoma Central", county: "Bungoma", latitude: 0.5635, longitude: 34.5606 },
  { name: "Webuye East Ward", subCounty: "Webuye East", county: "Bungoma", latitude: 0.5833, longitude: 34.7667 },
  { name: "Webuye West Ward", subCounty: "Webuye West", county: "Bungoma", latitude: 0.6000, longitude: 34.7333 },
  { name: "Kimilili Ward", subCounty: "Kimilili", county: "Bungoma", latitude: 0.7833, longitude: 34.7167 },
  { name: "Kanduyi Ward", subCounty: "Kanduyi", county: "Bungoma", latitude: 0.5500, longitude: 34.5833 },
  { name: "Mt Elgon Ward", subCounty: "Mt Elgon", county: "Bungoma", latitude: 0.9333, longitude: 34.5333 },
  { name: "Tongaren Ward", subCounty: "Tongaren", county: "Bungoma", latitude: 0.7167, longitude: 34.9000 },

  // Kakamega County
  { name: "Kakamega Central Ward", subCounty: "Kakamega Central", county: "Kakamega", latitude: 0.2827, longitude: 34.7519 },
  { name: "Lurambi Ward", subCounty: "Lurambi", county: "Kakamega", latitude: 0.2833, longitude: 34.7500 },
  { name: "Navakholo Ward", subCounty: "Navakholo", county: "Kakamega", latitude: 0.3167, longitude: 34.6000 },
  { name: "Likuyani Ward", subCounty: "Likuyani", county: "Kakamega", latitude: 0.4333, longitude: 34.8500 },
  { name: "Malava Ward", subCounty: "Malava", county: "Kakamega", latitude: 0.4333, longitude: 34.8167 },
  { name: "Butere Ward", subCounty: "Butere", county: "Kakamega", latitude: 0.2000, longitude: 34.5000 },
  { name: "Mumias East Ward", subCounty: "Mumias East", county: "Kakamega", latitude: 0.3500, longitude: 34.4833 },
  { name: "Mumias West Ward", subCounty: "Mumias West", county: "Kakamega", latitude: 0.3333, longitude: 34.4500 },

  // Kisumu County
  { name: "Kisumu Central Ward", subCounty: "Kisumu Central", county: "Kisumu", latitude: -0.0917, longitude: 34.7680 },
  { name: "Kisumu East Ward", subCounty: "Kisumu East", county: "Kisumu", latitude: -0.0833, longitude: 34.8000 },
  { name: "Kisumu West Ward", subCounty: "Kisumu West", county: "Kisumu", latitude: -0.1000, longitude: 34.7333 },
  { name: "Nyakach Ward", subCounty: "Nyakach", county: "Kisumu", latitude: -0.2500, longitude: 34.9167 },
  { name: "Muhoroni Ward", subCounty: "Muhoroni", county: "Kisumu", latitude: -0.1500, longitude: 35.2000 },
  { name: "Nyando Ward", subCounty: "Nyando", county: "Kisumu", latitude: -0.1667, longitude: 35.0167 },

  // Kericho County
  { name: "Kericho Ward", subCounty: "Kericho", county: "Kericho", latitude: -0.3689, longitude: 35.2863 },
  { name: "Ainamoi Ward", subCounty: "Ainamoi", county: "Kericho", latitude: -0.3500, longitude: 35.3000 },
  { name: "Bureti Ward", subCounty: "Bureti", county: "Kericho", latitude: -0.4500, longitude: 35.2000 },
  { name: "Belgut Ward", subCounty: "Belgut", county: "Kericho", latitude: -0.3000, longitude: 35.3333 },
  { name: "Sigowet/Soin Ward", subCounty: "Sigowet/Soin", county: "Kericho", latitude: -0.2167, longitude: 35.3500 },
  { name: "Kipkelion East Ward", subCounty: "Kipkelion East", county: "Kericho", latitude: -0.2000, longitude: 35.4500 },
  { name: "Kipkelion West Ward", subCounty: "Kipkelion West", county: "Kericho", latitude: -0.1833, longitude: 35.4000 },

  // Nyeri County
  { name: "Nyeri Town Ward", subCounty: "Nyeri Central", county: "Nyeri", latitude: -0.4197, longitude: 36.9553 },
  { name: "Mathira East Ward", subCounty: "Mathira East", county: "Nyeri", latitude: -0.4333, longitude: 37.0500 },
  { name: "Mathira West Ward", subCounty: "Mathira West", county: "Nyeri", latitude: -0.4500, longitude: 37.0000 },
  { name: "Othaya Ward", subCounty: "Othaya", county: "Nyeri", latitude: -0.5500, longitude: 36.9333 },
  { name: "Tetu Ward", subCounty: "Tetu", county: "Nyeri", latitude: -0.4667, longitude: 36.9833 },
  { name: "Kieni East Ward", subCounty: "Kieni East", county: "Nyeri", latitude: -0.3167, longitude: 37.0500 },
  { name: "Kieni West Ward", subCounty: "Kieni West", county: "Nyeri", latitude: -0.2833, longitude: 36.9500 },
  { name: "Mukurweini Ward", subCounty: "Mukurweini", county: "Nyeri", latitude: -0.5333, longitude: 37.0167 },

  // Nairobi County
  { name: "Westlands Ward", subCounty: "Westlands", county: "Nairobi", latitude: -1.2500, longitude: 36.8000 },
  { name: "Dagoretti North Ward", subCounty: "Dagoretti North", county: "Nairobi", latitude: -1.2833, longitude: 36.7333 },
  { name: "Dagoretti South Ward", subCounty: "Dagoretti South", county: "Nairobi", latitude: -1.3000, longitude: 36.7500 },
  { name: "Langata Ward", subCounty: "Langata", county: "Nairobi", latitude: -1.3333, longitude: 36.7500 },
  { name: "Kibra Ward", subCounty: "Kibra", county: "Nairobi", latitude: -1.3167, longitude: 36.7833 },
  { name: "Roysambu Ward", subCounty: "Roysambu", county: "Nairobi", latitude: -1.2167, longitude: 36.8833 },
  { name: "Kasarani Ward", subCounty: "Kasarani", county: "Nairobi", latitude: -1.2167, longitude: 36.9000 },
  { name: "Ruaraka Ward", subCounty: "Ruaraka", county: "Nairobi", latitude: -1.2333, longitude: 36.8667 },
  { name: "Embakasi South Ward", subCounty: "Embakasi South", county: "Nairobi", latitude: -1.3333, longitude: 36.9167 },
  { name: "Embakasi North Ward", subCounty: "Embakasi North", county: "Nairobi", latitude: -1.2833, longitude: 36.9333 },
  { name: "Embakasi Central Ward", subCounty: "Embakasi Central", county: "Nairobi", latitude: -1.3000, longitude: 36.9000 },
  { name: "Embakasi East Ward", subCounty: "Embakasi East", county: "Nairobi", latitude: -1.2833, longitude: 36.9500 },
  { name: "Embakasi West Ward", subCounty: "Embakasi West", county: "Nairobi", latitude: -1.3000, longitude: 36.8833 },
  { name: "Makadara Ward", subCounty: "Makadara", county: "Nairobi", latitude: -1.3000, longitude: 36.8500 },
  { name: "Kamukunji Ward", subCounty: "Kamukunji", county: "Nairobi", latitude: -1.2833, longitude: 36.8500 },
  { name: "Starehe Ward", subCounty: "Starehe", county: "Nairobi", latitude: -1.2667, longitude: 36.8333 },
  { name: "Mathare Ward", subCounty: "Mathare", county: "Nairobi", latitude: -1.2667, longitude: 36.8667 },

  // Meru County
  { name: "Meru Town Ward", subCounty: "Imenti North", county: "Meru", latitude: 0.0500, longitude: 37.6500 },
  { name: "Imenti Central Ward", subCounty: "Imenti Central", county: "Meru", latitude: 0.0167, longitude: 37.6333 },
  { name: "Imenti South Ward", subCounty: "Imenti South", county: "Meru", latitude: -0.0333, longitude: 37.6000 },
  { name: "Buuri Ward", subCounty: "Buuri", county: "Meru", latitude: 0.1333, longitude: 37.6500 },
  { name: "Igembe South Ward", subCounty: "Igembe South", county: "Meru", latitude: 0.0833, longitude: 37.8333 },
  { name: "Igembe Central Ward", subCounty: "Igembe Central", county: "Meru", latitude: 0.1333, longitude: 37.8500 },
  { name: "Igembe North Ward", subCounty: "Igembe North", county: "Meru", latitude: 0.2000, longitude: 37.8833 },
  { name: "Tigania West Ward", subCounty: "Tigania West", county: "Meru", latitude: 0.1167, longitude: 37.7667 },
  { name: "Tigania East Ward", subCounty: "Tigania East", county: "Meru", latitude: 0.1500, longitude: 37.8167 },

  // Embu County
  { name: "Embu Town Ward", subCounty: "Manyatta", county: "Embu", latitude: -0.5333, longitude: 37.4500 },
  { name: "Runyenjes Ward", subCounty: "Runyenjes", county: "Embu", latitude: -0.4333, longitude: 37.4333 },
  { name: "Mbeere South Ward", subCounty: "Mbeere South", county: "Embu", latitude: -0.7000, longitude: 37.6333 },
  { name: "Mbeere North Ward", subCounty: "Mbeere North", county: "Embu", latitude: -0.5833, longitude: 37.6000 },

  // Machakos County
  { name: "Machakos Town Ward", subCounty: "Machakos Town", county: "Machakos", latitude: -1.5167, longitude: 37.2667 },
  { name: "Mavoko Ward", subCounty: "Mavoko", county: "Machakos", latitude: -1.4333, longitude: 37.0167 },
  { name: "Kangundo Ward", subCounty: "Kangundo", county: "Machakos", latitude: -1.2833, longitude: 37.3833 },
  { name: "Matungulu Ward", subCounty: "Matungulu", county: "Machakos", latitude: -1.2500, longitude: 37.5000 },
  { name: "Kathiani Ward", subCounty: "Kathiani", county: "Machakos", latitude: -1.4167, longitude: 37.3500 },
  { name: "Yatta Ward", subCounty: "Yatta", county: "Machakos", latitude: -1.2333, longitude: 37.5667 },
  { name: "Masinga Ward", subCounty: "Masinga", county: "Machakos", latitude: -1.0167, longitude: 37.6333 },
  { name: "Mwala Ward", subCounty: "Mwala", county: "Machakos", latitude: -1.3167, longitude: 37.5333 },

  // Makueni County
  { name: "Wote Ward", subCounty: "Makueni", county: "Makueni", latitude: -1.7833, longitude: 37.6333 },
  { name: "Mbooni Ward", subCounty: "Mbooni", county: "Makueni", latitude: -1.6500, longitude: 37.5167 },
  { name: "Kilome Ward", subCounty: "Kilome", county: "Makueni", latitude: -1.8167, longitude: 37.6667 },
  { name: "Kaiti Ward", subCounty: "Kaiti", county: "Makueni", latitude: -1.8500, longitude: 37.5500 },
  { name: "Kibwezi West Ward", subCounty: "Kibwezi West", county: "Makueni", latitude: -2.4000, longitude: 37.9667 },
  { name: "Kibwezi East Ward", subCounty: "Kibwezi East", county: "Makueni", latitude: -2.3500, longitude: 38.0833 },

  // Kitui County
  { name: "Kitui Central Ward", subCounty: "Kitui Central", county: "Kitui", latitude: -1.3667, longitude: 38.0167 },
  { name: "Kitui South Ward", subCounty: "Kitui South", county: "Kitui", latitude: -1.6000, longitude: 38.0333 },
  { name: "Kitui East Ward", subCounty: "Kitui East", county: "Kitui", latitude: -1.4500, longitude: 38.2333 },
  { name: "Kitui West Ward", subCounty: "Kitui West", county: "Kitui", latitude: -1.2500, longitude: 37.9167 },
  { name: "Mwingi North Ward", subCounty: "Mwingi North", county: "Kitui", latitude: -0.9167, longitude: 38.1333 },
  { name: "Mwingi Central Ward", subCounty: "Mwingi Central", county: "Kitui", latitude: -1.0667, longitude: 38.0500 },
  { name: "Mwingi West Ward", subCounty: "Mwingi West", county: "Kitui", latitude: -1.0167, longitude: 37.8500 },

  // Murang'a County
  { name: "Murang'a Town Ward", subCounty: "Murang'a", county: "Murang'a", latitude: -0.7167, longitude: 37.1500 },
  { name: "Kangema Ward", subCounty: "Kangema", county: "Murang'a", latitude: -0.7000, longitude: 37.0000 },
  { name: "Mathioya Ward", subCounty: "Mathioya", county: "Murang'a", latitude: -0.6667, longitude: 37.0333 },
  { name: "Kahuro Ward", subCounty: "Kahuro", county: "Murang'a", latitude: -0.7333, longitude: 37.1167 },
  { name: "Maragua Ward", subCounty: "Maragua", county: "Murang'a", latitude: -0.8167, longitude: 37.0500 },
  { name: "Kandara Ward", subCounty: "Kandara", county: "Murang'a", latitude: -0.9167, longitude: 37.0000 },
  { name: "Gatanga Ward", subCounty: "Gatanga", county: "Murang'a", latitude: -0.9333, longitude: 37.1167 },
  { name: "Kigumo Ward", subCounty: "Kigumo", county: "Murang'a", latitude: -0.8000, longitude: 36.9667 },

  // Nyandarua County
  { name: "Ol Kalou Ward", subCounty: "Ol Kalou", county: "Nyandarua", latitude: -0.2667, longitude: 36.3667 },
  { name: "Ol Joro Orok Ward", subCounty: "Ol Joro Orok", county: "Nyandarua", latitude: -0.2000, longitude: 36.3333 },
  { name: "Ndaragwa Ward", subCounty: "Ndaragwa", county: "Nyandarua", latitude: 0.0167, longitude: 36.4333 },
  { name: "Kipipiri Ward", subCounty: "Kipipiri", county: "Nyandarua", latitude: -0.4167, longitude: 36.4333 },
  { name: "Kinangop Ward", subCounty: "Kinangop", county: "Nyandarua", latitude: -0.6000, longitude: 36.5000 },

  // Kajiado County
  { name: "Kajiado Central Ward", subCounty: "Kajiado Central", county: "Kajiado", latitude: -1.8500, longitude: 36.7833 },
  { name: "Kajiado North Ward", subCounty: "Kajiado North", county: "Kajiado", latitude: -1.5500, longitude: 36.8833 },
  { name: "Kajiado East Ward", subCounty: "Kajiado East", county: "Kajiado", latitude: -1.8000, longitude: 37.1167 },
  { name: "Kajiado West Ward", subCounty: "Kajiado West", county: "Kajiado", latitude: -1.9833, longitude: 36.5000 },
  { name: "Loitokitok Ward", subCounty: "Loitokitok", county: "Kajiado", latitude: -2.8833, longitude: 37.5000 },
  { name: "Isinya Ward", subCounty: "Kajiado East", county: "Kajiado", latitude: -1.6833, longitude: 36.8500 },

  // Narok County
  { name: "Narok Town Ward", subCounty: "Narok Town", county: "Narok", latitude: -1.0833, longitude: 35.8667 },
  { name: "Narok North Ward", subCounty: "Narok North", county: "Narok", latitude: -0.9500, longitude: 35.8500 },
  { name: "Narok East Ward", subCounty: "Narok East", county: "Narok", latitude: -1.0000, longitude: 36.0833 },
  { name: "Narok South Ward", subCounty: "Narok South", county: "Narok", latitude: -1.3500, longitude: 35.7833 },
  { name: "Narok West Ward", subCounty: "Narok West", county: "Narok", latitude: -1.1000, longitude: 35.3500 },
  { name: "Trans Mara East Ward", subCounty: "Trans Mara East", county: "Narok", latitude: -1.1333, longitude: 34.9000 },
  { name: "Trans Mara West Ward", subCounty: "Trans Mara West", county: "Narok", latitude: -1.1000, longitude: 34.7000 },

  // Kisii County
  { name: "Kisii Central Ward", subCounty: "Kisii Central", county: "Kisii", latitude: -0.6815, longitude: 34.7660 },
  { name: "Kitutu Chache South Ward", subCounty: "Kitutu Chache South", county: "Kisii", latitude: -0.6500, longitude: 34.7500 },
  { name: "Kitutu Chache North Ward", subCounty: "Kitutu Chache North", county: "Kisii", latitude: -0.6000, longitude: 34.8000 },
  { name: "Nyaribari Masaba Ward", subCounty: "Nyaribari Masaba", county: "Kisii", latitude: -0.6833, longitude: 34.8500 },
  { name: "Nyaribari Chache Ward", subCounty: "Nyaribari Chache", county: "Kisii", latitude: -0.7167, longitude: 34.8167 },
  { name: "Bomachoge Borabu Ward", subCounty: "Bomachoge Borabu", county: "Kisii", latitude: -0.8000, longitude: 34.8333 },
  { name: "Bomachoge Chache Ward", subCounty: "Bomachoge Chache", county: "Kisii", latitude: -0.7333, longitude: 34.7667 },
  { name: "South Mugirango Ward", subCounty: "South Mugirango", county: "Kisii", latitude: -0.8500, longitude: 34.9333 },
  { name: "Bonchari Ward", subCounty: "Bonchari", county: "Kisii", latitude: -0.7500, longitude: 34.7000 },

  // Nyamira County
  { name: "Nyamira Town Ward", subCounty: "Nyamira North", county: "Nyamira", latitude: -0.5667, longitude: 34.9333 },
  { name: "Manga Ward", subCounty: "Manga", county: "Nyamira", latitude: -0.6000, longitude: 35.0000 },
  { name: "Masaba North Ward", subCounty: "Masaba North", county: "Nyamira", latitude: -0.5000, longitude: 34.9667 },
  { name: "Borabu Ward", subCounty: "Borabu", county: "Nyamira", latitude: -0.6833, longitude: 35.0167 },

  // Siaya County
  { name: "Siaya Town Ward", subCounty: "Alego Usonga", county: "Siaya", latitude: 0.0608, longitude: 34.2875 },
  { name: "Gem Ward", subCounty: "Gem", county: "Siaya", latitude: 0.0833, longitude: 34.3500 },
  { name: "Ugenya Ward", subCounty: "Ugenya", county: "Siaya", latitude: 0.1500, longitude: 34.2833 },
  { name: "Ugunja Ward", subCounty: "Ugunja", county: "Siaya", latitude: 0.1667, longitude: 34.3000 },
  { name: "Bondo Ward", subCounty: "Bondo", county: "Siaya", latitude: -0.0833, longitude: 34.2667 },
  { name: "Rarieda Ward", subCounty: "Rarieda", county: "Siaya", latitude: -0.0500, longitude: 34.3167 },

  // Homa Bay County
  { name: "Homa Bay Town Ward", subCounty: "Homa Bay Town", county: "Homa Bay", latitude: -0.5167, longitude: 34.4500 },
  { name: "Rachuonyo North Ward", subCounty: "Rachuonyo North", county: "Homa Bay", latitude: -0.4500, longitude: 34.5667 },
  { name: "Rachuonyo East Ward", subCounty: "Rachuonyo East", county: "Homa Bay", latitude: -0.4167, longitude: 34.6833 },
  { name: "Rachuonyo South Ward", subCounty: "Rachuonyo South", county: "Homa Bay", latitude: -0.5500, longitude: 34.6333 },
  { name: "Rangwe Ward", subCounty: "Rangwe", county: "Homa Bay", latitude: -0.5833, longitude: 34.5500 },
  { name: "Suba North Ward", subCounty: "Suba North", county: "Homa Bay", latitude: -0.4500, longitude: 34.1167 },
  { name: "Suba South Ward", subCounty: "Suba South", county: "Homa Bay", latitude: -0.5333, longitude: 34.2000 },
  { name: "Ndhiwa Ward", subCounty: "Ndhiwa", county: "Homa Bay", latitude: -0.7167, longitude: 34.4500 },
  { name: "Mbita Ward", subCounty: "Mbita", county: "Homa Bay", latitude: -0.4333, longitude: 34.2000 },

  // Migori County
  { name: "Migori Town Ward", subCounty: "Suna East", county: "Migori", latitude: -1.0633, longitude: 34.4731 },
  { name: "Suna West Ward", subCounty: "Suna West", county: "Migori", latitude: -1.0167, longitude: 34.4000 },
  { name: "Awendo Ward", subCounty: "Awendo", county: "Migori", latitude: -0.9000, longitude: 34.6000 },
  { name: "Rongo Ward", subCounty: "Rongo", county: "Migori", latitude: -0.8000, longitude: 34.6167 },
  { name: "Uriri Ward", subCounty: "Uriri", county: "Migori", latitude: -0.9500, longitude: 34.5500 },
  { name: "Nyatike Ward", subCounty: "Nyatike", county: "Migori", latitude: -0.8833, longitude: 34.3167 },
  { name: "Kuria West Ward", subCounty: "Kuria West", county: "Migori", latitude: -1.1000, longitude: 34.6500 },
  { name: "Kuria East Ward", subCounty: "Kuria East", county: "Migori", latitude: -1.1333, longitude: 34.7500 },

  // Mombasa County
  { name: "Mvita Ward", subCounty: "Mvita", county: "Mombasa", latitude: -4.0435, longitude: 39.6682 },
  { name: "Changamwe Ward", subCounty: "Changamwe", county: "Mombasa", latitude: -4.0333, longitude: 39.6167 },
  { name: "Jomvu Ward", subCounty: "Jomvu", county: "Mombasa", latitude: -4.0167, longitude: 39.6000 },
  { name: "Kisauni Ward", subCounty: "Kisauni", county: "Mombasa", latitude: -3.9833, longitude: 39.6833 },
  { name: "Likoni Ward", subCounty: "Likoni", county: "Mombasa", latitude: -4.1000, longitude: 39.6500 },
  { name: "Nyali Ward", subCounty: "Nyali", county: "Mombasa", latitude: -4.0167, longitude: 39.7167 },

  // Kilifi County
  { name: "Kilifi Town Ward", subCounty: "Kilifi North", county: "Kilifi", latitude: -3.6333, longitude: 39.8500 },
  { name: "Kilifi South Ward", subCounty: "Kilifi South", county: "Kilifi", latitude: -3.8000, longitude: 39.8833 },
  { name: "Malindi Ward", subCounty: "Malindi", county: "Kilifi", latitude: -3.2167, longitude: 40.1167 },
  { name: "Magarini Ward", subCounty: "Magarini", county: "Kilifi", latitude: -2.9667, longitude: 40.0500 },
  { name: "Ganze Ward", subCounty: "Ganze", county: "Kilifi", latitude: -3.5000, longitude: 39.5833 },
  { name: "Rabai Ward", subCounty: "Rabai", county: "Kilifi", latitude: -3.9500, longitude: 39.5500 },
  { name: "Kaloleni Ward", subCounty: "Kaloleni", county: "Kilifi", latitude: -3.7500, longitude: 39.5833 },

  // Kwale County
  { name: "Kwale Town Ward", subCounty: "Matuga", county: "Kwale", latitude: -4.1833, longitude: 39.4500 },
  { name: "Msambweni Ward", subCounty: "Msambweni", county: "Kwale", latitude: -4.4667, longitude: 39.4833 },
  { name: "Lunga Lunga Ward", subCounty: "Lunga Lunga", county: "Kwale", latitude: -4.5500, longitude: 39.1333 },
  { name: "Kinango Ward", subCounty: "Kinango", county: "Kwale", latitude: -4.1167, longitude: 39.3167 },

  // Taita-Taveta County
  { name: "Wundanyi Ward", subCounty: "Wundanyi", county: "Taita-Taveta", latitude: -3.4000, longitude: 38.3667 },
  { name: "Voi Ward", subCounty: "Voi", county: "Taita-Taveta", latitude: -3.3833, longitude: 38.5667 },
  { name: "Taveta Ward", subCounty: "Taveta", county: "Taita-Taveta", latitude: -3.4000, longitude: 37.6833 },
  { name: "Mwatate Ward", subCounty: "Mwatate", county: "Taita-Taveta", latitude: -3.5167, longitude: 38.3833 },

  // Lamu County
  { name: "Lamu Town Ward", subCounty: "Lamu East", county: "Lamu", latitude: -2.2686, longitude: 40.9020 },
  { name: "Mpeketoni Ward", subCounty: "Lamu West", county: "Lamu", latitude: -2.0833, longitude: 40.1167 },

  // Tana River County
  { name: "Hola Ward", subCounty: "Galole", county: "Tana River", latitude: -1.5000, longitude: 40.0333 },
  { name: "Garsen Ward", subCounty: "Garsen", county: "Tana River", latitude: -2.2667, longitude: 40.1000 },
  { name: "Bura Ward", subCounty: "Bura", county: "Tana River", latitude: -1.1000, longitude: 39.9500 },

  // Garissa County
  { name: "Garissa Town Ward", subCounty: "Garissa Township", county: "Garissa", latitude: -0.4569, longitude: 39.6583 },
  { name: "Balambala Ward", subCounty: "Balambala", county: "Garissa", latitude: -0.7167, longitude: 39.4667 },
  { name: "Dadaab Ward", subCounty: "Dadaab", county: "Garissa", latitude: 0.0500, longitude: 40.3167 },
  { name: "Lagdera Ward", subCounty: "Lagdera", county: "Garissa", latitude: -0.2833, longitude: 39.5167 },
  { name: "Fafi Ward", subCounty: "Fafi", county: "Garissa", latitude: -0.4000, longitude: 40.1500 },
  { name: "Ijara Ward", subCounty: "Ijara", county: "Garissa", latitude: -1.5833, longitude: 40.5333 },

  // Wajir County
  { name: "Wajir Town Ward", subCounty: "Wajir East", county: "Wajir", latitude: 1.7471, longitude: 40.0573 },
  { name: "Wajir North Ward", subCounty: "Wajir North", county: "Wajir", latitude: 2.7500, longitude: 40.1833 },
  { name: "Wajir South Ward", subCounty: "Wajir South", county: "Wajir", latitude: 1.0667, longitude: 40.0667 },
  { name: "Wajir West Ward", subCounty: "Wajir West", county: "Wajir", latitude: 1.7000, longitude: 39.4833 },
  { name: "Eldas Ward", subCounty: "Eldas", county: "Wajir", latitude: 2.2167, longitude: 39.6167 },
  { name: "Tarbaj Ward", subCounty: "Tarbaj", county: "Wajir", latitude: 2.2833, longitude: 40.5000 },

  // Mandera County
  { name: "Mandera Town Ward", subCounty: "Mandera East", county: "Mandera", latitude: 3.9370, longitude: 41.8670 },
  { name: "Mandera North Ward", subCounty: "Mandera North", county: "Mandera", latitude: 3.8167, longitude: 41.3000 },
  { name: "Mandera South Ward", subCounty: "Mandera South", county: "Mandera", latitude: 3.3500, longitude: 40.5333 },
  { name: "Mandera West Ward", subCounty: "Mandera West", county: "Mandera", latitude: 3.6167, longitude: 40.4167 },
  { name: "Banissa Ward", subCounty: "Banissa", county: "Mandera", latitude: 3.5833, longitude: 40.5167 },
  { name: "Lafey Ward", subCounty: "Lafey", county: "Mandera", latitude: 3.5667, longitude: 41.1833 },

  // Marsabit County
  { name: "Marsabit Town Ward", subCounty: "Saku", county: "Marsabit", latitude: 2.3333, longitude: 37.9833 },
  { name: "North Horr Ward", subCounty: "North Horr", county: "Marsabit", latitude: 3.3167, longitude: 36.9333 },
  { name: "Laisamis Ward", subCounty: "Laisamis", county: "Marsabit", latitude: 1.5833, longitude: 37.8000 },
  { name: "Moyale Ward", subCounty: "Moyale", county: "Marsabit", latitude: 3.5167, longitude: 39.0500 },

  // Isiolo County
  { name: "Isiolo Town Ward", subCounty: "Isiolo", county: "Isiolo", latitude: 0.3500, longitude: 37.5833 },
  { name: "Garbatulla Ward", subCounty: "Garbatulla", county: "Isiolo", latitude: 0.5333, longitude: 38.5167 },
  { name: "Merti Ward", subCounty: "Merti", county: "Isiolo", latitude: 1.0667, longitude: 38.6833 },

  // Samburu County
  { name: "Maralal Ward", subCounty: "Samburu Central", county: "Samburu", latitude: 1.1000, longitude: 36.7000 },
  { name: "Samburu North Ward", subCounty: "Samburu North", county: "Samburu", latitude: 1.8500, longitude: 36.6167 },
  { name: "Samburu East Ward", subCounty: "Samburu East", county: "Samburu", latitude: 1.1333, longitude: 37.5333 },

  // Turkana County
  { name: "Lodwar Ward", subCounty: "Turkana Central", county: "Turkana", latitude: 3.1167, longitude: 35.6000 },
  { name: "Turkana North Ward", subCounty: "Turkana North", county: "Turkana", latitude: 4.3333, longitude: 35.8333 },
  { name: "Turkana South Ward", subCounty: "Turkana South", county: "Turkana", latitude: 2.5000, longitude: 35.5833 },
  { name: "Turkana East Ward", subCounty: "Turkana East", county: "Turkana", latitude: 3.3333, longitude: 36.6500 },
  { name: "Turkana West Ward", subCounty: "Turkana West", county: "Turkana", latitude: 3.5000, longitude: 34.8500 },
  { name: "Loima Ward", subCounty: "Loima", county: "Turkana", latitude: 3.0167, longitude: 35.0667 },

  // West Pokot County
  { name: "Kapenguria Ward", subCounty: "West Pokot", county: "West Pokot", latitude: 1.2333, longitude: 35.1167 },
  { name: "Pokot South Ward", subCounty: "Pokot South", county: "West Pokot", latitude: 1.0500, longitude: 35.4500 },
  { name: "Pokot North Ward", subCounty: "Pokot North", county: "West Pokot", latitude: 1.7000, longitude: 35.1333 },
  { name: "Pokot Central Ward", subCounty: "Pokot Central", county: "West Pokot", latitude: 1.5833, longitude: 35.1833 },

  // Elgeyo-Marakwet County
  { name: "Iten Ward", subCounty: "Keiyo North", county: "Elgeyo-Marakwet", latitude: 0.6667, longitude: 35.5000 },
  { name: "Keiyo South Ward", subCounty: "Keiyo South", county: "Elgeyo-Marakwet", latitude: 0.4833, longitude: 35.5333 },
  { name: "Marakwet East Ward", subCounty: "Marakwet East", county: "Elgeyo-Marakwet", latitude: 1.0833, longitude: 35.5333 },
  { name: "Marakwet West Ward", subCounty: "Marakwet West", county: "Elgeyo-Marakwet", latitude: 1.0500, longitude: 35.4333 },

  // Baringo County
  { name: "Kabarnet Ward", subCounty: "Baringo Central", county: "Baringo", latitude: 0.4833, longitude: 35.7500 },
  { name: "Baringo North Ward", subCounty: "Baringo North", county: "Baringo", latitude: 0.7833, longitude: 35.8833 },
  { name: "Baringo South Ward", subCounty: "Baringo South", county: "Baringo", latitude: 0.3667, longitude: 35.9000 },
  { name: "Eldama Ravine Ward", subCounty: "Koibatek", county: "Baringo", latitude: 0.0500, longitude: 35.7167 },
  { name: "Mogotio Ward", subCounty: "Mogotio", county: "Baringo", latitude: -0.0167, longitude: 35.9333 },
  { name: "Tiaty Ward", subCounty: "Tiaty", county: "Baringo", latitude: 0.9500, longitude: 35.9500 },

  // Busia County
  { name: "Busia Town Ward", subCounty: "Busia", county: "Busia", latitude: 0.4608, longitude: 34.1108 },
  { name: "Teso North Ward", subCounty: "Teso North", county: "Busia", latitude: 0.5833, longitude: 34.2667 },
  { name: "Teso South Ward", subCounty: "Teso South", county: "Busia", latitude: 0.5000, longitude: 34.2833 },
  { name: "Nambale Ward", subCounty: "Nambale", county: "Busia", latitude: 0.4667, longitude: 34.2500 },
  { name: "Butula Ward", subCounty: "Butula", county: "Busia", latitude: 0.3667, longitude: 34.3167 },
  { name: "Samia Ward", subCounty: "Samia", county: "Busia", latitude: 0.3833, longitude: 34.0500 },
  { name: "Budalangi Ward", subCounty: "Budalangi", county: "Busia", latitude: 0.1333, longitude: 34.0333 },

  // Tharaka-Nithi County
  { name: "Chuka Town Ward", subCounty: "Chuka/Igambang'ombe", county: "Tharaka-Nithi", latitude: -0.3333, longitude: 37.6500 },
  { name: "Tharaka North Ward", subCounty: "Tharaka North", county: "Tharaka-Nithi", latitude: -0.1833, longitude: 37.8500 },
  { name: "Tharaka South Ward", subCounty: "Tharaka South", county: "Tharaka-Nithi", latitude: -0.2500, longitude: 37.9333 },
  { name: "Maara Ward", subCounty: "Maara", county: "Tharaka-Nithi", latitude: -0.4000, longitude: 37.6167 },
];

// Crop data with images
export interface Crop {
  id: string;
  name: string;
  icon: string;
  image: string;
  category: string;
}

export const crops: Crop[] = [
  // Cereals & Grains
  { id: "maize", name: "Maize", icon: "", image: "https://img.freepik.com/free-photo/close-up-fresh-corn-ready-eat_1150-34416.jpg?t=st=1769686761~exp=1769690361~hmac=bd2a1913db30d147c9e38c5e2e6fcefd8e9fc53b129490af58bddd4eb67e985a&w=2000", category: "cereals" },
  { id: "wheat", name: "Wheat", icon: "", image: "https://img.freepik.com/premium-photo/wheat-field-sunset_547280-4004.jpg?w=1060", category: "cereals" },
  { id: "rice", name: "Rice", icon: "", image: "https://img.freepik.com/premium-photo/jasmine-rice_45583-654.jpg?w=1480", category: "cereals" },
  { id: "sorghum", name: "Sorghum", icon: "", image: "https://img.freepik.com/premium-photo/sorghum-millet-agent-blue-sky_41929-3648.jpg?w=1480", category: "cereals" },
  { id: "millet", name: "Millet", icon: "", image: "https://img.freepik.com/free-photo/top-view-raw-buckwheat-fresh-ingredients-inside-brown-plate-grey-space_140725-97973.jpg?t=st=1769534202~exp=1769537802~hmac=fba3816726a3c24be3dbf8620bcd0429420b5f12273753b3e8e79f825f271abd&w=1480", category: "cereals" },
  { id: "barley", name: "Barley", icon: "", image: "https://img.freepik.com/free-psd/closeup-view-pile-organic-wheat-grains_632498-25599.jpg?semt=ais_hybrid&w=740&q=80", category: "cereals" },

  // Legumes & Pulses
  { id: "beans", name: "Beans", icon: "", image: "https://img.freepik.com/free-photo/mountain-almonds_1203-910.jpg?t=st=1769534400~exp=1769538000~hmac=ec34311cf4289592e9cdda5f2b7095d53eb5786da3a4c5e8fe1c2722c720d992&w=1060", category: "legumes" },
  { id: "cowpeas", name: "Cowpeas", icon: "", image: "https://img.freepik.com/free-photo/seeds_1368-6562.jpg?t=st=1769534465~exp=1769538065~hmac=bed32104cf8eb9c439f9802c9b6d6b7b4453e56e2ca807af00e87054f1026ece&w=1060", category: "legumes" },
  { id: "groundnuts", name: "Groundnuts", icon: "", image: "https://img.freepik.com/free-psd/delicious-pile-peanuts-ready-be-enjoyed_191095-78441.jpg?t=st=1769535475~exp=1769539075~hmac=9cb0560c0a98cd36b328a8013e4e3aa354d9c4234b262a13c8e078f6d3d53562&w=1060", category: "legumes" },
  { id: "soybeans", name: "Soybeans", icon: "", image: "https://img.freepik.com/free-photo/macro-shot-soybeans-isolate-background_93675-131855.jpg?t=st=1769535537~exp=1769539137~hmac=1c43d9930b75600d24098c03ff69e58a1c7fd1f8291d0ee125de58fe4ebc1176&w=1060", category: "legumes" },
  { id: "pigeon-peas", name: "Pigeon Peas", icon: "", image: "https://img.freepik.com/premium-photo/bowl-with-ball-bean-grains-detail-wooden-spoon-bamboo-support_133001-419.jpg?w=1060", category: "legumes" },
  { id: "green-grams", name: "Green Grams", icon: "", image: "https://img.freepik.com/premium-photo/green-bean-mung-bean_147493-266.jpg?w=1060", category: "legumes" },

  // Vegetables
  { id: "tomato", name: "Tomato", icon: "", image: "https://img.freepik.com/free-photo/front-view-fresh-red-tomatoes-light-background_179666-19365.jpg?t=st=1769688678~exp=1769692278~hmac=b1f50219bb05fd79448306ba8fc1d4c0f08d4a14044123f920cd4586ea6e6fa0&w=1480", category: "vegetables" },
  { id: "cabbage", name: "Cabbage", icon: "", image: "https://img.freepik.com/premium-photo/full-frame-shot-fresh-green-cabbage-horizontal-shot_251136-55486.jpg?w=2000", category: "vegetables" },
  { id: "kale", name: "Kale", icon: "", image: "https://img.freepik.com/premium-photo/fresh-green-kale-leaves-isolated-white-background_301683-252.jpg?w=2000", category: "vegetables" },
  { id: "spinach", name: "Spinach", icon: "", image: "https://img.freepik.com/free-photo/high-angle-shot-spinach-plant-with-fresh-leaves-garden_181624-17042.jpg?t=st=1769689335~exp=1769692935~hmac=2b5d540317c289ef0e67c810465a28b0d23af491041ff0cd7454b91291a7076d&w=1480", category: "vegetables" },
  { id: "onions", name: "Onions", icon: "", image: "https://img.freepik.com/free-photo/red-onions-whole-isolated-black_146671-19319.jpg?t=st=1769535833~exp=1769539433~hmac=703c7a6285a524472aab7c2e0ba8df5597640ac57f26187142d8b2144c125578&w=1060", category: "vegetables" },
  { id: "carrots", name: "Carrots", icon: "", image: "https://img.freepik.com/free-photo/fresh-carrots-old-wooden-surface_2829-8343.jpg?t=st=1769689703~exp=1769693303~hmac=b01de83417ac7f175c4dc79b72a1f03504be3469d2ddf5f08584ae131dec26bd&w=2000", category: "vegetables" },
  { id: "peppers", name: "Peppers", icon: "", image: "https://img.freepik.com/free-photo/close-up-red-yellow-green-bell-peppers_23-2147916353.jpg?t=st=1769689797~exp=1769693397~hmac=7c54a7f08a21ef08069b58c1e41306fe6bc935372599ab01bcbd4b19d5235303&w=2000", category: "vegetables" },

  // Fruits
  { id: "mango", name: "Mango", icon: "", image: "https://img.freepik.com/free-photo/delicious-mango-still-life_23-2151542136.jpg?t=st=1769691807~exp=1769695407~hmac=55edbdc2a3ef3f0887f3a6aca24f3002bbb0b771b899914fb304f232654509ba&w=2000", category: "fruits" },
  { id: "banana", name: "Banana", icon: "", image: "https://img.freepik.com/premium-photo/two-green-banana-isolated-white-background_34836-489.jpg?w=1060", category: "fruits" },
  { id: "avocado", name: "Avocado", icon: "", image: "https://img.freepik.com/premium-photo/avocado-fruit-isolate-avocado-white_820340-30499.jpg?w=2000", category: "fruits" },
  { id: "passion-fruit", name: "Passion Fruit", icon: "", image: "https://img.freepik.com/free-photo/view-healthy-fresh-maracuja-fruit_23-2151554159.jpg?t=st=1769691112~exp=1769694712~hmac=53d3d2413ca98024eac3ffbe0229469bb89aee7ca9149b55e3fcc443ed9f5c6d&w=2000", category: "fruits" },
  { id: "pawpaw", name: "Pawpaw", icon: "", image: "https://img.freepik.com/premium-photo/sweet-ripe-papaya-tropical-banana-leaves_51524-7322.jpg?w=2000", category: "fruits" },
  { id: "citrus", name: "Citrus", icon: "", image: "https://img.freepik.com/free-photo/side-close-up-view-fruits-cutting-board-with-mandarins-citrus-fruits-with-leaves_140725-74022.jpg?t=st=1769690189~exp=1769693789~hmac=764531b505975f39852b674af7a28741b6fa5ad79d64d2180c9eedbe6f31342a&w=2000", category: "fruits" },
  { id: "pineapple", name: "Pineapple", icon: "", image: "https://img.freepik.com/free-photo/delicious-pineapple-still-life_23-2151605373.jpg?t=st=1769689989~exp=1769693589~hmac=1fa2b4a13c817d8b5a0c17a530c515a769678db9656067f572b123cfbf85cc80&w=2000", category: "fruits" },
  { id: "watermelon", name: "Watermelon", icon: "", image: "https://img.freepik.com/free-photo/photorealistic-view-sweet-tasty-watermelon-fruit_23-2151567248.jpg?t=st=1769690072~exp=1769693672~hmac=f652c9d42d93f03ab200ccec6141d9f1194198545a5fd1e1c3e3dbd0e4fabfcc&w=2000", category: "fruits" },

  // Cash Crops
  { id: "tea", name: "Tea", icon: "", image: "https://img.freepik.com/free-photo/fresh-green-yellow-leaves-garden_23-2148058684.jpg?t=st=1769536197~exp=1769539797~hmac=5f60a7c0569a15ed6a3334a7279a8ada57767b55890bc305007869430891df5e&w=1060", category: "cash" },
  { id: "coffee", name: "Coffee", icon: "", image: "https://images.unsplash.com/photo-1447933601403-0c6688de566e?w=400&h=300&fit=crop", category: "cash" },
  { id: "sugarcane", name: "Sugarcane", icon: "", image: "https://img.freepik.com/premium-photo/sugarcane-planted-produce-sugar_758740-1079.jpg?w=1060", category: "cash" },
  { id: "cotton", name: "Cotton", icon: "", image: "https://img.freepik.com/premium-photo/cotton-flower-branch-isolated-white-surface_188078-7637.jpg?w=1060", category: "cash" },
  { id: "tobacco", name: "Tobacco", icon: "", image: "https://img.freepik.com/premium-photo/someone-holding-quality-dried-tobacco-leaves_249848-10618.jpg?w=1060", category: "cash" },
  { id: "pyrethrum", name: "Pyrethrum", icon: "", image: "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=300&fit=crop", category: "cash" },
  { id: "sunflower", name: "Sunflower", icon: "", image: "https://images.unsplash.com/photo-1597848212624-a19eb35e2651?w=400&h=300&fit=crop", category: "cash" },
  { id: "sisal", name: "Sisal", icon: "", image: "https://images.unsplash.com/photo-1509423350716-97f9360b4e09?w=400&h=300&fit=crop", category: "cash" },

  // Root & Tubers
  { id: "cassava", name: "Cassava", icon: "", image: "https://img.freepik.com/premium-photo/farmers-are-harvesting-agricultural-products-cassava_45639-266.jpg?w=1060", category: "roots" },
  { id: "sweet-potato", name: "Sweet Potato", icon: "", image: "https://img.freepik.com/free-psd/whole-uncooked-sweet-potato-with-textured-reddish-orange-skin-shown-solid-black-background_84443-62566.jpg?t=st=1769536740~exp=1769540340~hmac=7b9de1e4befea4b42614e8df328e57feedd508866478dcf8921addf6faea0973&w=1060", category: "roots" },
  { id: "irish-potato", name: "Irish Potato", icon: "", image: "https://img.freepik.com/free-photo/composition-raw-potatoes-bag-cement-background_23-2148501626.jpg?t=st=1769536996~exp=1769540596~hmac=a9f110db72996dc3a50bad0b59eba3c44bcac496d5483c55f270949a7a9b154c&w=1060", category: "roots" },
  { id: "arrow-roots", name: "Arrow Roots", icon: "", image: "https://img.freepik.com/free-photo/half-cut-french-baguette-marble-surface_114579-45761.jpg?t=st=1769536896~exp=1769540496~hmac=9cb360ceb524d7de48a4589fef064ced38ba132d15d2cf4ad26967dc0643d221&w=1480", category: "roots" },
];

// Crop categories
export const cropCategories = {
  cereals: { 
    id: "cereals", 
    label: "Cereals & Grains", 
    description: "Staple food crops like maize, wheat, and rice",
    icon: "🌾",
    color: "from-amber-500 to-yellow-500"
  },
  legumes: { 
    id: "legumes", 
    label: "Legumes & Pulses", 
    description: "Protein-rich crops like beans and groundnuts",
    icon: "🫘",
    color: "from-green-600 to-emerald-500"
  },
  vegetables: { 
    id: "vegetables", 
    label: "Vegetables", 
    description: "Fresh vegetables for nutrition and income",
    icon: "🥬",
    color: "from-green-500 to-lime-500"
  },
  fruits: { 
    id: "fruits", 
    label: "Fruits", 
    description: "Orchard and horticultural crops",
    icon: "🍎",
    color: "from-red-500 to-orange-500"
  },
  cash: { 
    id: "cash", 
    label: "Cash Crops", 
    description: "High-value export and industrial crops",
    icon: "💰",
    color: "from-purple-600 to-indigo-500"
  },
  roots: { 
    id: "roots", 
    label: "Root & Tubers", 
    description: "Underground starchy crops",
    icon: "🥔",
    color: "from-orange-600 to-amber-500"
  },
};

// Get crops by category
export const getCropsByCategory = (categoryId: string): Crop[] => {
  return crops.filter(crop => crop.category === categoryId);
};

// Get unique sub-counties
export const getSubCountiesByCounty = (county: string): string[] => {
  const subCounties = new Set<string>();
  sampleWards.filter(w => w.county === county).forEach(w => subCounties.add(w.subCounty));
  return Array.from(subCounties).sort();
};

// Get wards by sub-county
export const getWardsBySubCounty = (subCounty: string): Ward[] => {
  return sampleWards.filter(w => w.subCounty === subCounty);
};