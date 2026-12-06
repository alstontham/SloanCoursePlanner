import openpyxl, sys, json, re, collections
CERTS = ["Business Analytics","Digital Product Management","Enterprise Management","Finance","Healthcare","Sustainability","E & I"]
DAYS = {"M":0,"T":1,"W":2,"Th":3,"F":4}
def tmin(s, suffix):
    m = re.fullmatch(r'(\d{1,2})(?::(\d\d))?(am|pm)?', s)
    h, mi, suf = int(m[1]), int(m[2] or 0), m[3] or suffix
    if suf == 'pm' and h != 12: h += 12
    if suf == 'am' and h == 12: h = 0
    return h*60+mi, bool(m[3])
def parse_times(s):
    out = []
    for d, a, b in re.findall(r'\b(Th|M|T|W|F) (\S+?)-(\S+?(?:am|pm))', s or ''):
        e, _ = tmin(b, None); suf = b[-2:]
        st, explicit = tmin(a, suf)
        if not explicit and st > e: st -= 12*60
        out.append({"d": DAYS[d], "s": st, "e": e})
    return out
wb = openpyxl.load_workbook(sys.argv[1]); rows = list(wb.active.iter_rows(values_only=True))
hdr = rows[0]; courses = collections.OrderedDict()
for r in rows[1:]:
    rec = dict(zip(hdr, r))
    if not rec['Num / Sec']: continue
    parts = rec['Num / Sec'].split(); num, sec = " ".join(parts[:-1]), parts[-1]
    cert_s = rec['Certificate'] or ''; certs = [c for c in CERTS if c in cert_s]
    leftover = cert_s
    for c in certs: leftover = leftover.replace(c, '')
    assert not leftover.strip(), cert_s
    u = rec['Units']
    is_rec = sec.endswith('rec') or sec == 'lab'
    c = courses.setdefault(num, {"num": num, "name": rec['Course Name'], "lecs": [], "recs": []})
    entry = {"sec": sec, "rest": rec['Rest.'] or '', "half": rec['Half'] or '', "units": u if isinstance(u,int) else (u or ''),
             "certs": certs, "raw": rec['Meeting Times'] or '', "times": parse_times(rec['Meeting Times']), "fac": rec['Faculty'] or '', "name": rec['Course Name']}
    (c["recs"] if is_rec else c["lecs"]).append(entry)
bad = [c['num'] for c in courses.values() if not c['lecs']]
print("no-lecture courses:", bad, file=sys.stderr)
for c in courses.values():
    if not c['lecs']: c['lecs'], c['recs'] = c['recs'], []
json.dump(list(courses.values()), open(sys.argv[2], 'w'), separators=(',',':'))
print(len(courses), "courses", file=sys.stderr)
# sanity
for c in courses.values():
    for s in c['lecs']+c['recs']:
        if s['raw'] and len(s['times']) != len(re.findall(r'\b(Th|M|T|W|F) ', s['raw'])): print("PARSE?", s['raw'], file=sys.stderr)
        for t in s['times']:
            if not (7*60 <= t['s'] < t['e'] <= 22*60): print("ODD", c['num'], s['raw'], t, file=sys.stderr)
