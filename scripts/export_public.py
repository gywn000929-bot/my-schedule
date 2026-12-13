"""db_list(as_file) 결과 파일 -> schedule.json (공개용: 메모 제외)
사용: python3 -I scripts/export_public.py <db_list 파일> schedule.json"""
import json, sys, datetime
src, out = sys.argv[1], sys.argv[2]
KEEP = ("title","date","start","end","cat","repeat","bg","task","doneOn")
events = []
for line in open(src, encoding="utf-8"):
    i = line.find("{")
    if i < 0: continue
    try: row = json.loads(line[i:])
    except Exception: continue
    d = row.get("data") or {}
    if not row.get("id") or not d.get("date"): continue
    e = {"id": row["id"]}
    e.update({k: d[k] for k in KEEP if k in d})
    events.append(e)
events.sort(key=lambda e: (e["date"], e.get("start","")))
kst = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=9)
json.dump({"updated": kst.strftime("%m/%d %H:%M"), "events": events}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(events), "events")
