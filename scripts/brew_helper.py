import json, re

def append_machines(rows):
    with open("data/brew_master.json", "r", encoding="utf-8") as f:
        records = json.load(f)
    seen = {r["slug"] for r in records}
    added = 0
    for row in rows:
        if len(row) != 11:
            continue
        brand, model, mtype, pf, wf, desc, tamper, desc_int, filt_int, bf, adv = row
        raw = f"{brand}-{model}-portafilter-water-filter-descaler".lower()
        slug = re.sub(r"[^a-z0-9]+", "-", raw).strip("-")
        if slug in seen:
            continue
        seen.add(slug)
        full = f"{brand} {model}"
        pf_short = pf.split("(")[0].strip()
        wf_short = wf.split("(")[0].strip()
        desc_short = desc.split("/")[0].strip()

        if "mm" in pf_short:
            c1_lbl = f"Check {pf_short} Bottomless Portafilter & Tamper on Amazon"
            c1_q = f"{pf_short} bottomless portafilter tamper {brand}"
            c2_lbl = f"Check {wf_short} Water Filters on Amazon"
            c2_q = f"{wf} replacement filter"
            c3_lbl = "Check Espresso Descaler & Cleaning Tablets on Amazon"
            c3_q = f"{desc_short} espresso cleaning tablets"
            c4_lbl = f"Check {pf_short} Puck Screen & 0.1g Coffee Scale on Amazon"
            c4_q = f"{pf_short} puck screen 0.1g espresso scale timer"
        elif "Removable" in pf or "Sealed" in pf:
            c1_lbl = f"Check {wf_short} Water Filters on Amazon"
            c1_q = f"{wf} replacement water filter"
            c2_lbl = f"Check {desc_short} Descaler on Amazon"
            c2_q = f"{desc} {brand}"
            c3_lbl = "Check Espresso Cleaning Tablets & Brew Grease on Amazon"
            c3_q = f"{brand} espresso cleaning tablets brew group grease"
            c4_lbl = "Check Milk Frother Cleaner & Whole Bean Coffee on Amazon"
            c4_q = "espresso milk system cleaner whole bean espresso coffee"
        else:
            c1_lbl = f"Check {pf_short} / {wf_short} on Amazon"
            c1_q = f"{brand} {model} filter replacement"
            c2_lbl = f"Check {desc_short} Descaler on Amazon"
            c2_q = f"{desc} {brand}"
            c3_lbl = "Check Coffee Machine Cleaning Tablets & Pods on Amazon"
            c3_q = f"{brand} coffee machine cleaning tablets pods"
            c4_lbl = "Check Burr Coffee Grinder & Digital Scale on Amazon"
            c4_q = "conical burr coffee grinder digital coffee scale"

        checklist = (
            f"1. Remove old {wf} -> 2. Soak new filter 5 mins & insert -> "
            f"3. Mix {desc_short} -> 4. Run descale cycle -> 5. Flush with clean water."
        )

        records.append({
            "slug": slug, "brand": brand, "model": model, "full_name": full,
            "machine_type": mtype, "portafilter_size": pf, "water_filter": wf,
            "descaler_type": desc, "tamper_basket_note": tamper,
            "descaling_interval": desc_int, "filter_interval": filt_int,
            "backflush_protocol": bf, "advisory": adv, "checklist_summary": checklist,
            "cta1_label": c1_lbl, "cta1_query": c1_q,
            "cta2_label": c2_lbl, "cta2_query": c2_q,
            "cta3_label": c3_lbl, "cta3_query": c3_q,
            "cta4_label": c4_lbl, "cta4_query": c4_q,
            "faq_portafilter": f"The {full} uses {pf}. Recommended sizing: {tamper}.",
            "faq_water_filter": f"The {full} takes {wf}, replaced {filt_int.lower()}.",
            "faq_descaler": f"Use {desc} for the {full}. {adv}",
            "faq_maintenance": f"Descale the {full} {desc_int.lower()}. {bf}"
        })
        added += 1

    with open("data/brew_master.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    print(f"Added {added} new machines. Total brew_master.json: {len(records)}")