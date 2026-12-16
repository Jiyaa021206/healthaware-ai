"""Curated educational content for HealthAware AI Version 2.0.
Nutrition values are approximate estimates per stated serving; values vary by recipe,
brand, cooking method and ingredient proportions. Not a personalised diet plan.
"""

HEALTH_TOPICS = {
    "Hand hygiene": {
        "emoji": "🧼",
        "heading": "Clean hands help reduce the spread of germs",
        "intro": "Hand hygiene means cleaning hands with soap and water or an appropriate hand rub. It is one of the simplest ways to reduce the spread of many infections.",
        "why": "Hands touch shared surfaces, food and our faces throughout the day. Cleaning them at important moments helps interrupt the movement of germs between people, objects and food.",
        "points": [
            "Wash before preparing food, before eating, after using the toilet, after coughing or sneezing, and when hands are visibly dirty.",
            "Wet hands, apply soap, rub palms, backs of hands, between fingers, thumbs and around nails, then rinse and dry with a clean method.",
            "When soap and water are unavailable, an appropriate alcohol-based hand rub can be useful; follow its label and local public-health guidance.",
            "Help children learn handwashing through reminders, demonstrations and easy access to soap and water."
        ],
        "remember": "Clean hands at key moments, and make the habit easy to repeat."
    },
    "Sleep and rest": {
        "emoji": "🌙",
        "heading": "Sleep supports everyday wellbeing",
        "intro": "Sleep is a recurring period of rest that supports the brain and body. Sleep needs vary with age and individual circumstances.",
        "why": "Good-quality sleep supports learning, memory, attention, mood and general physical wellbeing. Poor sleep over time can make everyday activities harder.",
        "points": [
            "Try to keep a regular sleep and wake schedule when practical.",
            "Make the sleeping space comfortable, quiet and suitably dark.",
            "A calming bedtime routine and reducing stimulating activities near bedtime may help some people.",
            "Seek professional advice if sleep difficulties persist, are severe or affect daily life."
        ],
        "remember": "Healthy sleep involves both adequate duration and good quality; needs are not identical for everyone."
    },
    "Physical activity": {
        "emoji": "🏃",
        "heading": "Move in ways that work for you",
        "intro": "Physical activity is any bodily movement that uses energy, including walking, cycling, dancing, active play, household tasks and sport.",
        "why": "Regular movement can support heart and bone health, strength, balance, mood and general wellbeing. Reducing long uninterrupted periods of sitting can also be helpful.",
        "points": [
            "Choose activities you enjoy and that fit your abilities, access and surroundings.",
            "Start at a comfortable level and increase duration or intensity gradually.",
            "Break up long periods of sitting with standing or movement when practical.",
            "People with health conditions, pregnancy-related concerns or activity limitations can ask a healthcare professional about suitable options."
        ],
        "remember": "Some movement is generally better than none. Choose safe, enjoyable activities and build consistency."
    },
    "Vaccination awareness": {
        "emoji": "💉",
        "heading": "Vaccines help protect individuals and communities",
        "intro": "Vaccination trains the immune system to recognise particular germs. It can reduce the risk of certain infections and their serious outcomes.",
        "why": "When recommended vaccines are widely taken, they can help protect individuals and reduce the spread of some vaccine-preventable diseases in communities.",
        "points": [
            "Follow the vaccination schedule recommended by official health authorities in your location.",
            "Keep vaccination records and ask a qualified healthcare worker if you are unsure what is due.",
            "Recommendations can vary by age, health status, location and current public-health guidance.",
            "Use trusted public-health sources rather than social-media rumours."
        ],
        "remember": "For personal vaccine questions, consult an authorised healthcare worker or official immunisation service."
    },
    "Food safety": {
        "emoji": "🥗",
        "heading": "Safe food handling matters",
        "intro": "Food safety includes the practices used to keep food clean, prevent contamination, cook it properly and store it safely.",
        "why": "Food can carry harmful germs or contaminants. Careful handling helps lower the risk of foodborne illness at home and when eating outside.",
        "points": [
            "Wash hands and keep food-preparation surfaces, utensils and reusable cloths clean.",
            "Keep raw foods separate from cooked and ready-to-eat foods to reduce cross-contamination.",
            "Cook foods thoroughly and follow reliable food-temperature guidance.",
            "Store perishable foods promptly and follow storage instructions and date labels."
        ],
        "remember": "Clean, separate, cook and chill are useful food-safety principles."
    },
    "Hydration": {
        "emoji": "💧",
        "heading": "Water is important for normal body functions",
        "intro": "Hydration refers to having enough fluid for the body to function. Water is a common and useful drink choice.",
        "why": "Water supports processes such as temperature regulation, digestion and circulation. Fluid needs differ with weather, activity, age and health.",
        "points": [
            "Keep water accessible and drink regularly, especially in hot weather or during activity.",
            "Thirst can be a useful cue, but needs vary and may change with illness or exercise.",
            "Choose safe drinking water and use clean containers.",
            "People given medical fluid restrictions should follow their healthcare professional's advice."
        ],
        "remember": "There is no single fluid target suitable for everyone; consider context and professional advice."
    },
    "Oral health": {
        "emoji": "🦷",
        "heading": "Daily oral care supports healthy teeth and gums",
        "intro": "Oral health includes the health of teeth, gums, tongue and the tissues of the mouth.",
        "why": "Oral health affects comfort, eating, speaking and quality of life. Regular care can help prevent tooth decay and gum problems.",
        "points": [
            "Brush teeth regularly with fluoride toothpaste, following advice from dental and public-health authorities.",
            "Clean between teeth using suitable floss or interdental tools if appropriate.",
            "Limit frequent sugary snacks and drinks, and choose water often.",
            "Arrange dental check-ups according to local advice and seek dental care for persistent pain, swelling or bleeding."
        ],
        "remember": "Consistent brushing, sensible food choices and appropriate dental care all contribute to oral health."
    }
}

# Values are approximate per serving. Calories (kcal), protein/carbs/fat (g), vitamins are indicative.
NUTRITION_FOODS = [
    {"name":"Idli","meal":"Breakfast","serving":"2 medium (about 100 g)","calories":130,"protein":4.0,"carbs":27.0,"fat":0.5,"vitamins":"B-group (small amounts)","emoji":"🍚"},
    {"name":"Plain dosa","meal":"Breakfast","serving":"1 medium (about 90 g)","calories":168,"protein":4.0,"carbs":28.0,"fat":4.0,"vitamins":"B-group (small amounts)","emoji":"🥞"},
    {"name":"Vegetable upma","meal":"Breakfast","serving":"1 cup (about 180 g)","calories":220,"protein":6.0,"carbs":36.0,"fat":6.0,"vitamins":"A, C (varies with vegetables)","emoji":"🥣"},
    {"name":"Poha with peas","meal":"Breakfast","serving":"1 cup (about 180 g)","calories":230,"protein":6.0,"carbs":40.0,"fat":5.0,"vitamins":"A, C, B-group","emoji":"🍲"},
    {"name":"Vegetable oats","meal":"Breakfast","serving":"1 bowl (about 200 g)","calories":190,"protein":7.0,"carbs":31.0,"fat":4.0,"vitamins":"B1, folate; A if vegetables added","emoji":"🥣"},
    {"name":"Besan chilla","meal":"Breakfast","serving":"2 small (about 120 g)","calories":210,"protein":10.0,"carbs":25.0,"fat":8.0,"vitamins":"B6, folate","emoji":"🫓"},
    {"name":"Moong dal chilla","meal":"Breakfast","serving":"2 small (about 120 g)","calories":190,"protein":12.0,"carbs":26.0,"fat":4.0,"vitamins":"Folate, B-group","emoji":"🫓"},
    {"name":"Vegetable sandwich","meal":"Breakfast","serving":"1 sandwich (about 150 g)","calories":250,"protein":9.0,"carbs":38.0,"fat":7.0,"vitamins":"A, C (vegetable-dependent)","emoji":"🥪"},
    {"name":"Boiled eggs","meal":"Breakfast","serving":"2 large eggs (about 100 g)","calories":155,"protein":13.0,"carbs":1.0,"fat":11.0,"vitamins":"B12, D, A","emoji":"🥚"},
    {"name":"Plain curd","meal":"Breakfast","serving":"1 bowl (150 g)","calories":95,"protein":5.0,"carbs":7.0,"fat":5.0,"vitamins":"B12, B2","emoji":"🥛"},
    {"name":"Banana","meal":"Breakfast","serving":"1 medium (about 118 g)","calories":105,"protein":1.3,"carbs":27.0,"fat":0.4,"vitamins":"B6, C","emoji":"🍌"},
    {"name":"Sprouted moong salad","meal":"Breakfast","serving":"1 cup (about 100 g)","calories":100,"protein":7.0,"carbs":18.0,"fat":1.0,"vitamins":"C, folate","emoji":"🥗"},
    {"name":"Chapati","meal":"Lunch","serving":"2 medium (about 60 g flour total)","calories":220,"protein":7.0,"carbs":44.0,"fat":2.0,"vitamins":"B-group, E (whole wheat)","emoji":"🫓"},
    {"name":"Cooked brown rice","meal":"Lunch","serving":"1 cup (about 195 g)","calories":216,"protein":5.0,"carbs":45.0,"fat":1.8,"vitamins":"B1, B3, B6","emoji":"🍚"},
    {"name":"Cooked white rice","meal":"Lunch","serving":"1 cup (about 158 g)","calories":205,"protein":4.3,"carbs":45.0,"fat":0.4,"vitamins":"Small amounts of B-group","emoji":"🍚"},
    {"name":"Dal (cooked lentils)","meal":"Lunch","serving":"1 cup (about 200 g)","calories":230,"protein":18.0,"carbs":40.0,"fat":1.0,"vitamins":"Folate, B1","emoji":"🍛"},
    {"name":"Rajma curry","meal":"Lunch","serving":"1 cup (about 180 g)","calories":220,"protein":13.0,"carbs":35.0,"fat":4.0,"vitamins":"Folate, B1","emoji":"🫘"},
    {"name":"Chole","meal":"Lunch","serving":"1 cup (about 180 g)","calories":270,"protein":13.0,"carbs":40.0,"fat":7.0,"vitamins":"Folate, B6","emoji":"🍲"},
    {"name":"Palak paneer","meal":"Lunch","serving":"1 cup (about 180 g)","calories":280,"protein":14.0,"carbs":12.0,"fat":19.0,"vitamins":"A, K, folate","emoji":"🥬"},
    {"name":"Mixed vegetable sabzi","meal":"Lunch","serving":"1 cup (about 150 g)","calories":130,"protein":4.0,"carbs":18.0,"fat":5.0,"vitamins":"A, C, K (varies)","emoji":"🥕"},
    {"name":"Grilled chicken breast","meal":"Lunch","serving":"100 g cooked","calories":165,"protein":31.0,"carbs":0.0,"fat":3.6,"vitamins":"B3, B6, B12","emoji":"🍗"},
    {"name":"Grilled fish","meal":"Lunch","serving":"100 g cooked","calories":170,"protein":24.0,"carbs":0.0,"fat":7.0,"vitamins":"D, B12 (species-dependent)","emoji":"🐟"},
    {"name":"Vegetable khichdi","meal":"Lunch","serving":"1 bowl (about 250 g)","calories":250,"protein":9.0,"carbs":43.0,"fat":5.0,"vitamins":"A, folate (vegetable-dependent)","emoji":"🍲"},
    {"name":"Cucumber raita","meal":"Lunch","serving":"1 small bowl (150 g)","calories":90,"protein":5.0,"carbs":8.0,"fat":4.0,"vitamins":"K (cucumber), B12 (curd)","emoji":"🥒"},
    {"name":"Paneer bhurji","meal":"Lunch","serving":"1 cup (about 150 g)","calories":300,"protein":18.0,"carbs":8.0,"fat":22.0,"vitamins":"A, B12 (varies)","emoji":"🧀"},
    {"name":"Apple","meal":"Snacks","serving":"1 medium (about 182 g)","calories":95,"protein":0.5,"carbs":25.0,"fat":0.3,"vitamins":"C (small amount)","emoji":"🍎"},
    {"name":"Orange","meal":"Snacks","serving":"1 medium (about 131 g)","calories":62,"protein":1.2,"carbs":15.4,"fat":0.2,"vitamins":"C, folate","emoji":"🍊"},
    {"name":"Guava","meal":"Snacks","serving":"1 medium (about 100 g)","calories":68,"protein":2.6,"carbs":14.3,"fat":1.0,"vitamins":"C, A","emoji":"🍈"},
    {"name":"Papaya","meal":"Snacks","serving":"1 cup cubes (about 140 g)","calories":55,"protein":0.9,"carbs":14.0,"fat":0.2,"vitamins":"C, A, folate","emoji":"🍈"},
    {"name":"Roasted chana","meal":"Snacks","serving":"30 g handful","calories":120,"protein":6.0,"carbs":18.0,"fat":2.0,"vitamins":"Folate, B6","emoji":"🫘"},
    {"name":"Almonds","meal":"Snacks","serving":"23 almonds (about 28 g)","calories":164,"protein":6.0,"carbs":6.0,"fat":14.0,"vitamins":"E, B2","emoji":"🌰"},
    {"name":"Peanuts","meal":"Snacks","serving":"28 g handful","calories":160,"protein":7.0,"carbs":6.0,"fat":14.0,"vitamins":"E, B3, folate","emoji":"🥜"},
    {"name":"Buttermilk","meal":"Snacks","serving":"1 glass (250 ml)","calories":60,"protein":3.0,"carbs":5.0,"fat":2.5,"vitamins":"B12, B2","emoji":"🥛"},
    {"name":"Plain popcorn","meal":"Snacks","serving":"3 cups air-popped (about 24 g)","calories":93,"protein":3.0,"carbs":19.0,"fat":1.1,"vitamins":"B-group (small amounts)","emoji":"🍿"},
    {"name":"Carrot sticks","meal":"Snacks","serving":"1 cup (about 120 g)","calories":50,"protein":1.1,"carbs":12.0,"fat":0.3,"vitamins":"A, K","emoji":"🥕"},
    {"name":"Boiled sweet corn","meal":"Snacks","serving":"1 cup kernels (about 150 g)","calories":145,"protein":5.0,"carbs":31.0,"fat":2.0,"vitamins":"B1, folate","emoji":"🌽"},
    {"name":"Plain yogurt","meal":"Snacks","serving":"1 cup (170 g)","calories":100,"protein":9.0,"carbs":12.0,"fat":2.5,"vitamins":"B12, B2","emoji":"🥣"},
    {"name":"Dates","meal":"Snacks","serving":"2 dates (about 48 g)","calories":133,"protein":1.0,"carbs":36.0,"fat":0.1,"vitamins":"B6 (small amount)","emoji":"🌴"},
    {"name":"Vegetable soup","meal":"Dinner","serving":"1 bowl (about 250 ml)","calories":100,"protein":3.0,"carbs":16.0,"fat":3.0,"vitamins":"A, C (vegetable-dependent)","emoji":"🍵"},
    {"name":"Moong dal","meal":"Dinner","serving":"1 cup cooked (about 200 g)","calories":210,"protein":14.0,"carbs":38.0,"fat":1.0,"vitamins":"Folate, B1","emoji":"🍛"},
    {"name":"Millet roti","meal":"Dinner","serving":"2 small (about 80 g)","calories":230,"protein":6.0,"carbs":45.0,"fat":3.0,"vitamins":"B-group, minerals vary","emoji":"🫓"},
    {"name":"Vegetable pulao","meal":"Dinner","serving":"1 cup (about 200 g)","calories":260,"protein":6.0,"carbs":44.0,"fat":7.0,"vitamins":"A, C (vegetable-dependent)","emoji":"🍚"},
    {"name":"Tofu stir-fry","meal":"Dinner","serving":"1 cup (about 180 g)","calories":190,"protein":16.0,"carbs":10.0,"fat":10.0,"vitamins":"B1; calcium varies by tofu","emoji":"🍱"},
    {"name":"Grilled paneer","meal":"Dinner","serving":"100 g","calories":265,"protein":18.0,"carbs":4.0,"fat":20.0,"vitamins":"B12, A (varies)","emoji":"🧀"},
    {"name":"Egg curry","meal":"Dinner","serving":"2 eggs with gravy (about 220 g)","calories":260,"protein":15.0,"carbs":10.0,"fat":17.0,"vitamins":"B12, D, A","emoji":"🍳"},
    {"name":"Fish curry","meal":"Dinner","serving":"1 serving (about 180 g)","calories":230,"protein":23.0,"carbs":8.0,"fat":11.0,"vitamins":"B12, D (fish-dependent)","emoji":"🐟"},
    {"name":"Chicken vegetable stew","meal":"Dinner","serving":"1 bowl (about 250 g)","calories":240,"protein":25.0,"carbs":12.0,"fat":9.0,"vitamins":"B3, B6; A if vegetables added","emoji":"🍲"},
    {"name":"Lauki (bottle gourd) sabzi","meal":"Dinner","serving":"1 cup (about 150 g)","calories":85,"protein":2.0,"carbs":10.0,"fat":4.0,"vitamins":"C (small amount)","emoji":"🥒"},
    {"name":"Bhindi (okra) sabzi","meal":"Dinner","serving":"1 cup (about 150 g)","calories":120,"protein":3.0,"carbs":15.0,"fat":6.0,"vitamins":"C, K, folate","emoji":"🥬"},
    {"name":"Mixed dal","meal":"Dinner","serving":"1 cup (about 200 g)","calories":225,"protein":15.0,"carbs":36.0,"fat":3.0,"vitamins":"Folate, B1","emoji":"🍛"},
    {"name":"Vegetable salad","meal":"Dinner","serving":"1 bowl (about 150 g)","calories":70,"protein":2.0,"carbs":14.0,"fat":1.0,"vitamins":"A, C, K (varies)","emoji":"🥗"},
    {"name":"Sweet potato, baked","meal":"Dinner","serving":"1 medium (about 130 g)","calories":112,"protein":2.0,"carbs":26.0,"fat":0.1,"vitamins":"A, C, B6","emoji":"🍠"},
]

MYTHS = [
("All bacteria are harmful.","Many bacteria are harmless or helpful.","The body and environment contain many microorganisms. Some bacteria play useful roles, while others can cause illness. Hygiene and food safety remain important.","🦠"),
("Antibiotics cure the common cold.","Antibiotics act against bacteria, not viruses.","The common cold is usually caused by viruses. Unnecessary antibiotic use contributes to antimicrobial resistance. Use antibiotics only when prescribed by an authorised professional.","💊"),
("Food is safe if it smells normal.","Smell alone cannot reliably show whether food is safe.","Some harmful germs do not change food's smell, taste or appearance. Follow safe storage, cooking and date-label guidance.","🍲"),
("Everyone needs exactly eight glasses of water daily.","Fluid needs vary between people and situations.","Needs can change with age, activity, climate, health and other factors. Follow professional advice if you have a fluid restriction.","💧"),
("Skipping meals is always healthy.","Skipping meals is not a universal health strategy.","People have different nutritional needs and routines. Extreme restriction is not a safe universal approach; seek qualified advice for personal concerns.","🍽️"),
("Vaccines cause the disease they are designed to prevent.","Vaccines train the immune system; effects differ by vaccine.","Vaccines are designed to help the immune system recognise specific infections. Ask an authorised healthcare worker about expected effects and personal concerns.","💉"),
("More exercise is always better, regardless of pain.","Activity should be appropriate and safe for the individual.","Movement supports wellbeing, but intensity and type should fit ability and health. Persistent pain or concerning symptoms warrant professional advice.","🏃"),
("You can catch a cold simply by going outside with wet hair.","Colds are caused by viruses.","Respiratory viruses spread through routes such as infectious droplets, aerosols and contaminated hands or surfaces. Weather alone does not create a cold virus.","🤧"),
("All fats are bad for health.","The type and amount of fat matter.","Unsaturated fats from foods such as nuts, seeds and some oils can be part of a balanced eating pattern. Limit frequent excess of trans and saturated fats in line with guidance.","🥑"),
("Natural products are always safe.","Natural does not automatically mean safe.","Plants and supplements can have side effects or interact with medicines. Ask a qualified professional before using products for health purposes.","🌿"),
("Brushing harder makes teeth cleaner.","Gentle, thorough brushing is preferable.","Aggressive brushing can irritate gums or wear tooth surfaces. Use a suitable brush and follow dental professional guidance.","🪥"),
("You should share antibiotics with family if symptoms look similar.","Medicines should not be shared.","The right treatment depends on the person and condition. Sharing antibiotics can be unsafe and contribute to resistance.","💊"),
("Only children need vaccines.","Vaccination recommendations can apply across life stages.","Schedules depend on age, health, occupation, travel and local guidance. Ask a healthcare worker about recommendations relevant to you.","👨‍👩‍👧"),
("A tan is a sign of healthy skin.","A tan is a response to ultraviolet exposure.","UV exposure can damage skin. Use sun protection appropriate to conditions and follow local public-health advice.","☀️"),
("You can replace sleep with caffeine.","Caffeine does not replace sleep.","Caffeine may temporarily increase alertness, but it does not provide the restorative functions of sleep. A regular sleep routine matters.","☕"),
("All carbohydrates are unhealthy.","Carbohydrate foods differ in quality and nutrient content.","Whole grains, fruits, vegetables and pulses provide carbohydrates along with fibre and other nutrients. Overall dietary pattern matters.","🌾"),
("Hand sanitiser works well on visibly dirty hands in every situation.","Soap and water are preferred when hands are visibly dirty.","An appropriate hand rub can be useful in some situations, but follow public-health guidance and product instructions.","🧼"),
("A person who looks healthy cannot spread infection.","Some infections can spread before symptoms or without obvious symptoms.","Transmission varies by infection. Hand hygiene, vaccination where recommended and other public-health measures can help reduce spread.","🫂"),
("Detox drinks remove all toxins from the body.","The body has its own systems for processing and eliminating waste.","The liver, kidneys, lungs and digestive system perform essential functions. Claims that a drink can detoxify the body are often unsupported.","🍋"),
("Dental problems affect only the mouth.","Oral health is part of overall health and wellbeing.","Oral conditions can affect comfort, eating and quality of life. Seek dental care for persistent pain, swelling or bleeding.","🦷")
]

DAILY_TIPS = [
("Make handwashing a habit","Wash with soap and clean water at key moments, including before eating and after using the toilet.","🧼"),
("Make room for movement","Choose a comfortable activity you enjoy and build it into your routine when possible.","🏃"),
("Protect your sleep routine","Try consistent sleep and wake times and make your sleeping space comfortable.","🌙"),
("Choose food variety","Include a range of food groups across meals, based on availability and personal needs.","🥗"),
("Check information before sharing","Use official public-health sources and qualified professionals rather than relying on forwarded messages.","🔎"),
("Keep vaccinations in view","Check official local guidance or ask a healthcare worker whether any vaccinations are due.","💉"),
("Care for your teeth","Brush regularly with fluoride toothpaste and follow advice from a dental professional.","🦷"),
("Keep drinking water accessible","Drink regularly, especially in hot weather or during activity; follow any medical fluid advice.","💧"),
("Keep food preparation clean","Wash hands and clean utensils and surfaces before preparing food.","🍽️"),
("Separate raw and ready-to-eat foods","Use separate utensils or preparation areas to reduce cross-contamination.","🥕"),
("Take a screen break","Pause long periods of sitting or screen use with a comfortable change of activity.","🧍"),
("Spend time outdoors safely","Enjoy outdoor activity while considering heat, air quality and sun protection.","🌳"),
("Make time to connect","Positive social connection can support emotional wellbeing; reach out to someone you trust.","🤝"),
("Read food labels when useful","Compare ingredients and nutrition information to make informed choices.","🏷️"),
("Keep personal items personal","Avoid sharing items such as toothbrushes, towels or drink bottles where this could spread germs.","🪥"),
("Practise cough etiquette","Cover coughs and sneezes with a tissue or elbow and clean your hands afterwards.","🤧"),
("Plan a simple balanced plate","Include a variety of food groups in ways that fit your culture, access and needs.","🍛"),
("Notice how you feel","Pay attention to changes in wellbeing and seek professional advice for persistent concerns.","💚"),
("Use medicines responsibly","Follow the label and a qualified professional's instructions; do not share prescription medicines.","💊"),
("Make healthy habits realistic","Small, repeatable steps are often easier to maintain than extreme changes.","🌱")
]

FAQ_KNOWLEDGE = [
{"question":"Why is handwashing important?","topic":"Hand hygiene","answer":"Washing hands with soap and clean water at key moments helps remove dirt and germs and can reduce the spread of infections. Wash before eating or preparing food and after using the toilet."},
{"question":"How should I wash my hands?","topic":"Hand hygiene","answer":"Wet hands, apply soap, rub palms, backs, between fingers, thumbs and around nails, rinse and dry with a clean method. Follow current public-health guidance for the recommended duration."},
{"question":"Why is sleep important?","topic":"Sleep and rest","answer":"Sleep supports memory, learning, mood, attention and physical wellbeing. A regular routine and comfortable sleep environment may help."},
{"question":"How can I improve my sleep routine?","topic":"Sleep and rest","answer":"Try consistent sleep and wake times, a comfortable room and a calming bedtime routine. Seek professional advice if sleep problems persist or affect daily life."},
{"question":"Why is physical activity important?","topic":"Physical activity","answer":"Regular physical activity can support cardiovascular health, muscle and bone health, mood and general wellbeing. Choose safe activities that suit your abilities."},
{"question":"What is a balanced diet?","topic":"Nutrition","answer":"A balanced eating pattern includes a suitable variety of vegetables, fruits, grains, protein sources and other foods according to individual needs, culture and availability."},
{"question":"How much water should I drink?","topic":"Hydration","answer":"Fluid needs vary with age, activity, climate, pregnancy, illness and other factors. Drink regularly and follow professional advice if you have a medical fluid restriction."},
{"question":"Why are vaccines important?","topic":"Vaccination awareness","answer":"Vaccines help the immune system recognise specific infections and can reduce the risk of serious disease. Follow official local guidance and ask a healthcare worker about personal questions."},
{"question":"How can I prevent food poisoning?","topic":"Food safety","answer":"Keep hands and surfaces clean, separate raw and ready-to-eat foods, cook food thoroughly and store perishable food safely."},
{"question":"Do antibiotics cure the common cold?","topic":"Medicine awareness","answer":"No. The common cold is caused by viruses, while antibiotics act against bacteria. Do not take antibiotics unless prescribed by an authorised healthcare professional."},
{"question":"Why is oral hygiene important?","topic":"Oral health","answer":"Oral care helps prevent tooth decay and gum problems and supports comfort, eating and speaking. Brush with fluoride toothpaste and seek dental advice when needed."},
{"question":"What is hydration?","topic":"Hydration","answer":"Hydration means having enough fluid for normal body functions. Needs differ with weather, activity, age and health, so there is no single target for everyone."},
{"question":"How can I keep food safe?","topic":"Food safety","answer":"Clean hands and surfaces, separate raw foods from ready-to-eat foods, cook thoroughly and store perishable foods safely."},
{"question":"What is vaccination?","topic":"Vaccination awareness","answer":"Vaccination helps the immune system recognise a particular infection. Recommendations depend on official guidance and individual circumstances."},
{"question":"Can I exercise if I have health limitations?","topic":"Physical activity","answer":"Activity should fit your abilities and health circumstances. Ask a qualified healthcare professional about suitable options if you have limitations or concerns."},
{"question":"Are all fats unhealthy?","topic":"Nutrition","answer":"No. Different fats have different effects. Unsaturated fats from foods such as nuts, seeds and some oils can be part of a balanced eating pattern."},
{"question":"Does a normal smell prove food is safe?","topic":"Food safety","answer":"No. Some harmful germs do not change food's smell, taste or appearance. Follow safe cooking, storage and date-label guidance."},
{"question":"Why should antibiotics not be shared?","topic":"Medicine awareness","answer":"The appropriate medicine depends on the person and condition. Sharing antibiotics can be unsafe and contribute to antimicrobial resistance."},
{"question":"What can support oral health?","topic":"Oral health","answer":"Regular brushing with fluoride toothpaste, cleaning between teeth where appropriate, limiting frequent sugary foods and drinks, and dental care can support oral health."}
]

# Eight sets, ten MCQs each. Questions are educational and do not assess personal health.
QUIZ_SETS = [
("Set 1 — Everyday Hygiene", [
("Which practice helps reduce the spread of germs?",["Regular handwashing","Sharing towels","Touching food with dirty hands","Ignoring cleanliness"],0,"Handwashing at key moments helps remove germs."),
("When is handwashing especially important?",["Before preparing food","Only once a week","Only after exercise","Never after toilet use"],0,"Wash before food preparation and after using the toilet."),
("What should you use to wash visibly dirty hands?",["Soap and clean water","Perfume","Cooking oil","Dry tissue only"],0,"Soap and water are preferred when hands are visibly dirty."),
("Which area should be included when washing hands?",["Between fingers","Only fingertips","Only palms","No area"],0,"Clean palms, backs, between fingers, thumbs and around nails."),
("What is a useful cough practice?",["Cover coughs with tissue or elbow","Cough into open hands","Cough toward others","Share used tissues"],0,"Cover coughs and sneezes, then clean hands."),
("Which item is personal and should not usually be shared?",["Toothbrush","Dining table","Door handle","Public bench"],0,"Sharing toothbrushes can transfer germs."),
("What helps prevent food cross-contamination?",["Separate raw and ready-to-eat foods","Use one board for everything without cleaning","Store raw meat over cooked food","Skip handwashing"],0,"Separation reduces transfer of germs."),
("What is a good food-preparation habit?",["Clean surfaces and utensils","Use dirty cloths","Ignore hand hygiene","Taste raw ingredients to test safety"],0,"Clean hands, surfaces and utensils help keep food safe."),
("What should you do after using the toilet?",["Wash hands with soap and water","Wipe hands on clothes","Prepare food immediately","Do nothing"],0,"Handwashing after toilet use is an important hygiene moment."),
("What is the goal of hygiene habits?",["Reduce spread of germs","Guarantee no illness ever","Replace vaccination","Replace all healthcare"],0,"Hygiene can reduce risk but cannot prevent every illness.")
]),
("Set 2 — Sleep and Wellbeing", [
("Sleep supports which function?",["Memory and learning","Removing the need for water","Preventing every disease","Replacing meals"],0,"Sleep supports memory, learning, mood and attention."),
("Which habit may support a regular sleep routine?",["Consistent sleep and wake times","Changing bedtime every hour","Late caffeine for everyone","No wind-down time"],0,"A regular schedule may support sleep."),
("Which environment may help sleep?",["Comfortable and quiet","Very noisy","Uncomfortably bright","Extremely hot"],0,"A comfortable, quiet environment may help."),
("Does everyone need exactly the same amount of sleep?",["No, needs vary","Yes, always","Only adults sleep","Sleep needs never change"],0,"Sleep needs vary by age and individual circumstances."),
("What should someone do about persistent sleep problems?",["Seek professional advice","Ignore all problems","Take another person's medicine","Stop sleeping"],0,"Persistent or disruptive sleep difficulties deserve professional advice."),
("Can caffeine fully replace sleep?",["No","Yes, always","Only on weekdays","It replaces deep sleep"],0,"Caffeine may affect alertness but does not replace sleep."),
("Which can be part of a calming bedtime routine?",["Quiet reading","Intense activity immediately before bed for everyone","Bright flashing lights","Irregular schedule"],0,"A calming routine may help some people prepare for sleep."),
("Sleep can support which aspect of wellbeing?",["Mood","Only hair colour","No body function","Only height"],0,"Sleep supports mood and general wellbeing."),
("What is sleep quality?",["How restful and uninterrupted sleep is","Only time spent in bed","Number of pillows","Room decoration"],0,"Sleep involves both duration and quality."),
("If sleep advice does not help persistent problems, what is sensible?",["Talk with a qualified professional","Use unprescribed medication","Ignore symptoms forever","Copy a stranger's routine"],0,"A professional can help assess ongoing sleep concerns.")
]),
("Set 3 — Nutrition Basics", [
("A varied eating pattern can help provide:",["Different nutrients","Only one nutrient","No energy","Guaranteed disease prevention"],0,"Different food groups provide different nutrients."),
("Which is a protein-rich food?",["Lentils","Table sugar","Plain water","Cooking salt"],0,"Lentils are a source of plant protein."),
("Which food group commonly provides fibre?",["Whole grains and pulses","Sugary drinks","Table salt","Cooking oil"],0,"Whole grains and pulses can provide dietary fibre."),
("Are all fats unhealthy?",["No, types of fat differ","Yes, all fats are identical","Only plant fats exist","Fat has no energy"],0,"The type and amount of fat matter."),
("What is a balanced eating pattern?",["A suitable variety of foods","Only one food every day","No vegetables ever","A strict diet for everyone"],0,"A balanced pattern varies by individual needs and context."),
("Which is a fruit?",["Guava","Paneer","Dal","Chapati"],0,"Guava is a fruit and provides vitamin C."),
("Why read food labels?",["To understand ingredients and nutrition information","To diagnose disease","To determine exact personal needs","To replace all food choices"],0,"Labels can support informed choices."),
("Which is a pulse?",["Chickpea","Apple","Milk","Cucumber"],0,"Chickpeas are pulses and provide protein and fibre."),
("Does one food determine overall health?",["No, the overall pattern matters","Yes, always","Only one vitamin matters","Food has no role"],0,"Overall dietary patterns matter more than a single food."),
("Who can help with individual dietary needs?",["Registered dietitian or qualified healthcare professional","Random social media account","Unverified advertisement","A stranger"],0,"Qualified professionals can provide individual guidance.")
]),
("Set 4 — Hydration and Food Safety", [
("Water supports:",["Normal body functions","Replacing all nutrients","Curing every illness","Removing need for food"],0,"Water supports normal body functions."),
("Fluid needs can vary with:",["Weather and activity","Only shoe size","Hair length","Favourite colour"],0,"Climate, activity, age and health can affect fluid needs."),
("What should people with prescribed fluid restrictions do?",["Follow their healthcare professional's advice","Ignore it","Follow a generic internet target","Stop all fluids"],0,"Fluid restrictions require individual professional guidance."),
("Which food safety principle reduces cross-contamination?",["Separate raw and ready-to-eat foods","Mix raw and cooked foods","Use unwashed utensils","Store food uncovered anywhere"],0,"Separation reduces transfer of harmful germs."),
("Can smell alone prove food is safe?",["No","Yes, always","Only for dairy","Only for vegetables"],0,"Some harmful germs do not change smell or appearance."),
("What should be done with perishable foods?",["Store promptly and safely","Leave out indefinitely","Store in direct sun","Ignore instructions"],0,"Safe storage reduces foodborne risks."),
("Which is a safe food habit?",["Cook foods thoroughly","Eat raw poultry","Use dirty water","Ignore expiry information"],0,"Thorough cooking and safe handling reduce risk."),
("What does clean, separate, cook and chill describe?",["Food safety principles","Exercise goals","Sleep stages","Dental procedures"],0,"These are useful food-safety principles."),
("What is a safe drinking water habit?",["Use clean water and containers","Share unclean bottles","Drink from unsafe sources","Ignore water quality"],0,"Safe water and clean containers support hygiene."),
("Should everyone follow the exact same water target?",["No, needs vary","Yes, regardless of health","Only athletes need water","Water needs never change"],0,"Fluid needs differ among people and situations.")
]),
("Set 5 — Physical Activity", [
("Physical activity includes:",["Walking and dancing","Only competitive sport","Only gym workouts","Only running"],0,"Many everyday movements count as physical activity."),
("Regular movement can support:",["Heart health and strength","Guaranteed immunity to all disease","Replacing sleep","Eliminating need for food"],0,"Activity can support cardiovascular health and strength."),
("How should a beginner approach activity?",["Start comfortably and build gradually","Begin at maximum intensity","Ignore pain","Copy an athlete exactly"],0,"Gradual progression can help make activity more manageable."),
("What can help reduce long sitting periods?",["Short movement breaks","Sitting without breaks","Avoiding all movement","Sleeping at a desk"],0,"Breaking up long sitting periods can be useful."),
("Which is an example of activity?",["Cycling","Watching television","Reading while seated","Sleeping"],0,"Cycling is physical activity."),
("Should activity suit a person's abilities?",["Yes","No","Only for children","Only for athletes"],0,"Activity should be appropriate to individual abilities and health."),
("What if a person has activity limitations?",["Ask a healthcare professional about suitable options","Ignore limitations","Exercise through severe symptoms","Follow random advice"],0,"A professional can help identify suitable options."),
("Is some movement generally better than none?",["Yes, when safe and appropriate","No, never","Only in competitions","Only with equipment"],0,"Small, suitable amounts of movement can be beneficial."),
("Which is an everyday movement opportunity?",["Taking a comfortable walk","Staying seated all day","Avoiding stairs always","Skipping all breaks"],0,"Walking is an accessible activity for many people."),
("What is a realistic habit strategy?",["Choose enjoyable activities you can repeat","Set impossible targets","Change everything overnight","Ignore personal circumstances"],0,"Enjoyable, repeatable activities may support consistency.")
]),
("Set 6 — Vaccines and Medicine Awareness", [
("Vaccination helps the immune system:",["Recognise specific infections","Forget all germs","Replace sleep","Treat every disease"],0,"Vaccines train immune responses to particular infections."),
("Where should vaccine schedules be checked?",["Official health authorities","Rumour groups","Unverified posts","Advertisements only"],0,"Recommendations should come from official local guidance."),
("Can vaccine recommendations vary?",["Yes, by age and circumstances","No, never","Only by favourite food","Only by height"],0,"Recommendations may vary by age, health, location and other factors."),
("Antibiotics work against:",["Bacteria","All viruses","Every headache","All allergies"],0,"Antibiotics act against bacteria, not viruses."),
("Why avoid unnecessary antibiotics?",["Antimicrobial resistance can develop","They improve every cold","They replace vaccines","They are vitamins"],0,"Unnecessary use contributes to antimicrobial resistance."),
("Should prescription medicines be shared?",["No","Yes, with everyone","Only with neighbours","Whenever symptoms look similar"],0,"Medicines should not be shared; treatment depends on the person."),
("Who can answer personal vaccine questions?",["Authorised healthcare worker","Random online commenter","Advertisement","Unverified message"],0,"A qualified healthcare worker can discuss individual questions."),
("Does vaccination guarantee no infection ever?",["No, protection varies by vaccine and disease","Yes, always","Vaccines prevent every illness","Vaccines replace hygiene"],0,"Vaccines can reduce risk and severity, but protection is not absolute."),
("What should be followed when taking prescribed medicine?",["The authorised professional's instructions","A friend's dose","A random video","An old prescription for someone else"],0,"Follow the prescription and professional instructions."),
("What is antimicrobial resistance?",["Germs no longer respond well to medicines that once worked","A type of exercise","A food allergy","A sleep disorder"],0,"Resistance makes infections harder to treat.")
]),
("Set 7 — Oral Health and Prevention", [
("Which toothpaste ingredient is commonly recommended to help prevent tooth decay?",["Fluoride","Sugar","Cooking oil","Perfume"],0,"Fluoride toothpaste helps prevent tooth decay."),
("How should teeth generally be brushed?",["Regularly and gently","As hard as possible","Only once a month","With abrasive household cleaners"],0,"Gentle, thorough brushing is preferable."),
("What can support gum health?",["Cleaning between teeth where suitable","Never brushing","Frequent sugary drinks","Sharing toothbrushes"],0,"Interdental cleaning may support oral hygiene."),
("When should persistent tooth pain be assessed?",["By a dental professional","Never","Only by social media","With another person's medicine"],0,"Persistent pain needs appropriate dental assessment."),
("Frequent sugary snacks can increase risk of:",["Tooth decay","Better enamel","Improved gum health","Stronger teeth automatically"],0,"Frequent sugar exposure can contribute to tooth decay."),
("Oral health affects:",["Eating and speaking comfort","Only hair growth","Only eyesight","Nothing beyond appearance"],0,"Oral health is part of overall wellbeing."),
("Which is a sensible drink choice for teeth?",["Water","Frequent sugary soda","Sweetened energy drinks all day","Syrup"],0,"Choosing water often can reduce frequent sugar exposure."),
("What should be used for cleaning teeth?",["A suitable toothbrush and fluoride toothpaste","A metal tool","Household bleach","Abrasive powder"],0,"Use appropriate oral-care products."),
("Who can provide individual oral health advice?",["Dental professional","Random stranger","Unverified influencer","Advertisement"],0,"Dental professionals can advise based on individual needs."),
("Should a toothbrush usually be shared?",["No","Yes, with everyone","Only after meals","Only on weekends"],0,"Toothbrushes are personal hygiene items.")
]),
("Set 8 — Health Information and Everyday Choices", [
("Which source is generally best for public-health guidance?",["Official public-health organisations","Forwarded rumours","Anonymous posts","Unverified advertisements"],0,"Official public-health sources are more reliable for guidance."),
("What should you do before sharing a health claim?",["Check its source and evidence","Forward immediately","Remove its source","Trust every headline"],0,"Checking information can reduce the spread of misinformation."),
("Does a natural product automatically mean it is safe?",["No","Yes, always","Only if expensive","Only if popular"],0,"Natural products can still have side effects or interactions."),
("What is a sensible response to persistent health concerns?",["Contact a qualified healthcare professional","Rely only on a chatbot","Ignore every concern","Use someone else's medicine"],0,"Personal concerns need qualified professional assessment."),
("What does SDG 3 focus on?",["Good Health and Well-being","Affordable cars","Ocean trade","Space exploration"],0,"SDG 3 aims to ensure healthy lives and promote well-being for all."),
("What is the purpose of HealthAware AI?",["Health awareness and education","Diagnosis and prescriptions","Emergency medical treatment","Replacing doctors"],0,"The application is an educational prototype."),
("Can a quiz score measure a person's health?",["No, it measures only quiz knowledge","Yes, completely","It diagnoses disease","It predicts lifespan"],0,"Quiz results reflect only knowledge of included questions."),
("Why are healthy habits easier when realistic?",["They may be easier to repeat consistently","They guarantee perfect health","They remove all risks","They replace healthcare"],0,"Small repeatable steps may be more sustainable."),
("What should be done in a medical emergency?",["Contact local emergency services promptly","Wait for a quiz","Use a chatbot as treatment","Search for a myth"],0,"An educational application is not an emergency service."),
("Which statement best describes this chatbot?",["Retrieval-based educational FAQ assistant","A doctor that diagnoses","A prescription generator","A replacement for clinical care"],0,"It retrieves curated educational answers using text similarity.")
])
]
# Flattened list is convenient for simple integrations.
QUIZ_QUESTIONS = [q for set_name, questions in QUIZ_SETS for q in questions]
