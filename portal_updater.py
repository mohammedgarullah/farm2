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
    {"user": "احمد كرامة بن قفلة", "target": 30, "dist": "زنجبار - أبين"},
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


def map_agri(gov: str, raw: str):
    k = norm_ar(raw)
    if gov == "abyan":
        rules = [
            (r"علي محفوظ", "علي محفوظ مشرع"),
            (r"^(بدر|يدر)\s*محمد\s*حيدره", "بدر محمد حيدرة"),
            (r"احمد محمد كرامه", "احمد كرامة بن قفلة"),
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
            (r"خالد محمد ناصر السيفي", "خالد محمد ناصر السيفي"),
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
        "consultant_info/governorate", "consultant_info/consultant_name",
        "__002", "beneficiary_info/farmer_name", "group_gr2rs78/__005", "__038"
    ])
    animal_raw = fetch_all(ANIMAL_UID, [
        "_id", "_submission_time", "_validation_status",
        "consultant_info/district", "consultant_info/consultant_name",
        "_7896", "beneficiary_info/farmer_name",
        "intervention_info/intervention_type", "tasmeen_group/sheep_count_buy", "tarbiya_group/sheep_count_start"
    ])

    agri_dist = {t["user"]: t["dist"] for t in AGRI_TARGETS}
    animal_dist = {t["user"]: t["dist"] for t in ANIMAL_TARGETS}

    agri_rows = []
    for r in agri_raw:
        vs = (r.get("_validation_status") or {}).get("uid", "")
        if vs == "validation_status_not_approved":
            continue
        c = map_agri(str(r.get("consultant_info/governorate", "")), str(r.get("consultant_info/consultant_name", "")))
        if not c:
            continue
        st_code = str(r.get("__002", ""))
        st_num = 1 if st_code == "/" else (2 if st_code == "*" else (3 if st_code == "-" else 0))
        if st_num == 0:
            continue
        crop_code = str(r.get("group_gr2rs78/__005", ""))
        crop = {"__": "حبوب", "__1": "خضروات", "__2": "أعلاف"}.get(crop_code, "-")
        area = str(r.get("__038", "") or "")
        info = f"{crop} ({area} م²)" if area else crop
        dt = str(r.get("_submission_time", ""))[:10]
        name = re.sub(r"\s+", " ", str(r.get("beneficiary_info/farmer_name", ""))).strip()
        agri_rows.append({"c": c, "d": agri_dist[c], "s": st_num, "n": name, "info": info, "dt": dt})

    animal_rows = []
    for r in animal_raw:
        vs = (r.get("_validation_status") or {}).get("uid", "")
        if vs == "validation_status_not_approved":
            continue
        c = map_animal(str(r.get("consultant_info/district", "")), str(r.get("consultant_info/consultant_name", "")))
        if not c:
            continue
        nz = str(r.get("_7896", ""))
        st_num = 1 if nz == "AUTOMA25TIC" else (2 if nz == "AUTO5MATIC" else (3 if nz == "AUTO98MATIC" else 0))
        if st_num == 0:
            continue
        itype = str(r.get("intervention_info/intervention_type", ""))
        act = "تسمين" if itype in ("tasmeen", "fattening") else ("تربية" if itype in ("tarbiya", "breeding") else "ثروة حيوانية")
        sc = str(r.get("tasmeen_group/sheep_count_buy") or r.get("tarbiya_group/sheep_count_start") or "")
        info = f"{act} ({sc} رأس)" if sc else act
        dt = str(r.get("_submission_time", ""))[:10]
        name = re.sub(r"\s+", " ", str(r.get("beneficiary_info/farmer_name", ""))).strip()
        animal_rows.append({"c": c, "d": animal_dist[c], "s": st_num, "n": name, "info": info, "dt": dt})

    yemen_tz = timezone(timedelta(hours=3))
    payload = {
        "generatedAt": datetime.now(yemen_tz).strftime("%Y-%m-%d %H:%M"),
        "agri": {"targets": AGRI_TARGETS, "rows": agri_rows},
        "animal": {"targets": ANIMAL_TARGETS, "rows": animal_rows},
    }

    with open("template.html", "r", encoding="utf-8") as f:
        tpl = f.read()

    out_html = tpl.replace("__PORTAL_DATA_JSON__", json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(out_html)
    print(f"Updated index.html: {len(agri_rows)} agri, {len(animal_rows)} animal")


if __name__ == "__main__":
    main()
