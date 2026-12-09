import json
import os
import re
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta

KOBO_TOKEN = os.environ["KOBO_TOKEN"]
AGRI_UID = "a9nAazmFVfZwZpB8iESrT9"
ANIMAL_UID = "axYPpMXdtAHSX6ouKMbMVa"

AGRI_TARGETS = [
    {"user": "احمد محمد كرامة بن قفلة", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "احمد محمد العبد", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "باسم سالم عقيل", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "بدر محمد حيدرة", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "جواد عبد الرحمن قائد", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "حيدرة منصور حيدرة", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "سعيدة الاكوع", "target": 20, "dist": "زنجبار - أبين"},
    {"user": "عبد القادر خضر السميطي", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "علي احمد الجبيلي", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "علي محفوظ مشرع", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "عماد صالح صومل", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "فتحي علي ابوراس", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "محفوظ الدقيل", "target": 30, "dist": "زنجبار - أبين"},
    {"user": "مياس علوي القديري", "target": 20, "dist": "زنجبار - أبين"},
    {"user": "احمد بارجيب", "target": 26, "dist": "تريم - حضرموت"},
    {"user": "سالم باخريصه", "target": 23, "dist": "تريم - حضرموت"},
    {"user": "صبري باحريش", "target": 25, "dist": "تريم - حضرموت"},
    {"user": "عبدالله بن محفوظ", "target": 24, "dist": "تريم - حضرموت"},
    {"user": "عمر التمور", "target": 24, "dist": "تريم - حضرموت"},
    {"user": "لطفي باجهام", "target": 23, "dist": "تريم - حضرموت"},
    {"user": "يعقوب بامعبد", "target": 21, "dist": "تريم - حضرموت"},
    {"user": "إبراهيم علي السمين", "target": 23, "dist": "سيئون - حضرموت"},
    {"user": "امين ابوبكرعيديد", "target": 24, "dist": "سيئون - حضرموت"},
    {"user": "حسني عبدالمولى بازمول", "target": 23, "dist": "سيئون - حضرموت"},
    {"user": "رشيد سعيد مبارك باصحيح", "target": 23, "dist": "سيئون - حضرموت"},
    {"user": "فهمي سعيد حماد", "target": 24, "dist": "سيئون - حضرموت"},
    {"user": "ماجد علي دويداء", "target": 23, "dist": "سيئون - حضرموت"},
    {"user": "مبروك الزبيري", "target": 24, "dist": "سيئون - حضرموت"},
    {"user": "احمد عبدالله عبدربه الفجغمي", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "حسين علي محمد عصيم", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "خالد محمد ناصر السيفي", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "دليل احمد قاسم سبولان", "target": 33, "dist": "مأرب الوادي - مأرب"},
    {"user": "عبدالوهاب السبئي", "target": 32, "dist": "مأرب الوادي - مأرب"},
    {"user": "عبدالله حسن احمد وعه", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "عبدالله علي احمد قاسم منيف", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "عبدالله قايد أبو عسكر اصبع", "target": 30, "dist": "مأرب الوادي - مأرب"},
    {"user": "علي حسين احمد الشليف", "target": 32, "dist": "مأرب الوادي - مأرب"},
    {"user": "فجاس سعيد الاعذال", "target": 33, "dist": "مأرب الوادي - مأرب"},
    {"user": "مرعي ناصر محسن كريشان", "target": 32, "dist": "مأرب الوادي - مأرب"},
    {"user": "ناجي علي عبدالله التركي", "target": 30, "dist": "مأرب الوادي - مأرب"},
]

ANIMAL_TARGETS = [
    {"user": "امين احمد كدة", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "سالم صالح هادي دوشن", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "علي ناصر جابر", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "عيدروس عمر نسير", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "مبارك احمد عبد الله", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "محسن سالم بدو", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "ناصر محمد جحلان", "target": 50, "dist": "زنجبار - أبين"},
    {"user": "ابراهيم حيمديه", "target": 58, "dist": "تريم - حضرموت"},
    {"user": "عارف رجب عاشور بامزروع", "target": 57, "dist": "تريم - حضرموت"},
    {"user": "عبدالله فرج عبدالله مؤمن", "target": 60, "dist": "تريم - حضرموت"},
    {"user": "امين خميس بن ناصر", "target": 58, "dist": "سيئون - حضرموت"},
    {"user": "عثمان عاشور بن عبود", "target": 58, "dist": "سيئون - حضرموت"},
    {"user": "ناصر عامر عبدالله العامري", "target": 59, "dist": "سيئون - حضرموت"},
    {"user": "احمد عبدالله حسين الرشيدي", "target": 40, "dist": "مأرب الوادي - مأرب"},
    {"user": "احمد محمد ناصر مفتاح", "target": 40, "dist": "مأرب الوادي - مأرب"},
    {"user": "حزام عبدالله محمد الحاصبي", "target": 50, "dist": "مأرب الوادي - مأرب"},
    {"user": "عبدالمجيد قاسم احمد", "target": 50, "dist": "مأرب الوادي - مأرب"},
    {"user": "عدنان قاسم احمد الحاصبي", "target": 50, "dist": "مأرب الوادي - مأرب"},
    {"user": "علي قاسم احمد بحيبح", "target": 40, "dist": "مأرب الوادي - مأرب"},
    {"user": "محمد احمد صالح الحليسي", "target": 50, "dist": "مأرب الوادي - مأرب"},
    {"user": "محمد عبدربه عوض عيشان", "target": 40, "dist": "مأرب الوادي - مأرب"},
    {"user": "مهاء مقبل سعيد مسعد بحيبح", "target": 40, "dist": "مأرب الوادي - مأرب"},
]


def norm_ar(s: str) -> str:
    s = re.sub(r"[.\u060C\s]+", " ", s or "").strip()
    return s.replace("ة", "ه").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي")


DIST_MAP = {
    "zingibar": "زنجبار - أبين",
    "tarim": "تريم - حضرموت",
    "seiyun": "سيئون - حضرموت",
    "marib_alwadi": "مأرب الوادي - مأرب",
}


def safe_num(val):
    if val is None or str(val).strip() == "":
        return None
    try:
        return float(str(val).strip())
    except ValueError:
        return None


def map_agri(gov: str, raw: str):
    k = norm_ar(raw)
    if gov == "abyan":
        rules = [
            (r"علي محفوظ", "علي محفوظ مشرع"),
            (r"^(بدر|يدر)\s*محمد\s*حيدره", "بدر محمد حيدرة"),
            (r"احمد محمد كرامه", "احمد محمد كرامة بن قفلة"),
            (r"عبدالقادر خضر", "عبد القادر خضر السميطي"),
            (r"^(باسم|ياسم) سالم عبدالله", "باسم سالم عقيل"),
            (r"حيدره منصور حيدره", "حيدرة منصور حيدرة"),
            (r"سعيده علي فرج", "سعيدة الاكوع"),
            (r"جواد عبد\s*الرحمن قائد", "جواد عبد الرحمن قائد"),
            (r"مياس علوي حسن القديري", "مياس علوي القديري"),
            (r"محفوظ عوض", "محفوظ الدقيل"),
            (r"عماد صالح صومل عطاء", "عماد صالح صومل"),
            (r"علي احمد منذوق", "علي احمد الجبيلي"),
            (r"فتحي علي عبدالله ابوراس", "فتحي علي ابوراس"),
            (r"ا?احمد\s*م[حج][مك]د\s*(ال|ا?ا?)عبد", "احمد محمد العبد"),
        ]
    elif gov == "hadramout":
        rules = [
            (r"ماجد علي محمد دويداء", "ماجد علي دويداء"),
            (r"رشيد سعيد مبارك باصحيح", "رشيد سعيد مبارك باصحيح"),
            (r"ابراهيم علي.*السمين", "إبراهيم علي السمين"),
            (r"صبري محفوظ", "صبري باحريش"),
            (r"امين.*عبدالله عيديد", "امين ابوبكرعيديد"),
            (r"فهمي سعيد هادي حماد", "فهمي سعيد حماد"),
            (r"سالم كرامه حميد باخريصه", "سالم باخريصه"),
            (r"مبروك\s*عبد\s*الزبيري", "مبروك الزبيري"),
            (r"لطفي برك سالم باجهام", "لطفي باجهام"),
            (r"عمر كرامه سعيد التمور", "عمر التمور"),
            (r"احمد محفوظ خميس بارجيب", "احمد بارجيب"),
            (r"عبدالله.*محفوظ", "عبدالله بن محفوظ"),
            (r"حسني عبدالمولي هادي بازمول", "حسني عبدالمولى بازمول"),
            (r"يعقوب سعيد سالم", "يعقوب بامعبد"),
        ]
    elif gov == "marib":
        rules = [
            (r"حسين علي محمد عصيم", "حسين علي محمد عصيم"),
            (r"علي حسين احمد الشليف", "علي حسين احمد الشليف"),
            (r"عبدالله علي احمد.*منيف", "عبدالله علي احمد قاسم منيف"),
            (r"احمد\s*عبد\s*الله", "احمد عبدالله عبدربه الفجغمي"),
            (r"ناجي علي عبدالله التركي", "ناجي علي عبدالله التركي"),
            (r"مرعي ناصر محسن كريشان", "مرعي ناصر محسن كريشان"),
            (r"فجاس سعيد سالم|فجاس السيفي", "فجاس سعيد الاعذال"),
            (r"عبدالله قايد عسكر ابواصبع", "عبدالله قايد أبو عسكر اصبع"),
            (r"دليل احمد قاسم سبولان", "دليل احمد قاسم سبولان"),
            (r"عبدالله حسن احمد حسن وعه", "عبدالله حسن احمد وعه"),
            (r"خالد محمد ناصر.*السيفي", "خالد محمد ناصر السيفي"),
            (r"عبد\s*الوهاب", "عبدالوهاب السبئي"),
        ]
    else:
        return None
    for pat, name in rules:
        if re.search(pat, k):
            return name
    return None


def map_animal(dist: str, raw: str):
    k = norm_ar(raw)
    if dist == "tarim":
        rules = [
            (r"ابراهيم حيمديه", "ابراهيم حيمديه"),
            (r"عارف رجب عاشور بامزروع", "عارف رجب عاشور بامزروع"),
            (r"عبدالله فرج عبدالله مؤمن", "عبدالله فرج عبدالله مؤمن"),
        ]
    elif dist == "zingibar":
        rules = [
            (r"امين احمد كد[هة]", "امين احمد كدة"),
            (r"سالم صالح هادي", "سالم صالح هادي دوشن"),
            (r"علي\s*ناصر\s*جابر", "علي ناصر جابر"),
            (r"عيدروس عمر.*نس(ي|ب)ر", "عيدروس عمر نسير"),
            (r"(امبارك|مبارك) احمد عبد\s*الله", "مبارك احمد عبد الله"),
            (r"محسن سالم.*بدو", "محسن سالم بدو"),
            (r"^(ناصر|نتصر) محمد.*جحلان", "ناصر محمد جحلان"),
        ]
    elif dist == "seiyun":
        rules = [
            (r"امين.*بن ناصر", "امين خميس بن ناصر"),
            (r"عثمان عاشور", "عثمان عاشور بن عبود"),
            (r"ناصر عامر عبدالله العامري", "ناصر عامر عبدالله العامري"),
        ]
    elif dist == "marib_alwadi":
        rules = [
            (r"احمد عبدالله حسين الرشيدي", "احمد عبدالله حسين الرشيدي"),
            (r"احمد محمد ناصر مفتاح", "احمد محمد ناصر مفتاح"),
            (r"حزام عبدالله محمد الحاصبي", "حزام عبدالله محمد الحاصبي"),
            (r"عبد\s*المجيد قاسم احمد", "عبدالمجيد قاسم احمد"),
            (r"عدنان قاسم احمد الحاصبي", "عدنان قاسم احمد الحاصبي"),
            (r"^علي قاسم", "علي قاسم احمد بحيبح"),
            (r"محمد احمد صالح الحليسي", "محمد احمد صالح الحليسي"),
            (r"محمد\s*عبدربه عوض عيشان", "محمد عبدربه عوض عيشان"),
            (r"مها.*مقبل سعيد", "مهاء مقبل سعيد مسعد بحيبح"),
        ]
    else:
        return None
    for pat, name in rules:
        if re.search(pat, k):
            return name
    return None


def fetch_all(uid: str, fields: list):
    all_rows = []
    start = 0
    limit = 1000
    fields_param = urllib.parse.quote(json.dumps(fields, separators=(",", ":")))
    while True:
        url = f"https://kf.kobotoolbox.org/api/v2/assets/{uid}/data/?fields={fields_param}&limit={limit}&start={start}&format=json"
        req = urllib.request.Request(url, headers={"Authorization": f"Token {KOBO_TOKEN}"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        all_rows.extend(data.get("results", []))
        if not data.get("next"):
            break
        start += limit
    return all_rows


def main():
    agri_raw = fetch_all(AGRI_UID, [
        "_id", "_submission_time", "_validation_status",
        "consultant_info/governorate", "consultant_info/district", "consultant_info/consultant_name",
        "__002", "beneficiary_info/farmer_name", "beneficiary_info/age", "_56465", "group_gr2rs78/__005", "group_gr2rs78/__007", "__038", "__040", "__041",
        "group_gr2rs78/__008", "group_gr2rs78/__009", "group_gr2rs78/_878654654", "group_gr2rs78/__010", "group_gr2rs78/__011",
        "group_gr2rs78/__012", "group_gr2rs78/__013", "group_gr2rs78/__014", "group_gr2rs78/__015", "group_gr2rs78/__016", "group_gr2rs78/__017",
        "group_ut3rl41/__033", "group_ut3rl41/__034", "group_ut3rl41/__035", "group_ut3rl41/__036"
    ])
    animal_raw = fetch_all(ANIMAL_UID, [
        "_id", "_submission_time", "_validation_status",
        "consultant_info/district", "consultant_info/consultant_name",
        "_7896", "beneficiary_info/farmer_name", "beneficiary_info/age",
        "intervention_info/intervention_type",
        "tasmeen_group/sheep_count_buy", "tasmeen_group/avg_buy_price", "tasmeen_group/avg_sell_price", "tasmeen_group/dead_sheep_tasmeen",
        "tarbiya_group/sheep_count_start", "tarbiya_group/newborn_count", "tarbiya_group/milk_qty", "tarbiya_group/dead_sheep_tarbiya",
        "management_info/revenue_before", "management_info/revenue_after", "management_info/permanent_workers", "management_info/seasonal_workers"
    ])

    agri_dist = {t["user"]: t["dist"] for t in AGRI_TARGETS}
    animal_dist = {t["user"]: t["dist"] for t in ANIMAL_TARGETS}

    alerts = []

    def add_alert(form_t, uid, rid, dist, cons, stage, farmer, field, val, reason, sev, dt):
        alerts.append({
            "form": form_t, "uid": uid, "id": rid, "dist": dist, "cons": cons,
            "stage": stage, "farmer": farmer, "field": field, "val": val,
            "reason": reason, "sev": sev, "dt": dt
        })

    def check_farmer_name(form_t, uid, rid, dist, cons, stage, farmer, dt):
        if not farmer:
            add_alert(form_t, uid, rid, dist, cons, stage, "-", "اسم المستفيد", "(فارغ)", "اسم المستفيد غير مكتمل (أحادي/ثنائي أو يحتوي أرقاماً)", "عالي", dt)
            return
        words = farmer.split()
        has_digits = bool(re.search(r"[\d\u0660-\u0669]", farmer))
        is_too_short = (len(words) == 1 and len(farmer) < 12) or (len(words) == 2 and len(farmer.replace(" ", "")) < 12)
        if has_digits or is_too_short:
            add_alert(form_t, uid, rid, dist, cons, stage, farmer, "اسم المستفيد", farmer, "اسم المستفيد غير مكتمل (أحادي/ثنائي أو يحتوي أرقاماً)", "متوسط", dt)

    crop_rules = [
        ("group_gr2rs78/__008", "كمية الذرة المستلمة", 10.0),
        ("group_gr2rs78/__010", "كمية الذرة المستلمة", 10.0),
        ("group_gr2rs78/__009", "كمية اللوبيا المستلمة", 10.0),
        ("group_gr2rs78/_878654654", "كمية الدخن المستلمة", 5.0),
        ("group_gr2rs78/__011", "كمية السمسم المستلمة", 5.0),
        ("group_gr2rs78/__012", "كمية الباميا المستلمة", None),
        ("group_gr2rs78/__013", "كمية البصل المستلمة", 0.5),
        ("group_gr2rs78/__014", "كمية الطماطم المستلمة", 2800.0),
        ("group_gr2rs78/__015", "كمية الفلفل الحار المستلمة", 2800.0),
        ("group_gr2rs78/__016", "كمية الكوسا المستلمة", 0.45),
        ("group_gr2rs78/__017", "كمية البونيكام المستلمة", 0.25),
    ]

    agri_rows = []
    for r in agri_raw:
        vs = (r.get("_validation_status") or {}).get("uid", "")
        if vs == "validation_status_not_approved":
            continue
        gov = str(r.get("consultant_info/governorate", ""))
        dc = str(r.get("consultant_info/district", ""))
        raw_c = str(r.get("consultant_info/consultant_name", ""))
        c = map_agri(gov, raw_c)
        st_code = str(r.get("__002", ""))
        st_num = 1 if st_code == "/" else (2 if st_code == "*" else (3 if st_code == "-" else 0))
        dt = str(r.get("_submission_time", ""))[:10]
        name = re.sub(r"\s+", " ", str(r.get("beneficiary_info/farmer_name", ""))).strip()

        if c and st_num != 0:
            crop_code = str(r.get("group_gr2rs78/__005", ""))
            crop = {"__": "حبوب", "__1": "خضروات", "__2": "أعلاف"}.get(crop_code, "-")
            area = str(r.get("__038", "") or "")
            info = f"{crop} ({area} م²)" if area else crop
            agri_rows.append({"c": c, "d": agri_dist[c], "s": st_num, "n": name, "info": info, "dt": dt})

        # DQA checks for agri
        dqa_dist = DIST_MAP.get(dc, dc)
        dqa_cons = c or raw_c.strip()
        dqa_stage = {"/": "المرحلة 1", "*": "المرحلة 2", "-": "المرحلة 3"}.get(st_code, "غير محدد")
        check_farmer_name("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, dt)

        for col, lbl, exp in crop_rules:
            raw_q = r.get(col)
            if raw_q is None or str(raw_q).strip() == "":
                continue
            target_q = (1.0 if gov == "marib" else 2.0) if exp is None else exp
            num_q = safe_num(raw_q)
            if num_q is None or abs(num_q - target_q) > 0.001:
                add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, lbl, str(raw_q).strip(), f"كمية غير مطابقة للمعتمد (المفترض {target_q:g})", "متوسط", dt)

        if str(r.get("_56465", "")) == "AUTOMATIC54654":
            raw_area = r.get("__038")
            area_v = safe_num(raw_area)
            is_onion = ("__2" in str(r.get("group_gr2rs78/__007", "") or "").split()) or bool(str(r.get("group_gr2rs78/__013", "") or "").strip())
            min_area = 700 if is_onion else 1000
            if area_v is not None:
                if 0 < area_v < min_area:
                    add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "المساحة بالمتر المربع", f"{area_v:g} م²", f"مساحة صغيرة جداً (< {min_area} م²)", "عالي", dt)
                elif area_v > 20000:
                    add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "المساحة بالمتر المربع", f"{area_v:g} م²", "مساحة كبيرة جداً (> 20,000 م²)", "عالي", dt)
            elif raw_area and str(raw_area).strip():
                add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "المساحة بالمتر المربع", str(raw_area), "قيمة غير رقمية في المساحة", "متوسط", dt)

            pw = safe_num(r.get("__040"))
            sw = safe_num(r.get("__041"))
            if pw is not None and pw > 20:
                add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "العمالة الثابتة", f"{pw:g}", "عدد عمالة ثابتة مرتفع جداً (> 20)", "متوسط", dt)
            if sw is not None and sw > 30:
                add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "العمالة الموسمية", f"{sw:g}", "عدد عمالة موسمية مرتفع جداً (> 30)", "متوسط", dt)

            if st_code == "-":
                q33 = safe_num(r.get("group_ut3rl41/__033"))
                rev35 = safe_num(r.get("group_ut3rl41/__035"))
                if q33 is not None and q33 > 50000:
                    add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "كمية الحصاد", f"{q33:g}", "كمية حصاد مبالغ فيها (> 50,000)", "عالي", dt)
                if rev35 is not None and rev35 > 50000000:
                    add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "عائد الحصاد", f"{rev35:g}", "مبلغ عائد ضخم جداً (> 50 مليون)", "عالي", dt)

        if st_code == "/":
            age = safe_num(r.get("beneficiary_info/age"))
            if age is not None and (age < 16 or age >= 100):
                add_alert("زراعي", AGRI_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "العمر", f"{age:g}", "عمر غير منطقي (أقل من 16 أو 3 أرقام)", "متوسط", dt)

    animal_rows = []
    for r in animal_raw:
        vs = (r.get("_validation_status") or {}).get("uid", "")
        if vs == "validation_status_not_approved":
            continue
        dc = str(r.get("consultant_info/district", ""))
        raw_c = str(r.get("consultant_info/consultant_name", ""))
        c = map_animal(dc, raw_c)
        nz = str(r.get("_7896", ""))
        st_num = 1 if nz == "AUTOMA25TIC" else (2 if nz == "AUTO5MATIC" else (3 if nz == "AUTO98MATIC" else 0))
        dt = str(r.get("_submission_time", ""))[:10]
        name = re.sub(r"\s+", " ", str(r.get("beneficiary_info/farmer_name", ""))).strip()

        if c and st_num != 0:
            itype = str(r.get("intervention_info/intervention_type", ""))
            act = "تسمين" if itype in ("tasmeen", "fattening") else ("تربية" if itype in ("tarbiya", "breeding") else "ثروة حيوانية")
            sc = str(r.get("tasmeen_group/sheep_count_buy") or r.get("tarbiya_group/sheep_count_start") or "")
            info = f"{act} ({sc} رأس)" if sc else act
            animal_rows.append({"c": c, "d": animal_dist[c], "s": st_num, "n": name, "info": info, "dt": dt})

        # DQA checks for animal
        dqa_dist = DIST_MAP.get(dc, dc)
        dqa_cons = c or raw_c.strip()
        dqa_stage = {"AUTOMA25TIC": "النزول 1", "AUTO5MATIC": "النزول 2", "AUTO98MATIC": "النزول 3"}.get(nz, "غير محدد")
        check_farmer_name("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, dt)

        sb = safe_num(r.get("tasmeen_group/sheep_count_buy"))
        ss = safe_num(r.get("tarbiya_group/sheep_count_start"))
        if sb is not None and (sb < 5 or sb > 35):
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "أغنام التسمين (شراء)", f"{sb:g}", "عدد أغنام خارج النطاق (5–35)", "عالي", dt)
        if ss is not None and (ss < 5 or ss > 35):
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "أغنام التربية (بدء)", f"{ss:g}", "عدد أغنام خارج النطاق (5–35)", "عالي", dt)

        nb = safe_num(r.get("tarbiya_group/newborn_count"))
        if nb is not None and nb > 15:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "عدد المواليد", f"{nb:g}", "عدد مواليد غير منطقي (> 15)", "عالي", dt)

        dtas = safe_num(r.get("tasmeen_group/dead_sheep_tasmeen"))
        dtar = safe_num(r.get("tarbiya_group/dead_sheep_tarbiya"))
        if dtas is not None and dtas > 10:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "النفوق (تسمين)", f"{dtas:g}", "عدد نفوق مرتفع جداً (> 10)", "عالي", dt)
        if dtar is not None and dtar > 10:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "النفوق (تربية)", f"{dtar:g}", "عدد نفوق مرتفع جداً (> 10)", "عالي", dt)

        bp = safe_num(r.get("tasmeen_group/avg_buy_price"))
        sp = safe_num(r.get("tasmeen_group/avg_sell_price"))
        if bp is not None and bp > 0 and (bp < 20000 or bp > 500000):
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "متوسط سعر الشراء", f"{bp:g}", "سعر غير منطقي (خارج 20 ألف – 500 ألف)", "عالي", dt)
        if sp is not None and sp > 0 and (sp < 20000 or sp > 700000):
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "متوسط سعر البيع", f"{sp:g}", "سعر غير منطقي (خارج 20 ألف – 700 ألف)", "عالي", dt)

        milk = safe_num(r.get("tarbiya_group/milk_qty"))
        if milk is not None and milk > 200:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "كمية الحليب", f"{milk:g}", "كمية حليب مبالغ فيها (> 200)", "متوسط", dt)

        rb = safe_num(r.get("management_info/revenue_before"))
        ra = safe_num(r.get("management_info/revenue_after"))
        if rb is not None and rb > 50000000:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "الإيراد قبل التدخل", f"{rb:g}", "مبلغ مبالغ فيه (> 50 مليون)", "عالي", dt)
        if ra is not None and ra > 50000000:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "الإيراد بعد التدخل", f"{ra:g}", "مبلغ مبالغ فيه (> 50 مليون)", "عالي", dt)

        pw_a = safe_num(r.get("management_info/permanent_workers"))
        sw_a = safe_num(r.get("management_info/seasonal_workers"))
        if pw_a is not None and pw_a > 20:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "عمالة ثابتة", f"{pw_a:g}", "عدد عمالة ثابتة مرتفع جداً (> 20)", "متوسط", dt)
        if sw_a is not None and sw_a > 30:
            add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "عمالة موسمية", f"{sw_a:g}", "عدد عمالة موسمية مرتفع جداً (> 30)", "متوسط", dt)

        if nz == "AUTOMA25TIC":
            age = safe_num(r.get("beneficiary_info/age"))
            if age is not None and (age < 16 or age >= 100):
                add_alert("حيواني", ANIMAL_UID, r["_id"], dqa_dist, dqa_cons, dqa_stage, name, "العمر", f"{age:g}", "عمر غير منطقي (أقل من 16 أو 3 أرقام)", "متوسط", dt)

    yemen_tz = timezone(timedelta(hours=3))
    gen_at = datetime.now(yemen_tz).strftime("%Y-%m-%d %H:%M")
    payload = {
        "generatedAt": gen_at,
        "agri": {"targets": AGRI_TARGETS, "rows": agri_rows},
        "animal": {"targets": ANIMAL_TARGETS, "rows": animal_rows},
        "dqa": {
            "generatedAt": gen_at,
            "totalAgri": len(agri_raw),
            "totalAnimal": len(animal_raw),
            "alerts": alerts,
        },
    }

    with open("template.html", "r", encoding="utf-8") as f:
        tpl = f.read()

    out_html = tpl.replace("__PORTAL_DATA_JSON__", json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(out_html)
    print(f"Updated index.html: {len(agri_rows)} agri, {len(animal_rows)} animal, {len(alerts)} dqa alerts")


if __name__ == "__main__":
    main()
