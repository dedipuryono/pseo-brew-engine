import json, re

MACHINES = [
    ("Breville", "Barista Express (BES870XL)", "Semi-Automatic Espresso",
     "54mm (3-Ear Breville Fit)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "53.3mm Tamper & 54mm Puck Screen", "Every 2-3 months", "Every 3 months",
     "Backflush weekly with 54mm cleaning disc and tablets.",
     "Requires 3-ear 54mm portafilters; 51mm or 58mm portafilters will not fit."),
    ("Breville", "Barista Express Impress (BES876BSS)", "Semi-Automatic Espresso",
     "54mm (3-Ear Breville Fit)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "54mm Bottomless Portafilter & 53.3mm Puck Screen", "Every 2-3 months", "Every 3 months",
     "Backflush weekly using the rubber cleaning disc.",
     "Built-in Impress tamper is calibrated for 54mm Breville baskets."),
    ("Breville", "Barista Pro (BES878BSS)", "Semi-Automatic Espresso",
     "54mm (3-Ear Breville Fit)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "53.3mm Calibrated Tamper & 54mm IMS Basket", "Every 2-3 months", "Every 3 months",
     "Run flush cycle and weekly blind-disc backflush.",
     "ThermoJet heating system; avoid vinegar descalers which damage internal valves."),
    ("Breville", "Barista Touch (BES880BSS)", "Semi-Automatic Espresso",
     "54mm (3-Ear Breville Fit)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "53.3mm Tamper & 54mm Bottomless Portafilter", "Every 2-3 months", "Every 3 months",
     "Follow touchscreen Auto-Clean and Descale prompts.",
     "Purge Auto MilQ steam wand immediately after every milk drink."),
    ("Breville", "Bambino (BES450BSS)", "Compact Espresso Machine",
     "54mm (3-Ear Breville Fit)", "In-Tank Softening Pouch / Filtered Water", "Breville Descaler",
     "53.3mm Tamper & 54mm Bottomless Portafilter", "Every 200 brew cycles", "Every 3 months",
     "No 3-way solenoid valve; wipe shower screen after each shot.",
     "Base Bambino has no tank filter holder; use filtered water or softening pouch."),
    ("Breville", "Bambino Plus (BES500BSS)", "Compact Espresso Machine",
     "54mm (3-Ear Breville Fit)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "53.3mm Spring Tamper & 54mm Bottomless Portafilter", "Every 200 cycles", "Every 3 months",
     "Features 3-way solenoid valve; backflush when cleaning lights blink.",
     "Accepts ClaroSwiss BES008WHT water filter inside the tank."),
    ("Breville", "Infuser (BES840XL)", "Semi-Automatic Espresso",
     "54mm (3-Ear Breville Fit)", "Breville Charcoal Filter (BWF100)", "Breville Descaler",
     "53.3mm Tamper & 54mm Non-Pressurized Basket", "Every 2-3 months", "Every 2 months",
     "Backflush weekly with 54mm blind rubber disc.",
     "Uses BWF100 charcoal water filter inserts rather than BES008WHT."),
    ("Breville", "Dual Boiler (BES920XL)", "Dual-Boiler Prosumer Espresso",
     "58mm Commercial Standard (3-Ear)", "Breville Charcoal Filter (BWF100)", "Breville Descaler",
     "58.5mm Precision Tamper & 58mm IMS Basket", "Every 3-4 months", "Every 2 months",
     "Backflush with 58mm blind filter basket and Cafiza powder.",
     "Uses 58mm diameter with Breville 3-ear locking tabs (not 2-ear E61)."),
    ("Breville", "Oracle Touch (BES990BSS)", "Automated Dual-Boiler Espresso",
     "58mm Commercial Standard (3-Ear)", "Breville ClaroSwiss (BES008WHT)", "Breville Descaler",
     "58mm Bottomless Portafilter & 58mm Cleaning Disc", "Every 3-4 months", "Every 3 months",
     "Run automated touchscreen clean cycle weekly.",
     "Auto-tamping fan is calibrated for 58mm Breville 3-ear baskets."),
    ("Breville", "Precision Brewer Thermal (BDC450BSS)", "SCA Drip Coffee Maker",
     "Flat Basket / #4 Cone Filter", "Breville Charcoal Filter (BWF100)", "Breville Descaler",
     "#4 Cone Paper Filters or 8-12 Cup Basket Filters", "Every 2-3 months", "Every 2 months",
     "Wash brew basket and thermal carafe lid after each brew.",
     "Includes flat-bottom basket for large batches and #4 cone for small batches."),
    ("DeLonghi", "Dedica Arte (EC885M)", "Slim Pump Espresso Machine",
     "51mm (2-Ear DeLonghi Fit)", "DeLonghi DLSC002 Water Filter", "DeLonghi EcoDecalk (DLSC500)",
     "51mm Bottomless Portafilter & 51mm Tamper", "Every 2-3 months", "Every 2 months",
     "No 3-way solenoid; wait 5 seconds before unlocking portafilter.",
     "Verify 2-ear 51mm portafilters; 3-ear La Specialista portafilters will not fit."),
    ("DeLonghi", "Stilosa (EC260BK)", "Entry Pump Espresso Machine",
     "51mm (2-Ear DeLonghi Fit)", "Filtered Pitcher Water", "DeLonghi EcoDecalk (DLSC500)",
     "51mm Bottomless Portafilter & 51mm Tamper", "Every 2-3 months", "N/A - Filtered Water",
     "Unscrew dispersion screen monthly to rinse coffee oils.",
     "Stainless steel boiler works best with lactic-acid EcoDecalk; avoid vinegar."),
    ("DeLonghi", "ECP3420 / ECP3630", "15-Bar Pump Espresso Machine",
     "51mm (2-Ear DeLonghi Fit)", "Filtered Pitcher Water", "DeLonghi EcoDecalk (DLSC500)",
     "51mm Bottomless Portafilter & 51mm Tamper", "Every 2-3 months", "N/A - Filtered Water",
     "Rinse removable drip tray and dual-wall baskets after use.",
     "Accepts standard 2-ear 51mm DeLonghi portafilters."),
    ("DeLonghi", "La Specialista Arte Evo (EC9155MB)", "Semi-Automatic Espresso",
     "51mm (3-Ear DeLonghi Fit)", "DeLonghi DLSC002 Water Filter", "DeLonghi EcoDecalk (DLSC500)",
     "51mm 3-Ear Bottomless Portafilter & Puck Screen", "Every 2-3 months", "Every 2 months",
     "Rinse active temperature control grouphead after brewing.",
     "Uses 3-ear 51mm portafilters (different ear layout from 2-ear Dedica)."),
    ("DeLonghi", "Magnifica Evo (ECAM29084SB)", "Super-Automatic Espresso",
     "N/A - Removable Brew Group", "DeLonghi DLSC002 Water Filter", "DeLonghi EcoDecalk (DLSC500)",
     "Food-Grade Silicone Grease for Infuser O-Rings", "Every 2-3 months", "Every 2 months",
     "Remove and rinse internal brew unit weekly with warm water only.",
     "Never wash the removable infuser unit in a dishwasher."),
    ("DeLonghi", "Dinamica Plus (ECAM37095TI)", "Super-Automatic Espresso",
     "N/A - Removable Brew Group", "DeLonghi DLSC002 Water Filter", "DeLonghi EcoDecalk (DLSC500)",
     "DLSC002 Water Filter & Milk System Cleaner", "Every 2-3 months", "Every 2 months",
     "Rinse infuser weekly and run LatteCrema clean dial after milk.",
     "Follow touchscreen descaling prompts using EcoDecalk."),
    ("Gaggia", "Classic Pro / Classic Evo Pro", "Semi-Automatic Espresso",
     "58mm Commercial Standard (2-Ear)", "In-Tank Softening Pouch", "Gaggia Decalcifier (Lactic Acid)",
     "58.5mm Precision Tamper & 58mm Bottomless Portafilter", "Every 2 months", "Every 2 months",
     "Backflush weekly with 58mm blind basket and Cafiza detergent.",
     "Aluminum boiler requires Gaggia lactic-acid decalcifier; never use vinegar."),
    ("Rancilio", "Silvia (V6 / M)", "Single-Boiler Brass Espresso",
     "58mm Commercial Standard (2-Ear)", "In-Tank Water Softener Pouch", "Urnex Dezcal Descaler",
     "58.5mm Tamper & 58mm Bottomless Portafilter", "Every 3 months", "Every 2 months",
     "Backflush weekly with 58mm blind disc and Cafiza tablets.",
     "Marine-grade brass boiler accepts standard 58mm E61-style baskets."),
    ("Philips", "3200 Series LatteGo (EP3241/54)", "Super-Automatic Espresso",
     "N/A - Removable Brew Group", "Philips AquaClean (CA6903/10)", "Philips Descaler (CA6700/10)",
     "AquaClean CA6903/10 Filter & Brew Group Grease", "Up to 5,000 cups", "Every 3 months",
     "Rinse brew group weekly and clean 2-piece LatteGo carafe.",
     "Activating AquaClean CA6903/10 filters delays descaling up to 5,000 cups."),
    ("Philips", "4300 Series LatteGo (EP4347/94)", "Super-Automatic Espresso",
     "N/A - Removable Brew Group", "Philips AquaClean (CA6903/10)", "Philips Descaler (CA6700/10)",
     "AquaClean CA6903/10 & Coffee Oil Remover Tablets", "Up to 5,000 cups", "Every 3 months",
     "Rinse brew group weekly and run coffee oil tablet monthly.",
     "Uses CA6903/10 AquaClean filter and CA6704/10 oil remover tablets."),
    ("Jura", "E8 (Piano Black / Chrome)", "Swiss Super-Automatic Espresso",
     "N/A - Sealed Swiss Brew Unit", "Jura CLEARYL Smart+ (71794)", "Jura 2-Phase Descaling Tablets",
     "Jura 3-Phase Cleaning Tablets & Milk Cleaner", "Rarely with Smart+", "Every 2 months",
     "Run 3-phase cleaning tablet cycle when prompted by RFID counter.",
     "Requires RFID-chipped CLEARYL Smart+ filters; generic filters will not reset."),
    ("Jura", "Z10 (Aluminum White / Black)", "Hot & Cold Super-Automatic",
     "N/A - Sealed Swiss Brew Unit", "Jura CLEARYL Smart+ (71794)", "Jura 2-Phase Descaling Tablets",
     "Jura 3-Phase Cleaning Tablets & Milk Cleaner", "Rarely with Smart+", "Every 2 months",
     "Follow touchscreen milk and brew cleaning cycles.",
     "Never use liquid vinegar or citric acid in a Jura thermoblock."),
    ("KitchenAid", "Semi-Automatic Espresso (KES6503)", "Semi-Automatic Espresso",
     "58mm Commercial Flat-Base", "KitchenAid Water Filter (KESWF)", "Urnex Dezcal Descaler",
     "58.5mm Tamper, 58mm Puck Screen & KESWF Filter", "Every 2-3 months", "Every 2 months",
     "Backflush using 58mm blind rubber disc and cleaning tablets.",
     "Features commercial-grade 58mm flat-base portafilter."),
    ("Nespresso", "VertuoPlus (Breville / DeLonghi)", "Centrifusion Capsule Brewer",
     "N/A - Vertuo Barcode Head", "Filtered Pitcher Water", "Nespresso Descaling Solution",
     "Nespresso Descaling Kit & Vertuo Cleaning Brush", "Every 3 months", "N/A - Filtered Water",
     "Run 3x water rinse cycle weekly to clear barcode laser lens.",
     "Strictly use Nespresso lactic-acid descaler; vinegar damages thermoblock."),
    ("Nespresso", "Vertuo Next / Vertuo Pop+", "Centrifusion Capsule Brewer",
     "N/A - Vertuo Barcode Head", "Filtered Pitcher Water", "Nespresso Descaling Solution",
     "Nespresso Descaling Solution & Lid Seal Brush", "Every 3 months", "N/A - Filtered Water",
     "Wipe clear plastic barcode ring around capsule holder weekly.",
     "Clean barcode reader prevents blinking orange error lights."),
    ("Nespresso", "Essenza Mini / CitiZ / Pixie", "OriginalLine 19-Bar Capsule",
     "N/A - OriginalLine Chamber", "Filtered Pitcher Water", "Nespresso Descaling Solution",
     "Nespresso OriginalLine Cleaning Pods & Descaler", "Every 3 months", "N/A - Filtered Water",
     "Run empty Lungo water shot after brewing to flush piercing plate.",
     "Works exclusively with OriginalLine capsules (not Vertuo domes)."),
    ("Keurig", "K-Elite Single Serve", "K-Cup Pod Coffee Maker",
     "N/A - 5-Needle K-Cup Holder", "Keurig Tall Handle Filter (055220)", "Keurig Descaling Solution",
     "Keurig Tall Filter Handle + 6-Pack Charcoal Cartridges", "Every 3 months", "Every 2 months",
     "Clean upper and lower K-Cup exit needles monthly.",
     "Uses TALL water filter starter handle (12-inch reservoir)."),
    ("Keurig", "K-Supreme / K-Supreme Plus SMART", "MultiStream K-Cup Brewer",
     "N/A - MultiStream Pod Holder", "Keurig Side-Reservoir Filter", "Keurig Descaling Solution",
     "Keurig Side-Tank Filter Starter Kit & Rinse Pods", "Every 3 months", "Every 2 months",
     "Never unplug during a MultiStream descale cycle.",
     "Interrupting a K-Supreme descale cycle can trip internal thermal fuse."),
    ("Ninja", "DualBrew Pro Specialty (CFP301)", "Grounds + K-Cup Pod System",
     "12-Cup #4 Cone / Gold-Tone", "Ninja Water Filter (NWF01)", "Ninja / Citric Acid Descaler",
     "#4 Cone Paper Filters & Ninja NWF01 Water Filter", "Every 2-3 months", "Every 2 months",
     "Clean sliding lid and removable pod adapter weekly.",
     "Uses #4 cone filters for grounds and removes adapter for K-Cups."),
    ("Ninja", "Luxe Cafe Premier (ES601)", "3-in-1 Espresso & Drip Brewer",
     "54mm Commercial-Style Portafilter", "Ninja Water Filter (NWF01)", "Ninja Descaling Solution",
     "54mm Puck Screen, 53.3mm Tamper & NWF01 Filter", "Every 2-3 months", "Every 2 months",
     "Run Clean cycle and purge Auto-iQ steam wand after milk.",
     "Equipped with 54mm portafilter and integrated conical burr grinder."),
    ("Technivorm", "Moccamaster KBGV Select", "SCA Pour-Over Brewer",
     "#4 Cone Paper Filter", "Filtered Pitcher Water", "Urnex Dezcal / Cleancaf Descaler",
     "Moccamaster #4 Oxygen-Cleansed Paper Filters & Dezcal", "Every 100 brews", "N/A - Filtered Water",
     "Descale every 100 brews with Dezcal; never use vinegar.",
     "Copper boiling element requires Dezcal or Cleancaf (never vinegar)."),
    ("Cuisinart", "DCC-3200P1 Perfectemp", "14-Cup Programmable Brewer",
     "#4 Cone / Gold-Tone Basket", "Cuisinart Charcoal Filter (DCC-RWF)", "Citric Acid Descaler",
     "Cuisinart DCC-RWF Charcoal Filters & #4 Cone Filters", "Every 2-3 months", "Every 2 months",
     "Soak DCC-RWF charcoal pod 15 minutes before inserting.",
     "Uses #4 cone paper filters alongside gold-tone permanent basket."),
    ("OXO", "Brew 8-Cup Coffee Maker", "SCA-Certified Drip Brewer",
     "Kalita Wave 185 / #4 Cone", "Filtered Pitcher Water", "Urnex Dezcal / Citric Acid",
     "Kalita Wave 185 Filters & #4 Cone Paper Filters", "Every 90 cycles", "N/A - Filtered Water",
     "Use Kalita Wave 185 for single serve and #4 cone for full pot.",
     "Descale every 90 cycles to maintain 200F brew temperature."),
    ("Fellow", "Aiden Precision Coffee Maker", "Precision Pour-Over Brewer",
     "#2 Cone / Flat-Bottom Basket", "Filtered Pitcher Water", "Urnex Dezcal / Citric Acid",
     "Melitta #2 Cone Filters & 8-12 Cup Basket Filters", "Every 3 months", "N/A - Filtered Water",
     "Dual brew baskets switch between single-serve and batch.",
     "Follow on-screen guided descale prompt using citric-acid descaler."),
    ("Profitec", "GO", "Single-Boiler PID Espresso",
     "58mm Commercial Standard (2-Ear)", "In-Tank Water Softener Pouch", "Urnex Dezcal Descaler",
     "58.5mm Precision Tamper & 58mm Bottomless Portafilter", "Every 4-6 months", "Every 2 months",
     "Backflush weekly with 58mm blind filter and Cafiza.",
     "Brass boiler accepts standard 58mm E61 2-ear portafilters."),
    ("Lelit", "Anna (PL41TEM)", "Single-Boiler PID Espresso",
     "57mm Lelit Proprietary (2-Ear)", "Lelit MC747 Resin Filter", "Urnex Dezcal / Lelit Descaler",
     "57mm Precision Tamper & 57mm Lelit Portafilter", "Every 3 months", "Every 2 months",
     "Backflush weekly using 57mm blind basket.",
     "Uses proprietary 57mm grouphead; standard 58mm tampers will not fit.")
]

records = []
seen = set()
for row in MACHINES:
    if len(row) != 11:
        continue
    brand, model, mtype, pf, wf, desc, tamper, desc_int, filt_int, bf, adv = row
    slug = re.sub(r"[^a-z0-9]+", "-", f"{brand}-{model}-portafilter-water-filter-descaler".lower()).strip("-")
    if slug in seen:
        continue
    seen.add(slug)
    full = f"{brand} {model}"
    pf_short = pf.split("(")[0].strip()

    if "mm" in pf_short:
        c1_lbl = f"Check {pf_short} Bottomless Portafilter & Tamper on Amazon"
        c1_q = f"{pf_short} bottomless portafilter tamper {brand}"
        c2_lbl = f"Check {wf.split('(')[0].strip()} Water Filters on Amazon"
        c2_q = f"{wf} replacement filter"
        c3_lbl = "Check Espresso Descaler & Cleaning Tablets on Amazon"
        c3_q = f"{desc.split('/')[0].strip()} espresso cleaning tablets"
        c4_lbl = f"Check {pf_short} Puck Screen & 0.1g Coffee Scale on Amazon"
        c4_q = f"{pf_short} puck screen 0.1g espresso scale timer"
    elif "Removable" in pf or "Sealed" in pf:
        c1_lbl = f"Check {wf.split('(')[0].strip()} Water Filters on Amazon"
        c1_q = f"{wf} replacement water filter"
        c2_lbl = f"Check {desc.split('/')[0].strip()} Descaler on Amazon"
        c2_q = f"{desc} {brand}"
        c3_lbl = "Check Espresso Cleaning Tablets & Brew Grease on Amazon"
        c3_q = f"{brand} espresso cleaning tablets brew group grease"
        c4_lbl = "Check Milk Frother Cleaner & Whole Bean Coffee on Amazon"
        c4_q = "espresso milk system cleaner whole bean espresso coffee"
    else:
        c1_lbl = f"Check {pf_short} / {wf.split('(')[0].strip()} on Amazon"
        c1_q = f"{brand} {model} filter replacement"
        c2_lbl = f"Check {desc.split('/')[0].strip()} Descaler on Amazon"
        c2_q = f"{desc} {brand}"
        c3_lbl = "Check Coffee Machine Cleaning Tablets & Pods on Amazon"
        c3_q = f"{brand} coffee machine cleaning tablets pods"
        c4_lbl = "Check Burr Coffee Grinder & Digital Scale on Amazon"
        c4_q = "conical burr coffee grinder digital coffee scale"

    checklist = f"1. Remove old {wf} -> 2. Soak new filter 5 mins & insert -> 3. Mix {desc.split('/')[0].strip()} -> 4. Run full descale cycle -> 5. Flush with 2 tanks of clean water."

    records.append({
        "slug": slug,
        "brand": brand,
        "model": model,
        "full_name": full,
        "machine_type": mtype,
        "portafilter_size": pf,
        "water_filter": wf,
        "descaler_type": desc,
        "tamper_basket_note": tamper,
        "descaling_interval": desc_int,
        "filter_interval": filt_int,
        "backflush_protocol": bf,
        "advisory": adv,
        "checklist_summary": checklist,
        "cta1_label": c1_lbl,
        "cta1_query": c1_q,
        "cta2_label": c2_lbl,
        "cta2_query": c2_q,
        "cta3_label": c3_lbl,
        "cta3_query": c3_q,
        "cta4_label": c4_lbl,
        "cta4_query": c4_q,
        "faq_portafilter": f"The {full} uses {pf}. Recommended sizing: {tamper}.",
        "faq_water_filter": f"The {full} takes {wf}, replaced {filt_int.lower()}.",
        "faq_descaler": f"Use {desc} for the {full}. {adv}",
        "faq_maintenance": f"Descale the {full} {desc_int.lower()}. {bf}"
    })

with open("data/brew_master.json", "w", encoding="utf-8") as f:
    json.dump(records, f, indent=2)
print(f"Generated {len(records)} espresso & coffee machine records.")