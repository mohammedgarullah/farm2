import json
import os
import re
import urllib.request

KOBO_TOKEN = os.environ.get("KOBO_TOKEN", "").strip()
FORM_UID = "af9jiLgjZeVaGSjHNQ8Tcs"
HTML_FILE = "exhibition.html"

ASSIGNEE_MAP = {
    "emad": "م. عماد بامؤمن",
    "saleh": "صالح باقالقل",
    "mousa": "م. موسى العيدروس",
    "mohammed": "محمد جار الله",
    "wajdi": "وجدي بامؤمن",
    "mahmoud": "محمود بن حمده",
    "mutee": "مطيع باحارثة",
    "musab": "مصعب حميدة",
}

def main():
    if not KOBO_TOKEN:
        print("KOBO_TOKEN not set; skipping exhibition sync.")
        return
    if not os.path.exists(HTML_FILE):
        print(f"{HTML_FILE} not found; skipping.")
        return

    url = f"https://kf.kobotoolbox.org/api/v2/assets/{FORM_UID}/data/?format=json"
    req = urllib.request.Request(url, headers={"Authorization": f"Token {KOBO_TOKEN}"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    kobo_tasks = []
    for sub in data.get("results", []):
        raw_num = str(sub.get("meeting_number", "")).strip()
        if raw_num == "other" and sub.get("meeting_number_other"):
            try:
                m_num = int(sub["meeting_number_other"])
            except Exception:
                m_num = 99
        elif raw_num.isdigit():
            m_num = int(raw_num)
        else:
            m_num = 99

        m_date = str(sub.get("meeting_date") or "")
        m_label = f"المحضر {m_num}"

        tasks = sub.get("tasks_repeat") or []
        for idx, t in enumerate(tasks, start=1):
            title = str(t.get("tasks_repeat/task_title") or "").strip()
            if not title:
                continue

            a_code = str(t.get("tasks_repeat/assignee") or "").strip()
            if a_code in ("other", "joint_team"):
                assignee = str(t.get("tasks_repeat/assignee_other") or a_code).strip()
            else:
                assignee = ASSIGNEE_MAP.get(a_code, a_code)

            d_type = str(t.get("tasks_repeat/deadline_type") or "").strip()
            d_date = str(t.get("tasks_repeat/deadline_date") or "").strip()
            deadline = "continuous"
            deadline_text = "مستمر"

            if d_type == "specific_date" and d_date:
                deadline = d_date
                parts = d_date.split("-")
                deadline_text = f"{parts[2]}/{parts[1]}/{parts[0]}" if len(parts) == 3 else d_date
            elif d_type == "same_day":
                deadline = m_date
                deadline_text = "فوري (نفس اليوم)"
            elif d_type == "next_week":
                deadline = "next-week"
                deadline_text = "الأسبوع المقبل"

            doc_note = str(t.get("tasks_repeat/task_notes") or "").strip()
            kobo_tasks.append({
                "id": f"kobo-{sub.get('_id')}-{idx}",
                "meeting": m_num,
                "meetingLabel": m_label,
                "meetingDate": m_date,
                "num": str(idx),
                "title": title,
                "assignee": assignee,
                "deadline": deadline,
                "deadlineText": deadline_text,
                "docNote": doc_note,
            })

    with open(HTML_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    kobo_json = json.dumps(kobo_tasks, ensure_ascii=False, separators=(",", ":"))
    pattern = re.compile(r"/\* KOBO_TASKS_START \*/.*?/\* KOBO_TASKS_END \*/", re.DOTALL)
    replacement = f"/* KOBO_TASKS_START */\n  const KOBO_TASKS = {kobo_json};\n  /* KOBO_TASKS_END */"
    new_html = pattern.sub(replacement, html, count=1)

    if new_html != html:
        with open(HTML_FILE, "w", encoding="utf-8") as f:
            f.write(new_html)
        print(f"Updated {HTML_FILE} with {len(kobo_tasks)} Kobo tasks.")
    else:
        print(f"No changes in {HTML_FILE} ({len(kobo_tasks)} Kobo tasks).")

if __name__ == "__main__":
    main()
