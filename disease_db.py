"""
Rice Crop Disease Knowledge Base
=================================
Comprehensive bilingual (English + Telugu) agronomic advisory database
covering the 4 major rice diseases:
1. Bacterial Blight Disease (బాక్టీరియా ఆకు ఎండు తెగులు)
2. Blast Disease (అగ్గి తెగులు)
3. Brown Spot Disease (గోధుమ రంగు మచ్చ తెగులు)
4. False Smut Disease (ఫాల్స్ స్మట్ తెగులు)
5. Healthy (ఆరోగ్యకరమైన పంట)
"""

DISEASE_DATA = {
    "Bacterial Blight Disease": {
        "ok": False,
        "name_en": "Bacterial Leaf Blight (BLB)",
        "name_te": "బాక్టీరియా ఆకు ఎండు తెగులు",
        "pathogen": "Xanthomonas oryzae pv. oryzae",
        "severity": "High / తీవ్రమైనది",
        "severity_color": "#dc2626",
        "stage": "Tillering to Panicle Heading / పిలకల నుండి పూత దశ వరకు",
        "symptoms_en": "Water-soaked lesions appear along leaf margins and tips, turning yellow to straw-colored wavy streaks. Droplets of bacterial ooze (amber color) may appear on young lesions early morning. Leaves eventually dry up and wilt ('Kresek' phase in seedlings).",
        "symptoms_te": "ఆకుల కొనల వద్ద మరియు అంచుల వెంబడి నీటితో నానిన పసుపు-తెలుపు రంగు తరంగాల వంటి పొడవైన గీతలు ఏర్పడతాయి. ఉదయం వేళల్లో ఆకులపై లేత పసుపు రంగు బాక్టీరియా ద్రవపు చుక్కలు కనిపిస్తాయి. క్రమేణా ఆకులు గడ్డి రంగులోకి మారి పూర్తిగా ఎండిపోతాయి.",
        "chemical_treatment_en": "Spray Copper Oxychloride 50% WP (3.0 g/litre) mixed with Plantomycin / Streptocycline (1.0 g per 5 to 10 litres of water). Alternatively spray Kasugamycin 3% SL (2.0 ml/litre). Repeat spray after 10-12 days if disease persists.",
        "chemical_treatment_te": "కాపర్ ఆక్సీక్లోరైడ్ 50% WP (3 గ్రాములు ఒక లీటరు నీటికి) తో ప్లాంటోమైసిన్ లేదా స్ట్రెప్టోసైక్లిన్ (1 గ్రాము 5 నుండి 10 లీటర్ల నీటికి) కలిపి పిచికారీ చేయండి. లేదా కసుగామైసిన్ 3% SL (2 మి.లీ. ఒక లీటరు నీటికి) వాడవచ్చు. తెగులు ఉధృతి తగ్గకపోతే 10-12 రోజుల తర్వాత మళ్లీ పిచికారీ చేయండి.",
        "organic_treatment_en": "Spray Cow dung filtrate (20 g cow dung mixed in 1 litre water, strained through muslin cloth). Apply Pseudomonas fluorescens talc formulation @ 10 g/litre water. Seed treatment with Trichoderma harzianum @ 10 g/kg seed.",
        "organic_treatment_te": "పచ్చి ఆవు పేడ కషాయం (20 గ్రాముల పేడ 1 లీటరు నీటిలో కలిపి, గుడ్డతో వడగట్టి) పిచికారీ చేయండి. సూడోమోనాస్ ఫ్లోరోసెన్స్ 10 గ్రాములు ఒక లీటరు నీటికి కలిపి పిచికారీ చేయవచ్చు. విత్తన శుద్ధికి ట్రైకోడెర్మా హార్జియానం 10 గ్రాములు/కిలో వాడండి.",
        "cultural_tips_en": "Avoid excess nitrogen (urea) application; split nitrogen into 3-4 doses. Apply additional Potash (MOP) @ 15-20 kg/acre to induce leaf thickness. Drain excess standing water from the infected field and do not irrigate from infected to healthy plots.",
        "cultural_tips_te": "నత్రజని (యూరియా) ఎరువును అధికంగా వాడవద్దు; యూరియాను 3-4 దఫాలుగా వేయండి. పొటాష్ ఎరువును ఎకరానికి 15-20 కిలోలు అదనంగా వేయడం వల్ల ఆకులు గట్టిపడతాయి. తెగులు సోకిన పొలం నుండి నీటిని తీసివేయండి, ఆ నీటిని ఆరోగ్యకరమైన పొలాల్లోకి పారించవద్దు.",
        "speech_te": "గుర్తించిన తెగులు: బాక్టీరియా ఆకు ఎండు తెగులు. ఆకుల అంచుల వెంబడి పసుపు గీతలు ఏర్పడి ఎండిపోతాయి. నివారణకు కాపర్ ఆక్సీక్లోరైడ్ 3 గ్రాములు మరియు స్ట్రెప్టోసైక్లిన్ 1 గ్రాము 5 లీటర్ల నీటికి కలిపి పిచికారీ చేయండి. యూరియా వాడకాన్ని తగ్గించి పొటాష్ ఎరువును వేయండి.",
        "speech_en": "Detected disease: Bacterial Leaf Blight. Yellow-white wavy streaks along leaf edges causing drying. For treatment, spray Copper Oxychloride at 3 grams plus Streptocycline 1 gram per 5 litres of water. Reduce excess nitrogen fertilizer."
    },
    "Blast Disease": {
        "ok": False,
        "name_en": "Rice Leaf / Neck Blast",
        "name_te": "వరి అగ్గి తెగులు / మెడ విరుపు తెగులు",
        "pathogen": "Magnaporthe oryzae (Pyricularia oryzae)",
        "severity": "Critical / అత్యంత తీవ్రమైనది",
        "severity_color": "#b91c1c",
        "stage": "All stages: Nursery, Tillering & Panicle stage / నారుమడి నుండి గింజ దశ వరకు",
        "symptoms_en": "Classic spindle or diamond-shaped lesions with grayish-white centers and reddish-brown to dark margins. Lesions enlarge and coalesce, burning entire leaves. If it attacks the panicle base, the neck turns dark brown and panicles break ('Neck Blast') resulting in chaffy grains.",
        "symptoms_te": "ఆకులపై వజ్రం లేదా కదురు ఆకారపు మచ్చలు ఏర్పడతాయి. మచ్చల మధ్య భాగం బూడిద రంగులో, అంచులు గోధుమ లేదా ముదురు రంగులో ఉంటాయి. మచ్చలు కలిసిపోయి ఆకులు కాలిపోయినట్లు కనిపిస్తాయి. కంకి మెడ భాగంలో సోకితే నల్లబడి కంకి విరిగిపోయి తాలు గింజలుగా మారుతాయి (మెడ విరుపు).",
        "chemical_treatment_en": "Spray Tricyclazole 75% WP @ 0.6 g/litre water, OR Isoprothiolane 40% EC @ 1.5 ml/litre, OR Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0 ml/litre. Spray twice at 10-day intervals, especially at boot-leaf and heading stages.",
        "chemical_treatment_te": "ట్రైసైక్లజోల్ 75% WP (0.6 గ్రాములు ఒక లీటరు నీటికి), లేదా ఐసోప్రోథియోలేన్ 40% EC (1.5 మి.లీ. ఒక లీటరు నీటికి), లేదా అజాక్సిస్ట్రోబిన్ + డైఫెనోకోనజోల్ (1 మి.లీ. ఒక లీటరు నీటికి) పిచికారీ చేయండి. చిరుపొట్ట మరియు ఈనె దశలలో 10 రోజుల వ్యవధిలో రెండుసార్లు పిచికారీ చేయండి.",
        "organic_treatment_en": "Spray Neem oil 3000 ppm @ 3.0 ml/litre with liquid soap emulsifier. Foliar spray of Pseudomonas fluorescens @ 10 g/litre. Apply fermented buttermilk (10-day old) @ 50 ml/litre.",
        "organic_treatment_te": "వేప నూనె 3000 ppm (3 మి.లీ. లీటరు నీటికి సబ్బు ద్రవంతో కలిపి) పిచికారీ చేయండి. సూడోమోనాస్ ఫ్లోరోసెన్స్ 10 గ్రాములు లీటరు నీటికి కలిపి పిచికారీ చేయవచ్చు. పులిసిన మజ్జిగ ద్రావణం (50 మి.లీ. ఒక లీటరు నీటికి) వాడండి.",
        "cultural_tips_en": "Avoid excessive basal and top-dressed urea application. Maintain thin water layer; do not allow field to dry completely. Destroy blast-infected stubble and use blast-tolerant varieties like MTU 1061, MTU 1064, BPT 5204 (tolerant crosses).",
        "cultural_tips_te": "నత్రజని ఎరువును ఒకేసారి ఎక్కువగా వేయవద్దు. పొలంలో తేమ ఆరిపోకుండా పలుచటి నీటి మట్టం ఉంచండి. పొలం గట్లపై ఉన్న కలుపు మొక్కలను తొలగించండి. తెగులును తట్టుకునే రకాలను ఎంపిక చేసుకోండి.",
        "speech_te": "గుర్తించిన తెగులు: వరి అగ్గి తెగులు. ఆకులపై వజ్రం ఆకారపు మచ్చలు ఏర్పడి ఆకులు కాలిపోతాయి. నివారణకు ట్రైసైక్లజోల్ 0.6 గ్రాములు ఒక లీటరు నీటికి లేదా ఐసోప్రోథియోలేన్ 1.5 మి.లీ. లీటరు నీటికి పిచికారీ చేయండి. నత్రజని వాడకాన్ని తగ్గించండి.",
        "speech_en": "Detected disease: Rice Blast. Diamond shaped lesions with grey centers and brown borders. Spray Tricyclazole at 0.6 grams per litre or Isoprothiolane at 1.5 millilitres per litre. Avoid excessive nitrogen."
    },
    "Brown Spot Disease": {
        "ok": False,
        "name_en": "Brown Spot Disease",
        "name_te": "గోధుమ రంగు మచ్చ తెగులు",
        "pathogen": "Bipolaris oryzae (Cochliobolus miyabeanus)",
        "severity": "Moderate to High / మధ్యస్థం నుండి తీవ్రం",
        "severity_color": "#d97706",
        "stage": "Seedling to Milk stage / నారుమడి నుండి గింజ పాలుపోసుకునే దశ వరకు",
        "symptoms_en": "Small circular to oval sesame-seed shaped brown spots with yellow halos surrounding the lesion. Spots are evenly scattered across the leaf blade. In severe infection, spots coalesce and grains develop brown-to-black discolorations affecting milling quality.",
        "symptoms_te": "ఆకులపై నువ్వుల గింజ ఆకారంలో చిన్న చిన్న గుండ్రని గోధుమ రంగు మచ్చలు, వాటి చుట్టూ పసుపు రంగు వలయం (హాలో) ఏర్పడతాయి. తీవ్రమైన దశలో ఈ మచ్చలు ఒకదానితో ఒకటి కలిసిపోయి ఆకులు ఎండిపోతాయి. గింజలపై కూడా నల్లటి మచ్చలు ఏర్పడి నాణ్యత దెబ్బతింటుంది.",
        "chemical_treatment_en": "Spray Mancozeb 75% WP @ 2.5 g/litre water OR Propiconazole 25% EC @ 1.0 ml/litre water OR Hexaconazole 5% EC @ 2.0 ml/litre water. Spray at boot stage and panicle emergence.",
        "chemical_treatment_te": "మాంకోజెబ్ 75% WP (2.5 గ్రాములు ఒక లీటరు నీటికి) లేదా ప్రొపికొనజోల్ 25% EC (1 మి.లీ. ఒక లీటరు నీటికి) లేదా హెక్సాకోనజోల్ 5% EC (2 మి.లీ. ఒక లీటరు నీటికి) పిచికారీ చేయండి. చిరుపొట్ట మరియు ఈనె దశలలో పిచికారీ చేయడం ఉత్తమం.",
        "organic_treatment_en": "Seed treatment with Agrosan or Trichoderma viride @ 5 g/kg seed. Foliar spray of 10% Kasugamycin or vermiwash @ 50 ml/litre. Apply balanced organic compost enriched with silicon and zinc.",
        "organic_treatment_te": "విత్తన శుద్ధికి ట్రైకోడెర్మా విరిడే 5 గ్రాములు కిలో విత్తనానికి వాడండి. వర్మివాష్ (50 మి.లీ. లీటరు నీటికి) లేదా వేప కషాయం పిచికారీ చేయండి. జింక్ మరియు పొటాష్ లోపం లేకుండా సమతుల్య సేంద్రీయ ఎరువులను వాడండి.",
        "cultural_tips_en": "Brown spot is often called 'poor man's disease' because it thrives in nutrient-deficient, poorly drained or light soils. Apply balanced N-P-K (especially Potash), along with Zinc Sulphate @ 10-15 kg/acre during land preparation.",
        "cultural_tips_te": "ఈ తెగులు పోషకాల లోపం మరియు చౌడు నేలల్లో ఎక్కువగా వస్తుంది. పొటాష్ మరియు జింక్ సల్ఫేట్ (ఎకరానికి 10-15 కిలోలు) తప్పనిసరిగా వేయాలి. పొలంలో సేంద్రీయ కర్బనాన్ని పెంచడానికి పచ్చిరొట్ట ఎరువులను వాడండి.",
        "speech_te": "గుర్తించిన తెగులు: గోధుమ రంగు మచ్చ తెగులు. ఆకులపై పసుపు వలయంతో కూడిన గుండ్రటి గోధుమ మచ్చలు ఉంటాయి. నివారణకు మాంకోజెబ్ 2.5 గ్రాములు లేదా ప్రొపికొనజోల్ 1 మి.లీ. లీటరు నీటికి పిచికారీ చేయండి. పొలంలో పొటాష్ మరియు జింక్ సమతుల్యంగా వేయండి.",
        "speech_en": "Detected disease: Brown Spot. Circular oval brown spots with yellow halos across the leaf. Spray Mancozeb at 2.5 grams per litre or Propiconazole at 1 ml per litre. Ensure balanced potash and zinc nutrition."
    },
    "False Smut Disease": {
        "ok": False,
        "name_en": "False Smut Disease (Green Smut)",
        "name_te": "వరి ఫాల్స్ స్మట్ / పచ్చి బూజు తెగులు",
        "pathogen": "Ustilaginoidea virens",
        "severity": "High / తీవ్రమైనది (ధాన్యపు దిగుబడి మరియు నాణ్యత నష్టం)",
        "severity_color": "#eab308",
        "stage": "Flowering to Grain Maturity / ఈనె దశ నుండి గింజ ముదిరే దశ వరకు",
        "symptoms_en": "Individual grains in the panicle transform into large, velvety yellow-orange spore balls. As they mature, the balls turn olive-green and finally greenish-black. Grains crack open exposing powdery chlamydospores; adjacent grains remain unfilled or chaffy.",
        "symptoms_te": "కంకిలోని వరి గింజలు పసుపు-నారింజ రంగులో పెద్ద బంతిలాంటి వెల్వెట్ ముద్దలుగా మారతాయి. కాలక్రమేణా ఇవి ముదురు ఆకుపచ్చగా, చివరకు నల్లటి పొడి బంతుల్లా మారుతాయి. చుట్టుపక్కల ఉండే గింజలు తాలుగా మారి ధాన్యపు దిగుబడి మరియు బరువు గణనీయంగా తగ్గుతుంది.",
        "chemical_treatment_en": "CRITICAL TIMING: Spray must be applied PREVENTIVELY at the late boot-leaf stage (5-7 days before panicle emergence). Spray Propiconazole 25% EC @ 1.0 ml/litre OR Copper Hydroxide 53.8% DF @ 2.0 g/litre OR Trifloxystrobin 25% + Tebuconazole 50% WG @ 0.4 g/litre. Spraying AFTER spore balls appear is ineffective!",
        "chemical_treatment_te": "ముఖ్యమైన గమనిక: కంకి బయటకు రాకముందు, చిరుపొట్ట దశలోనే (ఈనె రావడానికి 5-7 రోజుల ముందు) పిచికారీ చేయాలి! బంతులు కనిపించిన తర్వాత మందు కొట్టినా ప్రయోజనం ఉండదు! ప్రొపికొనజోల్ 25% EC (1 మి.లీ. లీటరు నీటికి) లేదా కాపర్ హైడ్రాక్సైడ్ (2 గ్రాములు లీటరు నీటికి) లేదా టెబుకొనజోల్ + ట్రైఫ్లాక్సీస్ట్రోబిన్ (0.4 గ్రాములు లీటరు నీటికి) పిచికారీ చేయండి.",
        "organic_treatment_en": "Hot water seed treatment at 52°C for 10 minutes. Seed treatment with Trichoderma harzianum @ 10 g/kg seed. Hand-pick and destroy infected spore balls in plastic bags so spores do not disperse in the soil.",
        "organic_treatment_te": "విత్తన శుద్ధి కొరకు 52 డిగ్రీల వేడి నీటిలో 10 నిమిషాలు ఉంచడం లేదా ట్రైకోడెర్మా హార్జియానం 10 గ్రాములు/కిలో తో విత్తన శుద్ధి చేయండి. పొలంలో కనిపించిన బూజు బంతులను జాగ్రత్తగా ప్లాస్టిక్ సంచిలో సేకరించి కాల్చి నాశనం చేయండి.",
        "cultural_tips_en": "Do not apply heavy doses of nitrogen fertilizers during the reproductive stage. Avoid high planting density to ensure proper air circulation and light penetration. Deep summer ploughing helps bury overwintering sclerotia.",
        "cultural_tips_te": "పూత దశలో యూరియా ఎరువును అధికంగా వేయవద్దు. మొక్కల మధ్య సరైన దూరం ఉంచి గాలి, వెలుతురు సోకేలా చూడండి. వేసవిలో లోతు దుక్కులు చేయడం వల్ల నేలలో ఉన్న తెగులు శిలీంధ్రాలు నశిస్తాయి.",
        "speech_te": "గుర్తించిన తెగులు: వరి ఫాల్స్ స్మట్ తెగులు. గింజలు పసుపు మరియు నల్లటి బంతుల్లా మారతాయి. నివారణకు ఈనె రావడానికి ముందే, చిరుపొట్ట దశలో ప్రొపికొనజోల్ 1 మి.లీ. ఒక లీటరు నీటికి పిచికారీ చేయండి. బంతులు కనిపించిన తర్వాత పిచికారీ వల్ల ఉపయోగం ఉండదు.",
        "speech_en": "Detected disease: False Smut. Grains become velvety yellow and black spore balls. Spray Propiconazole at 1 ml per litre preventively at the boot-leaf stage before panicle emergence. Late spray is ineffective."
    },
    "Healthy": {
        "ok": True,
        "name_en": "Healthy Rice Leaf / Crop",
        "name_te": "ఆరోగ్యకరమైన వరి ఆకు / పైరు",
        "pathogen": "None / తెగులు లేదు",
        "severity": "Optimal / ఆరోగ్యకరం",
        "severity_color": "#16a34a",
        "stage": "All Growth Stages / అన్ని దశలు",
        "symptoms_en": "Leaves display vibrant, uniform green color without lesions, spots, yellowing borders, or spore balls. Leaf sheath and vascular tissues are firm and healthy.",
        "symptoms_te": "ఆకులు ఎటువంటి మచ్చలు, గీతలు లేదా పసుపు అంచులు లేకుండా సహజమైన పచ్చదనంతో ఆరోగ్యంగా ఉన్నాయి. కాండం మరియు ఆకు తొడుగు దృఢంగా ఉన్నాయి.",
        "chemical_treatment_en": "No chemical pesticide required. Avoid unnecessary spraying to protect beneficial predatory insects (spiders, dragonflies, mirid bugs).",
        "chemical_treatment_te": "ఎలాంటి రసాయన మందులు పిచికారీ చేయవలసిన అవసరం లేదు. మిత్ర పురుగులైన సాలీళ్ళు, తూనీగలను కాపాడుకోవడానికి అనవసరమైన పిచికారీలను నివారించండి.",
        "organic_treatment_en": "Apply Jeevamrutham or fermented panchagavya every 15-20 days to strengthen natural plant immunity. Spray 1% seaweed extract for vigorous tillering.",
        "organic_treatment_te": "మొక్కల రోగనిరోధక శక్తిని పెంచడానికి ప్రతి 15-20 రోజులకు ఒకసారి జీవామృతం లేదా పంచగవ్యను అందించండి. పిలకలు బాగా రావడానికి సముద్రపు పాచి ద్రావణం వాడవచ్చు.",
        "cultural_tips_en": "Maintain intermittent wetting and drying (alternate wetting and drying - AWD) to conserve water and promote deep root growth. Inspect field weekly.",
        "cultural_tips_te": "ఆరుతడి పద్ధతిలో నీరు పెట్టి ఆరబెట్టడం ద్వారా వేరు వ్యవస్థ బలంగా ఎదుగుతుంది. క్రమం తప్పకుండా ప్రతి వారం పొలాన్ని గమనిస్తూ ఉండండి.",
        "speech_te": "ఆకు ఆరోగ్యంగా ఉంది! ఎటువంటి తెగులు లక్షణాలు లేవు. ఎటువంటి రసాయన మందులు పిచికారీ చేయవద్దు. క్రమం తప్పకుండా పొలాన్ని పరిశీలిస్తూ ఉండండి.",
        "speech_en": "The crop is healthy and disease free! No pesticide is needed. Continue balanced nutrition and routine field monitoring."
    }
}
