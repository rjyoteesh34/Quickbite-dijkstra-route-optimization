# ─────────────────────────────────────────────────
#  City / Restaurant / Menu / Graph Data
# ─────────────────────────────────────────────────

CITIES = {

    # ════════════════════════════════════════════
    "Chennai": {
        "center": [13.0827, 80.2707],
        "zoom": 12,
        "banner": "🌊 Marina Beach City",
        "restaurants": [
            {
                "id": "chn_r1",
                "name": "Murugan Idli Shop",
                "area": "T. Nagar",
                "cuisine": "South Indian",
                "rating": 4.5,
                "delivery_time": "25-30",
                "min_order": 100,
                "emoji": "🍚",
                "node_id": 1,
                "menu": [
                    {"id":"ci1","name":"Idli (2 pcs)","price":40,"emoji":"🍚","desc":"Soft steamed rice cakes with sambar & chutney"},
                    {"id":"ci2","name":"Masala Dosa","price":80,"emoji":"🫓","desc":"Crispy golden dosa with spiced potato filling"},
                    {"id":"ci3","name":"Medu Vada","price":50,"emoji":"🍩","desc":"Crispy fried lentil donuts, served hot"},
                    {"id":"ci4","name":"Ven Pongal","price":70,"emoji":"🥣","desc":"Comforting rice-lentil dish with pepper & ghee"},
                    {"id":"ci5","name":"Filter Coffee","price":30,"emoji":"☕","desc":"Strong authentic South Indian filter coffee"},
                    {"id":"ci6","name":"Sambar Rice","price":90,"emoji":"🍲","desc":"Steaming sambar ladled over rice"},
                ]
            },
            {
                "id": "chn_r2",
                "name": "Anjappar Chettinad",
                "area": "Anna Nagar",
                "cuisine": "Chettinad",
                "rating": 4.3,
                "delivery_time": "35-40",
                "min_order": 200,
                "emoji": "🍛",
                "node_id": 2,
                "menu": [
                    {"id":"ci7","name":"Chettinad Chicken Curry","price":280,"emoji":"🍗","desc":"Fiery authentic chettinad masala chicken"},
                    {"id":"ci8","name":"Mutton Biryani","price":320,"emoji":"🍛","desc":"Fragrant layered biryani with tender mutton"},
                    {"id":"ci9","name":"Paneer Pepper Fry","price":200,"emoji":"🧀","desc":"Paneer tossed in Chettinad pepper masala"},
                    {"id":"ci10","name":"Appam & Stew","price":120,"emoji":"🥞","desc":"Lacy rice appam with vegetable coconut stew"},
                    {"id":"ci11","name":"Chettinad Rasam","price":40,"emoji":"🥣","desc":"Tangy, peppery thin soup"},
                    {"id":"ci12","name":"Kavuni Arisi","price":80,"emoji":"🍮","desc":"Black rice pudding, Chettinad dessert"},
                ]
            },
            {
                "id": "chn_r3",
                "name": "Pizza Paradise",
                "area": "Adyar",
                "cuisine": "Italian / Fast Food",
                "rating": 4.1,
                "delivery_time": "30-35",
                "min_order": 150,
                "emoji": "🍕",
                "node_id": 3,
                "menu": [
                    {"id":"ci13","name":"Margherita Pizza","price":220,"emoji":"🍕","desc":"Classic tomato, basil & mozzarella"},
                    {"id":"ci14","name":"Paneer Tikka Pizza","price":260,"emoji":"🍕","desc":"Desi fusion with tandoori paneer"},
                    {"id":"ci15","name":"Pasta Arrabiata","price":180,"emoji":"🍝","desc":"Spicy tomato pasta — Italian heat"},
                    {"id":"ci16","name":"Garlic Bread","price":90,"emoji":"🥖","desc":"Buttery toasted garlic baguette"},
                    {"id":"ci17","name":"Tiramisu","price":150,"emoji":"🍰","desc":"Classic Italian coffee dessert"},
                    {"id":"ci18","name":"Fresh Lime Soda","price":50,"emoji":"🥤","desc":"Chilled lime with soda"},
                ]
            }
        ],
        "graph": {
            "nodes": {
                1:  {"name":"Murugan Idli (T.Nagar)",  "lat":13.0418,"lng":80.2341,"type":"restaurant"},
                2:  {"name":"Anjappar (Anna Nagar)",   "lat":13.0827,"lng":80.2101,"type":"restaurant"},
                3:  {"name":"Pizza Paradise (Adyar)",  "lat":13.0012,"lng":80.2565,"type":"restaurant"},
                4:  {"name":"Junction — Vadapalani",   "lat":13.0524,"lng":80.2120,"type":"junction"},
                5:  {"name":"Junction — Guindy",       "lat":13.0068,"lng":80.2206,"type":"junction"},
                6:  {"name":"Junction — Kodambakkam",  "lat":13.0532,"lng":80.2290,"type":"junction"},
                7:  {"name":"Velachery",               "lat":12.9815,"lng":80.2180,"type":"customer"},
                8:  {"name":"Tambaram",                "lat":12.9249,"lng":80.1000,"type":"customer"},
                9:  {"name":"Porur",                   "lat":13.0358,"lng":80.1573,"type":"customer"},
                10: {"name":"Mylapore",                "lat":13.0368,"lng":80.2676,"type":"customer"},
            },
            "edges": [
                (1,6,3),(1,10,4),(2,4,4),(2,6,5),(3,5,3),(3,10,5),
                (4,6,2),(4,9,7),(5,7,4),(5,8,9),(6,5,6),(6,7,7),(7,8,8),(9,8,12)
            ]
        },
        "delivery_areas": {7:"Velachery",8:"Tambaram",9:"Porur",10:"Mylapore"}
    },

    # ════════════════════════════════════════════
    "Bengaluru": {
        "center": [12.9716, 77.5946],
        "zoom": 12,
        "banner": "🌿 Garden City",
        "restaurants": [
            {
                "id": "blr_r1",
                "name": "MTR 1924",
                "area": "Lalbagh Road",
                "cuisine": "South Indian",
                "rating": 4.8,
                "delivery_time": "20-25",
                "min_order": 100,
                "emoji": "🍽️",
                "node_id": 1,
                "menu": [
                    {"id":"bi1","name":"Rava Idli","price":60,"emoji":"🍚","desc":"MTR's famous soft rava idli"},
                    {"id":"bi2","name":"Benne Masala Dosa","price":90,"emoji":"🫓","desc":"Butter-loaded crispy masala dosa"},
                    {"id":"bi3","name":"Kesari Bath","price":50,"emoji":"🟡","desc":"Sweet semolina halwa with saffron"},
                    {"id":"bi4","name":"Khara Bath","price":55,"emoji":"🍛","desc":"Spiced upma with vegetables"},
                    {"id":"bi5","name":"Filter Coffee","price":35,"emoji":"☕","desc":"Legendary Bangalore decoction coffee"},
                    {"id":"bi6","name":"Poori Sagu","price":80,"emoji":"🥞","desc":"Fluffy pooris with potato sagu"},
                ]
            },
            {
                "id": "blr_r2",
                "name": "Meghana Foods",
                "area": "Koramangala",
                "cuisine": "Biryani & Kebabs",
                "rating": 4.4,
                "delivery_time": "30-35",
                "min_order": 150,
                "emoji": "🍛",
                "node_id": 2,
                "menu": [
                    {"id":"bi7","name":"Chicken Dum Biryani","price":220,"emoji":"🍛","desc":"Slow-cooked aromatic dum biryani"},
                    {"id":"bi8","name":"Mutton Biryani","price":280,"emoji":"🍛","desc":"Tender mutton, fragrant basmati"},
                    {"id":"bi9","name":"Veg Biryani","price":180,"emoji":"🥗","desc":"Seasonal vegetables with basmati"},
                    {"id":"bi10","name":"Chicken 65","price":200,"emoji":"🍗","desc":"Spicy deep-fried chicken bites"},
                    {"id":"bi11","name":"Raita","price":40,"emoji":"🥛","desc":"Cool cucumber yogurt raita"},
                    {"id":"bi12","name":"Gulab Jamun","price":70,"emoji":"🍮","desc":"Soft milk-solid dumplings in syrup"},
                ]
            },
            {
                "id": "blr_r3",
                "name": "Truffles",
                "area": "Indiranagar",
                "cuisine": "American / Burgers",
                "rating": 4.3,
                "delivery_time": "25-30",
                "min_order": 120,
                "emoji": "🍔",
                "node_id": 3,
                "menu": [
                    {"id":"bi13","name":"The Big Daddy Burger","price":250,"emoji":"🍔","desc":"Double patty beast burger"},
                    {"id":"bi14","name":"Crispy Chicken Burger","price":220,"emoji":"🍔","desc":"Fried chicken in a brioche bun"},
                    {"id":"bi15","name":"Loaded Fries","price":120,"emoji":"🍟","desc":"Fries with cheese sauce & jalapeños"},
                    {"id":"bi16","name":"Chocolate Shake","price":140,"emoji":"🥤","desc":"Thick house-made chocolate milkshake"},
                    {"id":"bi17","name":"Onion Rings","price":100,"emoji":"🧅","desc":"Beer-battered crispy rings"},
                    {"id":"bi18","name":"BBQ Chicken Pizza","price":280,"emoji":"🍕","desc":"Smoky BBQ base with pulled chicken"},
                ]
            }
        ],
        "graph": {
            "nodes": {
                1:  {"name":"MTR 1924 (Lalbagh)",       "lat":12.9501,"lng":77.5830,"type":"restaurant"},
                2:  {"name":"Meghana (Koramangala)",    "lat":12.9279,"lng":77.6271,"type":"restaurant"},
                3:  {"name":"Truffles (Indiranagar)",   "lat":12.9784,"lng":77.6408,"type":"restaurant"},
                4:  {"name":"Junction — Silk Board",    "lat":12.9172,"lng":77.6228,"type":"junction"},
                5:  {"name":"Junction — Marathahalli",  "lat":12.9591,"lng":77.6974,"type":"junction"},
                6:  {"name":"Junction — MG Road",       "lat":12.9757,"lng":77.6011,"type":"junction"},
                7:  {"name":"Whitefield",               "lat":12.9698,"lng":77.7499,"type":"customer"},
                8:  {"name":"Electronic City",          "lat":12.8458,"lng":77.6692,"type":"customer"},
                9:  {"name":"Jayanagar",                "lat":12.9308,"lng":77.5832,"type":"customer"},
                10: {"name":"Hebbal",                   "lat":13.0354,"lng":77.5970,"type":"customer"},
            },
            "edges": [
                (1,6,4),(1,9,5),(2,4,3),(2,5,6),(3,5,5),(3,6,3),
                (4,8,6),(4,9,4),(5,7,5),(5,8,7),(6,10,8),(6,9,6),(7,5,5),(8,4,6)
            ]
        },
        "delivery_areas": {7:"Whitefield",8:"Electronic City",9:"Jayanagar",10:"Hebbal"}
    },

    # ════════════════════════════════════════════
    "Mumbai": {
        "center": [19.0760, 72.8777],
        "zoom": 12,
        "banner": "🌆 City of Dreams",
        "restaurants": [
            {
                "id": "mum_r1",
                "name": "Britannia & Co.",
                "area": "Ballard Estate",
                "cuisine": "Parsi",
                "rating": 4.7,
                "delivery_time": "35-40",
                "min_order": 200,
                "emoji": "🏛️",
                "node_id": 1,
                "menu": [
                    {"id":"mi1","name":"Berry Pulao","price":380,"emoji":"🍛","desc":"Iconic Parsi rice with barberries & meat"},
                    {"id":"mi2","name":"Chicken Dhansak","price":320,"emoji":"🥘","desc":"Lentil-chicken stew, Parsi classic"},
                    {"id":"mi3","name":"Patra ni Machhi","price":420,"emoji":"🐟","desc":"Fish steamed in green chutney & banana leaf"},
                    {"id":"mi4","name":"Sali Boti","price":350,"emoji":"🍖","desc":"Lamb curry topped with crispy potato straws"},
                    {"id":"mi5","name":"Caramel Custard","price":120,"emoji":"🍮","desc":"Wobbling Parsi caramel custard"},
                    {"id":"mi6","name":"Raspberry Soda","price":60,"emoji":"🥤","desc":"Britannia's signature house soda"},
                ]
            },
            {
                "id": "mum_r2",
                "name": "Sardar Pav Bhaji",
                "area": "Tardeo",
                "cuisine": "Mumbai Street Food",
                "rating": 4.5,
                "delivery_time": "20-25",
                "min_order": 100,
                "emoji": "🥘",
                "node_id": 2,
                "menu": [
                    {"id":"mi7","name":"Special Pav Bhaji","price":130,"emoji":"🥘","desc":"Mumbai's iconic buttery vegetable mash"},
                    {"id":"mi8","name":"Vada Pav","price":40,"emoji":"🍔","desc":"The Mumbai burger — spicy potato vada"},
                    {"id":"mi9","name":"Misal Pav","price":100,"emoji":"🌶️","desc":"Sprouted moth bean curry with pav"},
                    {"id":"mi10","name":"Bhel Puri","price":60,"emoji":"🥗","desc":"Puffed rice chaat — light & tangy"},
                    {"id":"mi11","name":"Kulfi Falooda","price":90,"emoji":"🍨","desc":"Rose falooda with pistachio kulfi"},
                    {"id":"mi12","name":"Cutting Chai","price":20,"emoji":"🍵","desc":"Half cup of strong Mumbai chai"},
                ]
            },
            {
                "id": "mum_r3",
                "name": "Trishna",
                "area": "Kala Ghoda",
                "cuisine": "Seafood",
                "rating": 4.6,
                "delivery_time": "40-45",
                "min_order": 300,
                "emoji": "🦞",
                "node_id": 3,
                "menu": [
                    {"id":"mi13","name":"Butter Garlic Crab","price":750,"emoji":"🦀","desc":"Trishna's legendary crab dish"},
                    {"id":"mi14","name":"Koliwada Prawns","price":520,"emoji":"🍤","desc":"Crispy spiced fried prawns, Mumbai style"},
                    {"id":"mi15","name":"Bombil (Bombay Duck) Fry","price":200,"emoji":"🐟","desc":"Classic Bombay duck fried crispy"},
                    {"id":"mi16","name":"Fish Curry Rice","price":280,"emoji":"🍛","desc":"Goan-style coconut fish curry"},
                    {"id":"mi17","name":"Sol Kadhi","price":80,"emoji":"🥛","desc":"Cooling kokum coconut drink"},
                    {"id":"mi18","name":"Modak","price":100,"emoji":"🍡","desc":"Steamed sweet rice dumpling"},
                ]
            }
        ],
        "graph": {
            "nodes": {
                1:  {"name":"Britannia (Ballard Est.)", "lat":18.9355,"lng":72.8394,"type":"restaurant"},
                2:  {"name":"Sardar PB (Tardeo)",       "lat":19.0178,"lng":72.8129,"type":"restaurant"},
                3:  {"name":"Trishna (Kala Ghoda)",     "lat":18.9322,"lng":72.8311,"type":"restaurant"},
                4:  {"name":"Junction — Dadar",         "lat":19.0178,"lng":72.8478,"type":"junction"},
                5:  {"name":"Junction — Andheri",       "lat":19.1136,"lng":72.8697,"type":"junction"},
                6:  {"name":"Junction — Kurla",         "lat":19.0728,"lng":72.8826,"type":"junction"},
                7:  {"name":"Powai",                    "lat":19.1197,"lng":72.9051,"type":"customer"},
                8:  {"name":"Thane",                    "lat":19.2183,"lng":72.9781,"type":"customer"},
                9:  {"name":"Worli",                    "lat":19.0130,"lng":72.8153,"type":"customer"},
                10: {"name":"Juhu",                     "lat":19.1075,"lng":72.8263,"type":"customer"},
            },
            "edges": [
                (1,4,6),(1,9,4),(2,4,5),(2,9,4),(3,4,7),(3,9,3),
                (4,6,4),(4,9,5),(5,6,5),(5,7,4),(5,10,4),(6,7,6),(6,8,9),(7,8,7)
            ]
        },
        "delivery_areas": {7:"Powai",8:"Thane",9:"Worli",10:"Juhu"}
    },

    # ════════════════════════════════════════════
    "Delhi": {
        "center": [28.6139, 77.2090],
        "zoom": 11,
        "banner": "🕌 Capital of India",
        "restaurants": [
            {
                "id": "del_r1",
                "name": "Karim's",
                "area": "Jama Masjid",
                "cuisine": "Mughlai",
                "rating": 4.6,
                "delivery_time": "40-45",
                "min_order": 250,
                "emoji": "🍖",
                "node_id": 1,
                "menu": [
                    {"id":"di1","name":"Mutton Korma","price":420,"emoji":"🍖","desc":"Rich Mughal-era slow-cooked lamb"},
                    {"id":"di2","name":"Seekh Kebab","price":300,"emoji":"🍢","desc":"Charcoal-grilled minced meat kebab"},
                    {"id":"di3","name":"Nihari","price":360,"emoji":"🥘","desc":"Overnight slow-cooked meat stew"},
                    {"id":"di4","name":"Butter Chicken","price":320,"emoji":"🍗","desc":"Delhi's famous tomato butter chicken"},
                    {"id":"di5","name":"Tandoori Naan","price":40,"emoji":"🫓","desc":"Fresh-baked clay-oven naan"},
                    {"id":"di6","name":"Shahi Tukda","price":120,"emoji":"🍮","desc":"Royal fried bread pudding in rabri"},
                ]
            },
            {
                "id": "del_r2",
                "name": "Haldiram's",
                "area": "Connaught Place",
                "cuisine": "North Indian / Sweets",
                "rating": 4.3,
                "delivery_time": "20-25",
                "min_order": 100,
                "emoji": "🍱",
                "node_id": 2,
                "menu": [
                    {"id":"di7","name":"Dal Makhani","price":180,"emoji":"🥘","desc":"Creamy overnight black lentils"},
                    {"id":"di8","name":"Chole Bhature","price":130,"emoji":"🍽️","desc":"Spicy chickpea with puffed bhatura"},
                    {"id":"di9","name":"Aloo Paratha","price":80,"emoji":"🫓","desc":"Stuffed potato flatbread with makhan"},
                    {"id":"di10","name":"Rasgulla","price":60,"emoji":"🍡","desc":"Soft spongy cottage cheese balls"},
                    {"id":"di11","name":"Sweet Lassi","price":70,"emoji":"🥛","desc":"Thick rose-flavoured cold lassi"},
                    {"id":"di12","name":"Samosa (2 pcs)","price":30,"emoji":"🥟","desc":"Crispy potato-pea samosa"},
                ]
            },
            {
                "id": "del_r3",
                "name": "Saravana Bhavan",
                "area": "Rajouri Garden",
                "cuisine": "South Indian",
                "rating": 4.4,
                "delivery_time": "25-30",
                "min_order": 100,
                "emoji": "🏪",
                "node_id": 3,
                "menu": [
                    {"id":"di13","name":"Ghee Pongal","price":100,"emoji":"🥣","desc":"Ghee-drizzled rice-lentil comfort dish"},
                    {"id":"di14","name":"Paper Roast Dosa","price":130,"emoji":"🫓","desc":"Wafer-thin crispy dosa"},
                    {"id":"di15","name":"Uthappam","price":110,"emoji":"🥞","desc":"Thick rice pancake with toppings"},
                    {"id":"di16","name":"Lemon Rice","price":90,"emoji":"🍋","desc":"Tangy turmeric lemon rice"},
                    {"id":"di17","name":"Payasam","price":80,"emoji":"🍮","desc":"Sweet vermicelli kheer"},
                    {"id":"di18","name":"Buttermilk","price":40,"emoji":"🥛","desc":"Salted spiced buttermilk"},
                ]
            }
        ],
        "graph": {
            "nodes": {
                1:  {"name":"Karim's (Jama Masjid)",    "lat":28.6507,"lng":77.2334,"type":"restaurant"},
                2:  {"name":"Haldiram's (CP)",           "lat":28.6315,"lng":77.2167,"type":"restaurant"},
                3:  {"name":"Saravana (Rajouri Gdn)",    "lat":28.6471,"lng":77.1204,"type":"restaurant"},
                4:  {"name":"Junction — Lajpat Nagar",   "lat":28.5700,"lng":77.2430,"type":"junction"},
                5:  {"name":"Junction — Noida Sec-18",   "lat":28.5700,"lng":77.3210,"type":"junction"},
                6:  {"name":"Junction — Karol Bagh",     "lat":28.6518,"lng":77.1900,"type":"junction"},
                7:  {"name":"Noida",                     "lat":28.5355,"lng":77.3910,"type":"customer"},
                8:  {"name":"Gurgaon",                   "lat":28.4595,"lng":77.0266,"type":"customer"},
                9:  {"name":"Dwarka",                    "lat":28.5921,"lng":77.0460,"type":"customer"},
                10: {"name":"Rohini",                    "lat":28.7495,"lng":77.0626,"type":"customer"},
            },
            "edges": [
                (1,4,7),(1,2,5),(2,6,4),(2,4,8),(3,6,5),(3,9,8),
                (4,5,9),(4,9,11),(5,7,6),(6,9,9),(6,10,10),(6,3,5),(7,5,6),(9,8,12)
            ]
        },
        "delivery_areas": {7:"Noida",8:"Gurgaon",9:"Dwarka",10:"Rohini"}
    }
}

# -------------------------------------------------
# Additional PT-project data expansion
# - More cities
# - More restaurants and menu items
# - Ensures Seafood / Mughlai / Parsi filters have matches
# -------------------------------------------------

CITIES["Chennai"]["restaurants"].append({
    "id": "chn_r4",
    "name": "Bay Nawab House",
    "area": "Nungambakkam",
    "cuisine": "Seafood / Mughlai / Parsi",
    "rating": 4.4,
    "delivery_time": "30-35",
    "min_order": 180,
    "emoji": "🦐",
    "node_id": 2,
    "menu": [
        {"id":"ci19","name":"Prawn Koliwada","price":260,"emoji":"🍤","desc":"Crispy prawns with coastal masala"},
        {"id":"ci20","name":"Mutton Nihari","price":300,"emoji":"🍲","desc":"Slow-cooked rich Mughlai stew"},
        {"id":"ci21","name":"Parsi Berry Pulao","price":240,"emoji":"🍛","desc":"Fragrant rice with sweet-tangy berries"},
        {"id":"ci22","name":"Fish Tikka","price":280,"emoji":"🐟","desc":"Smoky tandoor grilled fish cubes"},
        {"id":"ci23","name":"Chicken Seekh Kebab","price":220,"emoji":"🍢","desc":"Juicy kebabs with aromatic spices"},
        {"id":"ci24","name":"Caramel Custard","price":110,"emoji":"🍮","desc":"Classic silky custard dessert"},
    ]
})

CITIES["Chennai"]["restaurants"].append({
    "id": "chn_r5",
    "name": "Universal Fusion Kitchen",
    "area": "Velachery",
    "cuisine": "Veg / Non-Veg / Tiffins / Seafood / Biryani",
    "rating": 4.6,
    "delivery_time": "25-35",
    "min_order": 140,
    "emoji": "🍽️",
    "node_id": 3,
    "menu": [
        {"id":"cf1","name":"Idli (2 pcs)","price":45,"emoji":"🍚","desc":"Soft steamed idlis with chutney and sambar"},
        {"id":"cf2","name":"Masala Dosa","price":85,"emoji":"🫓","desc":"Crispy dosa with potato masala filling"},
        {"id":"cf3","name":"Puri (2 pcs)","price":65,"emoji":"🥞","desc":"Hot puffed puris served with potato curry"},
        {"id":"cf4","name":"Vada","price":50,"emoji":"🍩","desc":"Crunchy medu vada served with chutney"},
        {"id":"cf5","name":"Upma","price":60,"emoji":"🥣","desc":"Savory semolina upma with veggies"},
        {"id":"cf6","name":"Pongal","price":80,"emoji":"🍲","desc":"Ghee pongal with pepper and cashews"},
        {"id":"cf7","name":"Paneer Veg Biryani","price":210,"emoji":"🍛","desc":"Aromatic biryani with paneer and spices"},
        {"id":"cf8","name":"Mushroom Veg Biryani","price":205,"emoji":"🍛","desc":"Fragrant mushroom dum biryani"},
        {"id":"cf9","name":"Sweet Corn Veg Biryani","price":195,"emoji":"🍛","desc":"Mild spiced sweet corn biryani"},
        {"id":"cf10","name":"Chicken Biryani","price":245,"emoji":"🍗","desc":"Classic dum chicken biryani"},
        {"id":"cf11","name":"Fish Fry","price":230,"emoji":"🐟","desc":"Spiced crispy fish fry"},
        {"id":"cf12","name":"Prawn Masala","price":290,"emoji":"🍤","desc":"Coastal style prawn masala curry"},
    ]
})

CITIES["Bengaluru"]["restaurants"].append({
    "id": "blr_r4",
    "name": "Sultan Coast Table",
    "area": "HSR Layout",
    "cuisine": "Seafood / Mughlai / Parsi",
    "rating": 4.5,
    "delivery_time": "30-40",
    "min_order": 200,
    "emoji": "🦞",
    "node_id": 3,
    "menu": [
        {"id":"bi19","name":"Butter Garlic Prawns","price":320,"emoji":"🦐","desc":"Prawns tossed in garlic-butter sauce"},
        {"id":"bi20","name":"Chicken Korma","price":260,"emoji":"🍛","desc":"Mild creamy Mughlai curry"},
        {"id":"bi21","name":"Patra ni Machhi","price":340,"emoji":"🐟","desc":"Banana-leaf steamed fish in chutney"},
        {"id":"bi22","name":"Lamb Seekh Roll","price":210,"emoji":"🌯","desc":"Spiced lamb seekh wrapped in roomali"},
        {"id":"bi23","name":"Sali Boti","price":290,"emoji":"🍖","desc":"Parsi-style lamb curry with potato straws"},
        {"id":"bi24","name":"Falooda","price":120,"emoji":"🥤","desc":"Rose milk dessert drink with vermicelli"},
    ]
})

CITIES["Mumbai"]["restaurants"].append({
    "id": "mum_r4",
    "name": "Nawab Darbar",
    "area": "Bandra",
    "cuisine": "Mughlai",
    "rating": 4.4,
    "delivery_time": "35-40",
    "min_order": 220,
    "emoji": "🍖",
    "node_id": 2,
    "menu": [
        {"id":"mi19","name":"Chicken Changezi","price":340,"emoji":"🍗","desc":"Rich tomato-cashew Mughlai gravy"},
        {"id":"mi20","name":"Mutton Rogan Josh","price":380,"emoji":"🍲","desc":"Aromatic slow-cooked mutton curry"},
        {"id":"mi21","name":"Shahi Paneer","price":240,"emoji":"🧀","desc":"Paneer in velvety royal gravy"},
        {"id":"mi22","name":"Roomali Roti","price":40,"emoji":"🫓","desc":"Soft handkerchief-thin bread"},
        {"id":"mi23","name":"Chicken Malai Tikka","price":280,"emoji":"🍢","desc":"Creamy charcoal grilled chicken"},
        {"id":"mi24","name":"Phirni","price":90,"emoji":"🍮","desc":"Chilled rice-milk dessert"},
    ]
})

CITIES["Delhi"]["restaurants"].append({
    "id": "del_r4",
    "name": "Darya Royal Kitchen",
    "area": "Khan Market",
    "cuisine": "Seafood / Mughlai / Parsi",
    "rating": 4.5,
    "delivery_time": "35-45",
    "min_order": 250,
    "emoji": "🦀",
    "node_id": 1,
    "menu": [
        {"id":"di19","name":"Amritsari Fish Fry","price":280,"emoji":"🐟","desc":"Crispy batter-fried fish fillets"},
        {"id":"di20","name":"Murgh Musallam","price":420,"emoji":"🍗","desc":"Whole-spice Mughlai style chicken"},
        {"id":"di21","name":"Parsi Dhansak","price":300,"emoji":"🥘","desc":"Lentil-meat stew with caramelized rice"},
        {"id":"di22","name":"Prawn Biryani","price":360,"emoji":"🍛","desc":"Saffron basmati layered with prawns"},
        {"id":"di23","name":"Mutton Seekh Kebab","price":320,"emoji":"🍢","desc":"Smoky minced mutton skewers"},
        {"id":"di24","name":"Kulfi Rabri","price":110,"emoji":"🍨","desc":"Creamy frozen milk dessert"},
    ]
})

CITIES["Hyderabad"] = {
    "center": [17.3850, 78.4867],
    "zoom": 12,
    "banner": "🕌 City of Pearls",
    "restaurants": [
        {
            "id": "hyd_r1",
            "name": "Paradise Biryani",
            "area": "Secunderabad",
            "cuisine": "Biryani",
            "rating": 4.6,
            "delivery_time": "25-30",
            "min_order": 150,
            "emoji": "🍛",
            "node_id": 1,
            "menu": [
                {"id":"hy1","name":"Chicken Dum Biryani","price":260,"emoji":"🍛","desc":"Classic Hyderabadi dum biryani"},
                {"id":"hy2","name":"Mutton Biryani","price":330,"emoji":"🍛","desc":"Slow-cooked mutton layered rice"},
                {"id":"hy3","name":"Double Ka Meetha","price":110,"emoji":"🍮","desc":"Bread pudding in saffron milk"},
                {"id":"hy4","name":"Mirchi Ka Salan","price":90,"emoji":"🌶️","desc":"Tangy sesame-peanut curry"},
                {"id":"hy5","name":"Haleem","price":220,"emoji":"🥣","desc":"Protein-rich wheat and meat stew"},
                {"id":"hy6","name":"Qubani Ka Meetha","price":120,"emoji":"🍑","desc":"Apricot dessert with cream"},
            ]
        },
        {
            "id": "hyd_r2",
            "name": "Charminar Darbar",
            "area": "Old City",
            "cuisine": "Mughlai",
            "rating": 4.4,
            "delivery_time": "35-40",
            "min_order": 220,
            "emoji": "🍖",
            "node_id": 2,
            "menu": [
                {"id":"hy7","name":"Mutton Korma","price":360,"emoji":"🍲","desc":"Rich slow-cooked Mughlai curry"},
                {"id":"hy8","name":"Chicken Reshmi Kebab","price":290,"emoji":"🍢","desc":"Soft juicy kebabs with cream"},
                {"id":"hy9","name":"Nalli Nihari","price":390,"emoji":"🥘","desc":"Bone marrow mutton stew"},
                {"id":"hy10","name":"Shahi Tukda","price":130,"emoji":"🍮","desc":"Royal fried bread dessert"},
                {"id":"hy11","name":"Rumali Roti","price":40,"emoji":"🫓","desc":"Thin hand-tossed flatbread"},
                {"id":"hy12","name":"Chicken Tangdi","price":280,"emoji":"🍗","desc":"Spiced tandoor leg pieces"},
            ]
        },
        {
            "id": "hyd_r3",
            "name": "Parsi Dock & Grill",
            "area": "Banjara Hills",
            "cuisine": "Seafood / Parsi",
            "rating": 4.5,
            "delivery_time": "30-35",
            "min_order": 240,
            "emoji": "🦐",
            "node_id": 3,
            "menu": [
                {"id":"hy13","name":"Patra ni Machhi","price":360,"emoji":"🐟","desc":"Fish steamed in coriander chutney"},
                {"id":"hy14","name":"Butter Garlic Crab","price":520,"emoji":"🦀","desc":"Crab tossed in garlic butter"},
                {"id":"hy15","name":"Parsi Salli Chicken","price":310,"emoji":"🍗","desc":"Chicken curry topped with potato straws"},
                {"id":"hy16","name":"Prawn Masala Fry","price":340,"emoji":"🍤","desc":"Pan-fried prawns in spice rub"},
                {"id":"hy17","name":"Lagan Nu Custard","price":120,"emoji":"🍮","desc":"Traditional baked Parsi custard"},
                {"id":"hy18","name":"Berry Pulao","price":250,"emoji":"🍚","desc":"Sweet-savory berry rice"},
            ]
        },
        {
            "id": "hyd_r4",
            "name": "Deccan Fusion Deck",
            "area": "Madhapur",
            "cuisine": "Seafood / Mughlai / Parsi",
            "rating": 4.3,
            "delivery_time": "30-40",
            "min_order": 200,
            "emoji": "🍽️",
            "node_id": 4,
            "menu": [
                {"id":"hy19","name":"Seafood Korma Bowl","price":380,"emoji":"🍲","desc":"Mixed seafood in Mughlai korma base"},
                {"id":"hy20","name":"Smoked Seekh Platter","price":320,"emoji":"🍢","desc":"Assorted juicy kebab selection"},
                {"id":"hy21","name":"Parsi Dhansak Rice","price":290,"emoji":"🍛","desc":"Hearty lentil curry with fragrant rice"},
                {"id":"hy22","name":"Tandoori Pomfret","price":420,"emoji":"🐟","desc":"Whole pomfret charcoal grilled"},
                {"id":"hy23","name":"Mutton Pulao","price":340,"emoji":"🍚","desc":"Mild aromatic rice with tender meat"},
                {"id":"hy24","name":"Rose Falooda","price":130,"emoji":"🥤","desc":"Chilled rose milk with vermicelli"},
            ]
        },
    ],
    "graph": {
        "nodes": {
            1:  {"name":"Paradise (Secunderabad)",    "lat":17.4401,"lng":78.4983,"type":"restaurant"},
            2:  {"name":"Charminar Darbar (Old City)", "lat":17.3616,"lng":78.4747,"type":"restaurant"},
            3:  {"name":"Parsi Dock (Banjara Hills)",  "lat":17.4126,"lng":78.4482,"type":"restaurant"},
            4:  {"name":"Deccan Fusion (Madhapur)",    "lat":17.4485,"lng":78.3915,"type":"restaurant"},
            5:  {"name":"Junction - Begumpet",         "lat":17.4447,"lng":78.4664,"type":"junction"},
            6:  {"name":"Junction - Lakdikapul",       "lat":17.4039,"lng":78.4626,"type":"junction"},
            7:  {"name":"Junction - Kukatpally",       "lat":17.4933,"lng":78.3996,"type":"junction"},
            8:  {"name":"Gachibowli",                  "lat":17.4400,"lng":78.3489,"type":"customer"},
            9:  {"name":"Uppal",                       "lat":17.4018,"lng":78.5591,"type":"customer"},
            10: {"name":"LB Nagar",                    "lat":17.3457,"lng":78.5520,"type":"customer"},
            11: {"name":"Miyapur",                     "lat":17.4960,"lng":78.3570,"type":"customer"},
        },
        "edges": [
            (1,5,4),(1,6,6),(2,6,4),(2,10,8),(3,5,5),(3,6,6),(4,7,4),(4,8,5),
            (5,6,3),(5,7,6),(6,9,8),(6,10,7),(7,11,5),(7,8,6),(8,11,4),(9,10,6)
        ]
    },
    "delivery_areas": {8:"Gachibowli",9:"Uppal",10:"LB Nagar",11:"Miyapur"}
}

CITIES["Kolkata"] = {
    "center": [22.5726, 88.3639],
    "zoom": 12,
    "banner": "🌉 City of Joy",
    "restaurants": [
        {
            "id": "kol_r1",
            "name": "Arsalan",
            "area": "Park Circus",
            "cuisine": "Mughlai / Biryani",
            "rating": 4.6,
            "delivery_time": "30-35",
            "min_order": 180,
            "emoji": "🍛",
            "node_id": 1,
            "menu": [
                {"id":"ko1","name":"Kolkata Mutton Biryani","price":320,"emoji":"🍛","desc":"Iconic biryani with potato and egg"},
                {"id":"ko2","name":"Chicken Chaap","price":240,"emoji":"🍗","desc":"Rich aromatic Mughlai chicken"},
                {"id":"ko3","name":"Mutton Rezala","price":360,"emoji":"🍲","desc":"White gravy Mughlai specialty"},
                {"id":"ko4","name":"Firni","price":90,"emoji":"🍮","desc":"Classic chilled dessert"},
                {"id":"ko5","name":"Kebabs Platter","price":290,"emoji":"🍢","desc":"Assorted grilled seekh kebabs"},
                {"id":"ko6","name":"Roomali Roti","price":40,"emoji":"🫓","desc":"Thin soft folded roti"},
            ]
        },
        {
            "id": "kol_r2",
            "name": "Peter Cat",
            "area": "Park Street",
            "cuisine": "Parsi / Continental",
            "rating": 4.4,
            "delivery_time": "30-40",
            "min_order": 220,
            "emoji": "🍽️",
            "node_id": 2,
            "menu": [
                {"id":"ko7","name":"Chelo Kebab","price":330,"emoji":"🍢","desc":"Signature skewered kebab and butter rice"},
                {"id":"ko8","name":"Parsi Salli Boti","price":310,"emoji":"🍖","desc":"Lamb curry with crispy potato sticks"},
                {"id":"ko9","name":"Berry Pulao","price":260,"emoji":"🍚","desc":"Fragrant Parsi berry rice"},
                {"id":"ko10","name":"Devilled Crab","price":420,"emoji":"🦀","desc":"Spiced baked crab meat"},
                {"id":"ko11","name":"Baked Rosogolla","price":130,"emoji":"🍮","desc":"Kolkata style caramel baked dessert"},
                {"id":"ko12","name":"Mint Cooler","price":70,"emoji":"🥤","desc":"Refreshing mint-lime beverage"},
            ]
        },
        {
            "id": "kol_r3",
            "name": "Bhojohori Manna",
            "area": "Salt Lake",
            "cuisine": "Seafood / Bengali",
            "rating": 4.5,
            "delivery_time": "25-30",
            "min_order": 160,
            "emoji": "🐟",
            "node_id": 3,
            "menu": [
                {"id":"ko13","name":"Prawn Malai Curry","price":340,"emoji":"🦐","desc":"Prawns in creamy coconut gravy"},
                {"id":"ko14","name":"Bhetki Paturi","price":300,"emoji":"🐟","desc":"Banana-leaf steamed fish fillet"},
                {"id":"ko15","name":"Fish Fry","price":220,"emoji":"🍤","desc":"Crumb-fried Kolkata style fish"},
                {"id":"ko16","name":"Kosha Mangsho","price":320,"emoji":"🍖","desc":"Slow-cooked Bengali mutton curry"},
                {"id":"ko17","name":"Mishti Doi","price":80,"emoji":"🍨","desc":"Sweet caramelized curd"},
                {"id":"ko18","name":"Luchi (4 pcs)","price":70,"emoji":"🫓","desc":"Soft puffed Bengali bread"},
            ]
        },
        {
            "id": "kol_r4",
            "name": "Hooghly Royal Dock",
            "area": "Howrah",
            "cuisine": "Seafood / Mughlai / Parsi",
            "rating": 4.3,
            "delivery_time": "35-45",
            "min_order": 240,
            "emoji": "🦞",
            "node_id": 4,
            "menu": [
                {"id":"ko19","name":"Royal Fish Rezala","price":360,"emoji":"🍲","desc":"Fish cooked in Mughlai rezala style"},
                {"id":"ko20","name":"Prawn Seekh Kebab","price":330,"emoji":"🍢","desc":"Juicy prawn-mince skewers"},
                {"id":"ko21","name":"Parsi Dhansak","price":290,"emoji":"🥘","desc":"Lentil-meat curry with rice"},
                {"id":"ko22","name":"Crab Butter Pepper","price":470,"emoji":"🦀","desc":"Crab in peppery butter glaze"},
                {"id":"ko23","name":"Mutton Biryani","price":340,"emoji":"🍛","desc":"Aromatic rice with tender mutton"},
                {"id":"ko24","name":"Rabri Falooda","price":140,"emoji":"🥤","desc":"Thick rabri with falooda noodles"},
            ]
        },
    ],
    "graph": {
        "nodes": {
            1:  {"name":"Arsalan (Park Circus)",      "lat":22.5367,"lng":88.3652,"type":"restaurant"},
            2:  {"name":"Peter Cat (Park Street)",     "lat":22.5514,"lng":88.3529,"type":"restaurant"},
            3:  {"name":"Bhojohori (Salt Lake)",       "lat":22.5867,"lng":88.4170,"type":"restaurant"},
            4:  {"name":"Royal Dock (Howrah)",         "lat":22.5958,"lng":88.2636,"type":"restaurant"},
            5:  {"name":"Junction - Esplanade",        "lat":22.5663,"lng":88.3529,"type":"junction"},
            6:  {"name":"Junction - Sealdah",          "lat":22.5697,"lng":88.3690,"type":"junction"},
            7:  {"name":"Junction - Ultadanga",        "lat":22.5968,"lng":88.3924,"type":"junction"},
            8:  {"name":"New Town",                    "lat":22.5750,"lng":88.4790,"type":"customer"},
            9:  {"name":"Dum Dum",                     "lat":22.6204,"lng":88.4222,"type":"customer"},
            10: {"name":"Behala",                      "lat":22.5008,"lng":88.3186,"type":"customer"},
            11: {"name":"Howrah Maidan",               "lat":22.5882,"lng":88.3394,"type":"customer"},
        },
        "edges": [
            (1,6,3),(1,5,4),(2,5,2),(2,6,3),(3,7,3),(3,8,6),(4,5,5),(4,11,3),
            (5,6,2),(5,10,6),(6,7,4),(6,9,6),(7,8,5),(7,9,4),(5,11,4),(10,11,7)
        ]
    },
    "delivery_areas": {8:"New Town",9:"Dum Dum",10:"Behala",11:"Howrah Maidan"}
}


def _ensure_city_category_coverage(city_name, city_code, category_templates, min_per_category=4, min_total=24):
    """Ensure each target city has strong category coverage and enough total restaurants."""
    city = CITIES.get(city_name)
    if not city:
        return

    restaurants = city.get("restaurants", [])
    required = {
        "South Indian": 4,
        "Biryani": 4,
        "Fast Food": 4,
        "Seafood": 4,
        "Mughlai": 4,
        "Parsi": 4,
    }

    def count_in_category(cat):
        cat_l = cat.lower()
        return sum(1 for r in restaurants if cat_l in str(r.get("cuisine", "")).lower())

    next_num = len(restaurants) + 1
    used_ids = {str(r.get("id", "")) for r in restaurants}
    areas = list(city.get("delivery_areas", {}).values()) or ["Central"]
    node_cycle = sorted(city.get("graph", {}).get("nodes", {}).keys())[:4] or [1]

    def add_restaurant_for_category(category):
        nonlocal next_num
        tpl = category_templates[category]
        rid = f"{city_code}_auto_{next_num}"
        while rid in used_ids:
            next_num += 1
            rid = f"{city_code}_auto_{next_num}"

        area = areas[(next_num - 1) % len(areas)]
        menu_items = []
        for idx, item in enumerate(tpl["menu"], start=1):
            menu_items.append({
                "id": f"{rid}_m{idx}",
                "name": item["name"],
                "price": item["price"],
                "emoji": item["emoji"],
                "desc": item["desc"],
            })

        restaurants.append({
            "id": rid,
            "name": f"{tpl['name_prefix']} {next_num}",
            "area": area,
            "cuisine": category,
            "rating": 4.0 + ((next_num % 8) / 10.0),  # 4.0 to 4.7
            "delivery_time": "25-35",
            "min_order": 120 + (next_num % 6) * 10,
            "emoji": tpl["emoji"],
            "node_id": node_cycle[(next_num - 1) % len(node_cycle)],
            "menu": menu_items,
        })
        used_ids.add(rid)
        next_num += 1

    # Step 1: minimum 4 restaurants per category.
    for category, min_count in required.items():
        while count_in_category(category) < max(1, min(min_per_category, min_count)):
            add_restaurant_for_category(category)

    # Step 2: enough restaurants in "All".
    fill_order = ["South Indian", "Fast Food", "Seafood", "Mughlai", "Parsi", "Biryani"]
    fill_idx = 0
    while len(restaurants) < min_total:
        add_restaurant_for_category(fill_order[fill_idx % len(fill_order)])
        fill_idx += 1


CITY_CATEGORY_TEMPLATES = {
    "Chennai": {
        "South Indian": {"name_prefix": "South Spice", "emoji": "🥘", "menu": [{"name": "Kanchipuram Idli", "price": 70, "emoji": "🍚", "desc": "Pepper-spiced Kanchipuram style idli"}, {"name": "Ghee Roast Dosa", "price": 120, "emoji": "🫓", "desc": "Extra crispy dosa with ghee roast"}, {"name": "Pongal", "price": 80, "emoji": "🍲", "desc": "Ghee pongal with pepper and cashew"}, {"name": "Filter Coffee", "price": 35, "emoji": "☕", "desc": "Strong Chennai filter kaapi"}]},
        "Biryani": {"name_prefix": "Marina Dum", "emoji": "🍛", "menu": [{"name": "Ambur Chicken Biryani", "price": 260, "emoji": "🍗", "desc": "Tamil-style seeraga samba biryani"}, {"name": "Paneer Veg Biryani", "price": 200, "emoji": "🍛", "desc": "Paneer dum biryani with mild masala"}, {"name": "Mushroom Veg Biryani", "price": 190, "emoji": "🍛", "desc": "Mushroom biryani with mint notes"}, {"name": "Brinjal Dalcha", "price": 80, "emoji": "🥣", "desc": "Tangy dalcha side for biryani"}]},
        "Fast Food": {"name_prefix": "Chennai StreetBite", "emoji": "🍔", "menu": [{"name": "Kothu Parotta Roll", "price": 170, "emoji": "🌯", "desc": "Street-style kothu wrapped roll"}, {"name": "Cheese Burger", "price": 160, "emoji": "🍔", "desc": "Loaded burger with melted cheese"}, {"name": "Peri Peri Fries", "price": 120, "emoji": "🍟", "desc": "Spicy peri peri crispy fries"}, {"name": "Cold Coffee", "price": 90, "emoji": "🥤", "desc": "Chilled creamy coffee"}]},
        "Seafood": {"name_prefix": "Bay Catch", "emoji": "🦐", "menu": [{"name": "Vanjaram Fish Fry", "price": 280, "emoji": "🐟", "desc": "Seer fish fry in coastal spices"}, {"name": "Prawn Pepper Masala", "price": 310, "emoji": "🍤", "desc": "Black pepper prawn masala"}, {"name": "Crab Roast", "price": 360, "emoji": "🦀", "desc": "Roasted crab in Chettinad masala"}, {"name": "Nannari Soda", "price": 60, "emoji": "🥤", "desc": "Traditional herbal soda"}]},
        "Mughlai": {"name_prefix": "Arcot Royal", "emoji": "🍖", "menu": [{"name": "Chicken Korma", "price": 260, "emoji": "🍗", "desc": "Creamy Mughlai chicken korma"}, {"name": "Mutton Nihari", "price": 320, "emoji": "🍲", "desc": "Slow-cooked mutton stew"}, {"name": "Seekh Kebab", "price": 240, "emoji": "🍢", "desc": "Charcoal grilled seekh kebab"}, {"name": "Roomali Roti", "price": 40, "emoji": "🫓", "desc": "Soft roomali roti"}]},
        "Parsi": {"name_prefix": "Parsi Heritage", "emoji": "🏛️", "menu": [{"name": "Berry Pulao", "price": 250, "emoji": "🍚", "desc": "Sweet tangy berry rice"}, {"name": "Dhansak", "price": 280, "emoji": "🥘", "desc": "Classic Parsi lentil meat curry"}, {"name": "Sali Boti", "price": 300, "emoji": "🍖", "desc": "Lamb curry with potato straws"}, {"name": "Caramel Custard", "price": 95, "emoji": "🍮", "desc": "Silky baked custard"}]},
    },
    "Bengaluru": {
        "South Indian": {"name_prefix": "Benne Tiffin", "emoji": "🥘", "menu": [{"name": "Benne Dosa", "price": 110, "emoji": "🫓", "desc": "Bangalore butter dosa"}, {"name": "Ragi Mudde Meal", "price": 130, "emoji": "🍚", "desc": "Ragi mudde with spicy soppu saaru"}, {"name": "Bisi Bele Bath", "price": 120, "emoji": "🥣", "desc": "Hot lentil-rice masala bath"}, {"name": "Filter Coffee", "price": 40, "emoji": "☕", "desc": "Rich Bengaluru filter coffee"}]},
        "Biryani": {"name_prefix": "Garden Dum", "emoji": "🍛", "menu": [{"name": "Donne Chicken Biryani", "price": 250, "emoji": "🍗", "desc": "Leaf-bowl style donne biryani"}, {"name": "Paneer Donne Biryani", "price": 210, "emoji": "🍛", "desc": "Donne-style paneer biryani"}, {"name": "Mushroom Donne Biryani", "price": 205, "emoji": "🍛", "desc": "Mushroom seeraga biryani"}, {"name": "Onion Raita", "price": 45, "emoji": "🥛", "desc": "Cooling onion curd side"}]},
        "Fast Food": {"name_prefix": "Indiranagar Bites", "emoji": "🍔", "menu": [{"name": "Smash Burger", "price": 190, "emoji": "🍔", "desc": "Double smashed patty burger"}, {"name": "Loaded Nachos", "price": 160, "emoji": "🧀", "desc": "Cheesy nachos with jalapenos"}, {"name": "Wood Fired Veg Pizza", "price": 230, "emoji": "🍕", "desc": "Thin crust wood-fired pizza"}, {"name": "Chocolate Shake", "price": 140, "emoji": "🥤", "desc": "Thick cold chocolate shake"}]},
        "Seafood": {"name_prefix": "Mangalore Coast", "emoji": "🦐", "menu": [{"name": "Mangalorean Fish Curry", "price": 290, "emoji": "🐟", "desc": "Tangy coconut fish curry"}, {"name": "Prawn Ghee Roast", "price": 340, "emoji": "🍤", "desc": "Spicy Mangalore-style ghee roast"}, {"name": "Crab Sukka", "price": 380, "emoji": "🦀", "desc": "Dry roasted crab masala"}, {"name": "Neer Dosa", "price": 90, "emoji": "🫓", "desc": "Soft coastal rice crepe"}]},
        "Mughlai": {"name_prefix": "Sultan's Feast", "emoji": "🍖", "menu": [{"name": "Murgh Musallam", "price": 330, "emoji": "🍗", "desc": "Whole roasted Mughlai chicken"}, {"name": "Mutton Rogan Josh", "price": 360, "emoji": "🍲", "desc": "Kashmiri-style mutton gravy"}, {"name": "Galouti Kebab", "price": 280, "emoji": "🍢", "desc": "Soft melt-in-mouth kebabs"}, {"name": "Sheermal", "price": 60, "emoji": "🫓", "desc": "Saffron-flavored Mughlai bread"}]},
        "Parsi": {"name_prefix": "Cubbon Parsi Table", "emoji": "🏛️", "menu": [{"name": "Parsi Patra ni Machhi", "price": 330, "emoji": "🐟", "desc": "Fish steamed in banana leaf chutney"}, {"name": "Parsi Chicken Farcha", "price": 270, "emoji": "🍗", "desc": "Crispy fried Parsi chicken"}, {"name": "Laganu Custard", "price": 120, "emoji": "🍮", "desc": "Traditional Parsi wedding custard"}, {"name": "Raspberry Soda", "price": 70, "emoji": "🥤", "desc": "Classic Parsi café soda"}]},
    },
    "Mumbai": {
        "South Indian": {"name_prefix": "Matunga Tiffins", "emoji": "🥘", "menu": [{"name": "Mysore Sada Dosa", "price": 120, "emoji": "🫓", "desc": "Spicy red chutney dosa"}, {"name": "Mini Idli Sambar", "price": 95, "emoji": "🍚", "desc": "Ghee podi mini idlis"}, {"name": "Upma", "price": 70, "emoji": "🥣", "desc": "Classic semolina upma"}, {"name": "Filter Coffee", "price": 40, "emoji": "☕", "desc": "South style coffee in davara"}]},
        "Biryani": {"name_prefix": "Bombay Dum", "emoji": "🍛", "menu": [{"name": "Bombay Chicken Biryani", "price": 260, "emoji": "🍗", "desc": "Spicy Mumbai style chicken biryani"}, {"name": "Paneer Tikka Biryani", "price": 220, "emoji": "🍛", "desc": "Tandoori paneer layered biryani"}, {"name": "Corn Mint Biryani", "price": 200, "emoji": "🍛", "desc": "Sweet corn and mint biryani"}, {"name": "Boondi Raita", "price": 45, "emoji": "🥛", "desc": "Cool boondi curd accompaniment"}]},
        "Fast Food": {"name_prefix": "Mumbai Street Cart", "emoji": "🍔", "menu": [{"name": "Vada Pav", "price": 45, "emoji": "🍔", "desc": "Iconic Mumbai vada pav"}, {"name": "Schezwan Frankie", "price": 110, "emoji": "🌯", "desc": "Street-style spicy frankie wrap"}, {"name": "Cheese Pav Bhaji", "price": 150, "emoji": "🥘", "desc": "Buttery bhaji with cheese"}, {"name": "Falooda", "price": 120, "emoji": "🥤", "desc": "Rose falooda with kulfi"}]},
        "Seafood": {"name_prefix": "Colaba Coast", "emoji": "🦐", "menu": [{"name": "Bombil Fry", "price": 230, "emoji": "🐟", "desc": "Bombay duck crisp fry"}, {"name": "Koliwada Prawns", "price": 330, "emoji": "🍤", "desc": "Spicy koliwada fried prawns"}, {"name": "Crab Xec Xec", "price": 420, "emoji": "🦀", "desc": "Goan coconut crab curry"}, {"name": "Sol Kadhi", "price": 80, "emoji": "🥛", "desc": "Kokum coconut digestive drink"}]},
        "Mughlai": {"name_prefix": "Byculla Nawabi", "emoji": "🍖", "menu": [{"name": "Nalli Nihari", "price": 390, "emoji": "🍲", "desc": "Rich slow-cooked nalli nihari"}, {"name": "Chicken Changezi", "price": 340, "emoji": "🍗", "desc": "Tangy Mughlai chicken gravy"}, {"name": "Seekh Kebab", "price": 260, "emoji": "🍢", "desc": "Smoky grilled seekh kebabs"}, {"name": "Warqi Paratha", "price": 70, "emoji": "🫓", "desc": "Flaky layered paratha"}]},
        "Parsi": {"name_prefix": "Fort Parsi House", "emoji": "🏛️", "menu": [{"name": "Berry Pulao", "price": 290, "emoji": "🍚", "desc": "Iconic Mumbai Parsi berry pulao"}, {"name": "Dhansak", "price": 320, "emoji": "🥘", "desc": "Parsi lentil-meat curry combo"}, {"name": "Sali Margi", "price": 300, "emoji": "🍗", "desc": "Chicken with potato straws"}, {"name": "Caramel Custard", "price": 120, "emoji": "🍮", "desc": "Classic Irani café dessert"}]},
    },
    "Delhi": {
        "South Indian": {"name_prefix": "Dilli Tiffin Point", "emoji": "🥘", "menu": [{"name": "Rava Dosa", "price": 110, "emoji": "🫓", "desc": "Crunchy rava dosa with chutneys"}, {"name": "Idli Vada Combo", "price": 100, "emoji": "🍚", "desc": "Idli-vada platter with sambar"}, {"name": "Pongal", "price": 95, "emoji": "🍲", "desc": "Pepper pongal and ghee"}, {"name": "Filter Coffee", "price": 45, "emoji": "☕", "desc": "Strong south filter coffee"}]},
        "Biryani": {"name_prefix": "Dilli Dum Adda", "emoji": "🍛", "menu": [{"name": "Old Delhi Chicken Biryani", "price": 270, "emoji": "🍗", "desc": "Old Delhi spice profile biryani"}, {"name": "Paneer Tandoori Biryani", "price": 220, "emoji": "🍛", "desc": "Tandoori paneer biryani"}, {"name": "Mushroom Mint Biryani", "price": 210, "emoji": "🍛", "desc": "Mushroom biryani with mint"}, {"name": "Mirchi Ka Salan", "price": 95, "emoji": "🌶️", "desc": "Tangy peanut-chilli gravy"}]},
        "Fast Food": {"name_prefix": "CP Fast Lane", "emoji": "🍔", "menu": [{"name": "Aloo Tikki Burger", "price": 120, "emoji": "🍔", "desc": "Delhi-style aloo tikki burger"}, {"name": "Masala Loaded Fries", "price": 140, "emoji": "🍟", "desc": "Fries with tangy masala drizzle"}, {"name": "Paneer Wrap", "price": 150, "emoji": "🌯", "desc": "Smoky paneer kathi wrap"}, {"name": "Cold Badam Milk", "price": 90, "emoji": "🥤", "desc": "Chilled almond milk drink"}]},
        "Seafood": {"name_prefix": "Yamuna Coastline", "emoji": "🦐", "menu": [{"name": "Amritsari Fish", "price": 280, "emoji": "🐟", "desc": "Punjabi battered fish fry"}, {"name": "Prawn Korma", "price": 340, "emoji": "🍤", "desc": "Creamy Mughlai prawn curry"}, {"name": "Fish Tikka", "price": 310, "emoji": "🍢", "desc": "Chargrilled fish tikka cubes"}, {"name": "Mint Lassi", "price": 80, "emoji": "🥛", "desc": "Cool mint-flavored lassi"}]},
        "Mughlai": {"name_prefix": "Shahi Jama", "emoji": "🍖", "menu": [{"name": "Mutton Korma", "price": 390, "emoji": "🍲", "desc": "Old Delhi style rich korma"}, {"name": "Butter Chicken", "price": 340, "emoji": "🍗", "desc": "Delhi's signature butter chicken"}, {"name": "Galouti Kebab", "price": 300, "emoji": "🍢", "desc": "Silky Lucknowi-style galouti"}, {"name": "Sheermal", "price": 70, "emoji": "🫓", "desc": "Saffron sheermal bread"}]},
        "Parsi": {"name_prefix": "Parsi Darbar Delhi", "emoji": "🏛️", "menu": [{"name": "Parsi Dhansak", "price": 310, "emoji": "🥘", "desc": "Lentil-meat dhansak plate"}, {"name": "Berry Pulao", "price": 280, "emoji": "🍚", "desc": "Parsi style berry rice"}, {"name": "Patra ni Machhi", "price": 360, "emoji": "🐟", "desc": "Steamed fish in chutney leaf wrap"}, {"name": "Lagan Nu Custard", "price": 120, "emoji": "🍮", "desc": "Parsi baked custard"}]},
    },
    "Hyderabad": {
        "South Indian": {"name_prefix": "Telangana Tiffins", "emoji": "🥘", "menu": [{"name": "Pesarattu", "price": 110, "emoji": "🫓", "desc": "Green gram dosa with chutney"}, {"name": "Idli (2 pcs)", "price": 50, "emoji": "🍚", "desc": "Soft idli with karam podi"}, {"name": "Upma", "price": 70, "emoji": "🥣", "desc": "Rava upma with peanuts"}, {"name": "Irani Chai", "price": 45, "emoji": "🍵", "desc": "Hyderabad style strong tea"}]},
        "Biryani": {"name_prefix": "Nizam Dum House", "emoji": "🍛", "menu": [{"name": "Hyderabadi Chicken Dum Biryani", "price": 280, "emoji": "🍗", "desc": "Authentic saffron dum biryani"}, {"name": "Paneer Dum Biryani", "price": 225, "emoji": "🍛", "desc": "Paneer biryani with fried onions"}, {"name": "Corn Cashew Biryani", "price": 210, "emoji": "🍛", "desc": "Sweet corn and cashew biryani"}, {"name": "Mirchi Ka Salan", "price": 100, "emoji": "🌶️", "desc": "Classic Hyderabad biryani side"}]},
        "Fast Food": {"name_prefix": "Charminar Express", "emoji": "🍔", "menu": [{"name": "Chicken Shawarma Roll", "price": 160, "emoji": "🌯", "desc": "Street-style chicken shawarma"}, {"name": "Osmania Bun Maska", "price": 60, "emoji": "🥖", "desc": "Buttery osmania bun combo"}, {"name": "Loaded Fries", "price": 130, "emoji": "🍟", "desc": "Cheesy chili loaded fries"}, {"name": "Falooda", "price": 130, "emoji": "🥤", "desc": "Hyderabadi rose falooda"}]},
        "Seafood": {"name_prefix": "Hussain Sagar Catch", "emoji": "🦐", "menu": [{"name": "Apollo Fish", "price": 300, "emoji": "🐟", "desc": "Spicy Hyderabad-style fish starter"}, {"name": "Prawn Pepper Fry", "price": 340, "emoji": "🍤", "desc": "Prawns tossed in black pepper"}, {"name": "Crab Masala", "price": 390, "emoji": "🦀", "desc": "Fiery masala crab curry"}, {"name": "Lemon Mint Cooler", "price": 70, "emoji": "🥤", "desc": "Fresh lemon mint drink"}]},
        "Mughlai": {"name_prefix": "Nawab Khaas", "emoji": "🍖", "menu": [{"name": "Nalli Nihari", "price": 410, "emoji": "🍲", "desc": "Rich marrow nihari slow-cooked"}, {"name": "Chicken Reshmi Kebab", "price": 300, "emoji": "🍢", "desc": "Soft creamy reshmi kebabs"}, {"name": "Mutton Korma", "price": 380, "emoji": "🍖", "desc": "Royal Mughlai mutton korma"}, {"name": "Roomali Roti", "price": 45, "emoji": "🫓", "desc": "Thin hand tossed roti"}]},
        "Parsi": {"name_prefix": "Pearl Parsi Table", "emoji": "🏛️", "menu": [{"name": "Parsi Salli Chicken", "price": 320, "emoji": "🍗", "desc": "Parsi chicken with potato straws"}, {"name": "Dhansak Rice", "price": 290, "emoji": "🍛", "desc": "Hearty dhansak served with rice"}, {"name": "Berry Pulao", "price": 270, "emoji": "🍚", "desc": "Aromatic berry pulao"}, {"name": "Caramel Custard", "price": 110, "emoji": "🍮", "desc": "Classic caramel custard pudding"}]},
    },
    "Kolkata": {
        "South Indian": {"name_prefix": "Howrah Tiffin Hub", "emoji": "🥘", "menu": [{"name": "Paper Dosa", "price": 105, "emoji": "🫓", "desc": "Large crispy paper dosa"}, {"name": "Idli Sambar", "price": 80, "emoji": "🍚", "desc": "Steamed idli with hot sambar"}, {"name": "Vada", "price": 55, "emoji": "🍩", "desc": "Crunchy medu vada"}, {"name": "Filter Coffee", "price": 40, "emoji": "☕", "desc": "Fresh decoction coffee"}]},
        "Biryani": {"name_prefix": "Awadhi Kolkata Dum", "emoji": "🍛", "menu": [{"name": "Kolkata Chicken Biryani", "price": 260, "emoji": "🍗", "desc": "Biryani with potato and egg"}, {"name": "Paneer Aloo Biryani", "price": 215, "emoji": "🍛", "desc": "Paneer and aloo dum biryani"}, {"name": "Mushroom Saffron Biryani", "price": 205, "emoji": "🍛", "desc": "Mushroom biryani with saffron notes"}, {"name": "Borhani", "price": 75, "emoji": "🥛", "desc": "Spiced yogurt biryani drink"}]},
        "Fast Food": {"name_prefix": "Park Street Quick Bites", "emoji": "🍔", "menu": [{"name": "Kathi Roll", "price": 130, "emoji": "🌯", "desc": "Kolkata style egg-chicken kathi roll"}, {"name": "Fish Finger Burger", "price": 170, "emoji": "🍔", "desc": "Bengali fish patty burger"}, {"name": "Chilli Cheese Fries", "price": 140, "emoji": "🍟", "desc": "Fries with chilli cheese sauce"}, {"name": "Cold Coffee", "price": 95, "emoji": "🥤", "desc": "Iced coffee with cream"}]},
        "Seafood": {"name_prefix": "Hooghly Seafood Co.", "emoji": "🦐", "menu": [{"name": "Bhetki Fry", "price": 260, "emoji": "🐟", "desc": "Kolkata breadcrumb bhetki fry"}, {"name": "Chingri Malai Curry", "price": 340, "emoji": "🍤", "desc": "Prawn in coconut cream curry"}, {"name": "Crab Jhal", "price": 380, "emoji": "🦀", "desc": "Spicy Bengali crab jhal"}, {"name": "Aam Panna Cooler", "price": 70, "emoji": "🥤", "desc": "Tangy raw mango drink"}]},
        "Mughlai": {"name_prefix": "Nawab e Kolkata", "emoji": "🍖", "menu": [{"name": "Mutton Rezala", "price": 380, "emoji": "🍲", "desc": "Kolkata's creamy white rezala"}, {"name": "Chicken Chaap", "price": 290, "emoji": "🍗", "desc": "Rich aromatic chicken chaap"}, {"name": "Seekh Kebab", "price": 250, "emoji": "🍢", "desc": "Flame-grilled seekh kebabs"}, {"name": "Rumali Roti", "price": 45, "emoji": "🫓", "desc": "Soft roomali roti"}]},
        "Parsi": {"name_prefix": "Calcutta Parsi Pantry", "emoji": "🏛️", "menu": [{"name": "Parsi Dhansak", "price": 300, "emoji": "🥘", "desc": "Parsi lentil-meat comfort curry"}, {"name": "Salli Boti", "price": 320, "emoji": "🍖", "desc": "Spiced curry with potato straws"}, {"name": "Patra ni Machhi", "price": 350, "emoji": "🐟", "desc": "Fish steamed in leaf wrap"}, {"name": "Baked Rosogolla Custard", "price": 130, "emoji": "🍮", "desc": "Kolkata fusion Parsi dessert"}]},
    },
}


def _normalize_name(text):
    return " ".join(str(text).lower().split())


def _next_menu_id(restaurant, index):
    # Stable, unique-enough ID per restaurant menu item.
    return f"{restaurant['id']}_auto_{index}"


def _ensure_common_items_for_all_restaurants():
    common_tiffins = [
        ("Dosa", 70, "🫓", "Classic crispy dosa served with chutney and sambar"),
        ("Idli (2 pcs)", 45, "🍚", "Soft steamed idli served with chutney and sambar"),
        ("Puri (2 pcs)", 60, "🥞", "Puffed puri with potato masala"),
        ("Vada", 50, "🍩", "Crispy medu vada with coconut chutney"),
        ("Upma", 55, "🥣", "Comforting semolina upma with vegetables"),
        ("Pongal", 75, "🍲", "Ghee pongal with pepper and cashew"),
    ]
    common_veg_biryanis = [
        ("Paneer Veg Biryani", 190, "🍛", "Fragrant biryani with paneer and spices"),
        ("Mushroom Veg Biryani", 185, "🍛", "Aromatic biryani with mushroom masala"),
        ("Sweet Corn Veg Biryani", 175, "🍛", "Lightly spiced biryani with sweet corn"),
    ]

    for city in CITIES.values():
        for restaurant in city.get("restaurants", []):
            menu = restaurant.get("menu", [])
            existing_names = {_normalize_name(item.get("name", "")) for item in menu}
            next_index = len(menu) + 1

            for name, price, emoji, desc in common_tiffins + common_veg_biryanis:
                if _normalize_name(name) in existing_names:
                    continue
                menu.append({
                    "id": _next_menu_id(restaurant, next_index),
                    "name": name,
                    "price": price,
                    "emoji": emoji,
                    "desc": desc,
                })
                existing_names.add(_normalize_name(name))
                next_index += 1

            # Make sure Biryani filter can match via cuisine text too.
            cuisine_text = str(restaurant.get("cuisine", ""))
            if "biryani" not in cuisine_text.lower():
                restaurant["cuisine"] = (cuisine_text + " / Biryani").strip(" /")


for _city_name, _templates in CITY_CATEGORY_TEMPLATES.items():
    _ensure_city_category_coverage(
        _city_name,
        _city_name[:3].lower(),
        _templates,
        min_per_category=4,
        min_total=24,
    )
_ensure_common_items_for_all_restaurants()
