#!/usr/bin/env python3
"""ECGP dashboard reporting update, Wed Dec 16, 2026.
Sources: FY26_Reporting_Tracker_v4_FINAL_Dec15-1pm.xlsx (phase tabs +
finalization status) and ECGP_FY27_Reporting_Tracker_-_Q1_Benchmarks_FINAL.xlsx
(Benchmarks tab, locked Dec 15, 2026, shown exactly as aligned).
Template-only edit; manifest assets untouched and verified byte-identical.
"""
import json, re, shutil, os

ROOT = os.path.expanduser("~/workspace/repos/ecgp-status")
html = open(f"{ROOT}/index.html", encoding="utf-8").read()
bak = f"{ROOT}/index.html.bak-reporting-20261216"
if not os.path.exists(bak):
    shutil.copyfile(f"{ROOT}/index.html", bak); print("backup:", bak)

m = re.search(r'(<script type="__bundler/manifest">)(.*?)(</script>)', html, re.S)
assert m, "manifest block not found"
manifest = json.loads(m.group(2))  # full parse; syntax error = stop
before = {k: v["data"] for k, v in manifest.items()}
assert len(manifest) == 21, f"expected 21 assets, found {len(manifest)}"

tm = re.search(r'(<script type="__bundler/template">)(.*?)(</script>)', html, re.S)
assert tm, "template block not found"
tpl = json.loads(tm.group(2))

def sub_once(old, new, label):
    global tpl
    c = tpl.count(old)
    assert c == 1, f"{label}: anchor matched {c} times"
    tpl = tpl.replace(old, new); print("edit ok:", label)

# currency note
sub_once(
  "Zone 2 shows Q3 at 100% elapsed, but the board date is 1 December 2026 (Q4); Q4 actuals are loaded for enrolment only (Phases 6 and 7, with Phase 7 year to date). Phase 7 strike data is not yet pulled.",
  "Reporting below is reconciled to the FY26 final tracker (Dec 15, 2026) and the locked FY27 Q1 benchmarks. FY26 year to date is Phases 1–7; Phase 8 is in progress with no actuals yet. Zone 2 still shows the Q3 anchor-table view. Phase 7 strike data is not yet pulled.",
  "currency note")

sub_once('<div style="min-width:1080px;padding:80px 32px 64px;',
         '<div style="min-width:0;max-width:100%;box-sizing:border-box;padding:80px 32px 64px;', "mobile container")
# markup before Zone 1
markup = open(f"{ROOT}/work/reporting_markup.html", encoding="utf-8").read()
anchor = '  <div id="sec-operating"'
sub_once(anchor, markup + anchor, "reporting + YoY markup")

# state defaults
sub_once('demo: false, demoLocked: false };',
         'demo: false, demoLocked: false, repYear: "FY26", repView: "ytd", repPhase: 7, repQuarter: "Q4" };',
         "reporting state")

# nav labels
sub_once('NAV_LABELS = { operating: "Operating",',
         'NAV_LABELS = { reporting: "Reporting", yoy: "Year on Year", operating: "Operating",',
         "nav labels")

# model before renderVals
block = open(f"{ROOT}/work/reporting_block.js", encoding="utf-8").read()
sub_once("  renderVals() {", block + "  renderVals() {", "reporting model")

# expose in renderVals return
sub_once("alertsClear, z2: this.zone2(),",
         "alertsClear, rep: this.repModel(), z2: this.zone2(),",
         "renderVals rep")

enc = json.dumps(tpl, ensure_ascii=False).replace("</", "<\\u002F")
assert json.loads(enc) == tpl
html = html[:tm.start(2)] + enc + html[tm.end(2):]
open(f"{ROOT}/index.html", "w", encoding="utf-8").write(html)
open(f"{ROOT}/work/template_current.html", "w", encoding="utf-8").write(tpl)
print("written: index.html, work/template_current.html")

h2 = open(f"{ROOT}/index.html", encoding="utf-8").read()
man2 = json.loads(re.search(r'<script type="__bundler/manifest">(.*?)</script>', h2, re.S).group(1))
print(f"  manifest parses: {len(man2)} assets"); assert len(man2) == 21
for k, v in before.items(): assert man2[k]["data"] == v, f"asset {k} changed"
print("  all 21 pre-existing assets byte-identical")
tpl2 = json.loads(re.search(r'<script type="__bundler/template">(.*?)</script>', h2, re.S).group(1))
assert tpl2 == tpl
for probe in ["Reporting · FY26 / FY27", "Year on Year", "repModel", "REPORT_PHASES",
              "unique cumulative actual awaiting", "Phases 1–7", "110", "130",
              "benchmarks shown exactly as aligned", "sec-reporting", "sec-yoy"]:
    assert probe in tpl2, f"missing probe: {probe}"
print("  template probes pass\nBUILD COMPLETE")
