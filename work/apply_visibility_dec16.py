import json,re,shutil,os
ROOT=os.path.expanduser("~/workspace/repos/ecgp-status")
html=open(f"{ROOT}/index.html",encoding="utf-8").read()
shutil.copyfile(f"{ROOT}/index.html",f"{ROOT}/index.html.bak-visibility-20261216")
man=json.loads(re.search(r'<script type="__bundler/manifest">(.*?)</script>',html,re.S).group(1))
before={k:v["data"] for k,v in man.items()}; assert len(man)==21
tm=re.search(r'(<script type="__bundler/template">)(.*?)(</script>)',html,re.S)
tpl=json.loads(tm.group(2))
def sub(old,new,label,count=1):
    global tpl; assert tpl.count(old)==count,(label,tpl.count(old)); tpl=tpl.replace(old,new); print("ok",label)

# --- global responsive guards ---
sub("  html, body { margin:0; background:#000000; }",
    "  html, body { margin:0; background:#000000; overflow-x:clip; }\n  *, *::before, *::after { box-sizing:border-box; }\n  img { max-width:100%; }",
    "css guards")
sub('<div style="min-width:0;max-width:100%;box-sizing:border-box;padding:80px 32px 64px;',
    '<div style="min-width:0;max-width:100%;width:100%;box-sizing:border-box;padding:80px clamp(14px,3vw,32px) 64px;',
    "container padding")

# --- hero: 4 cards incl views, attainment line + bar, no cut-off ---
sub('<div style="margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px">\n      <sc-for list="{{ rep.hero }}"',
    '<div style="margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(220px,100%),1fr));gap:14px;min-width:0">\n      <sc-for list="{{ rep.hero }}"',
    "hero grid")
sub('''        <div style="border:1px solid rgba(45,204,211,0.45);border-radius:5px;padding:16px;background:#101414">
          <div style="font-size:11px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2DCCD3">{{ h.label }}</div>
          <div style="margin-top:8px;font-size:30px;font-weight:900;color:#FFFFFF;font-variant-numeric:tabular-nums">{{ h.value }}</div>
          <div style="margin-top:6px;font-size:12px;color:#BDBDBD;line-height:1.55">{{ h.detail }}</div>
        </div>''',
    '''        <div style="border:1px solid rgba(45,204,211,0.45);border-radius:5px;padding:16px;background:#101414;min-width:0;overflow-wrap:break-word">
          <div style="font-size:11px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#2DCCD3">{{ h.label }}</div>
          <div style="margin-top:8px;font-size:30px;font-weight:900;color:#FFFFFF;font-variant-numeric:tabular-nums">{{ h.value }}</div>
          <div style="margin-top:8px;font-size:12px;font-weight:800;color:{{ h.attColor }}">{{ h.att }}</div>
          <div style="margin-top:5px;height:7px;background:rgba(255,255,255,0.14);border-radius:999px;overflow:hidden"><div style="height:100%;width:{{ h.bar }}%;background:{{ h.barColor }}"></div></div>
          <div style="margin-top:8px;font-size:12px;color:#BDBDBD;line-height:1.55">{{ h.detail }}</div>
        </div>''',
    "hero card attainment")

# --- table: shrinkable columns, definition wraps, scroll hint only when needed ---
sub('<div style="margin-top:14px;overflow-x:auto">\n      <div style="min-width:760px">',
    '<div style="margin-top:14px;overflow-x:auto;max-width:100%">\n      <div style="min-width:min(760px,100%)">',
    "table wrapper")
sub('grid-template-columns:1.4fr 0.7fr 0.7fr 1fr 1.6fr;gap:12px;border-bottom:1px solid rgba(255,255,255,0.2)',
    'grid-template-columns:minmax(150px,1.3fr) minmax(70px,0.6fr) minmax(80px,0.65fr) minmax(150px,1fr) minmax(180px,1.5fr);gap:12px;border-bottom:1px solid rgba(255,255,255,0.2)',
    "table head cols")
sub('grid-template-columns:1.4fr 0.7fr 0.7fr 1fr 1.6fr;gap:12px;border-bottom:1px solid rgba(255,255,255,0.08)',
    'grid-template-columns:minmax(150px,1.3fr) minmax(70px,0.6fr) minmax(80px,0.65fr) minmax(150px,1fr) minmax(180px,1.5fr);gap:12px;border-bottom:1px solid rgba(255,255,255,0.08)',
    "table row cols")
sub('<div style="font-size:11px;color:#7C7C7C;line-height:1.45">{{ r.note }}</div>',
    '<div style="font-size:11px;color:#9A9A9A;line-height:1.45;min-width:0;overflow-wrap:break-word">{{ r.note }}</div>',
    "definition wrap")
sub('<div style="font-size:12px;font-weight:700;color:{{ r.color }}">{{ r.att }}</div>',
    '<div style="font-size:12px;font-weight:800;color:{{ r.color }};line-height:1.4;overflow-wrap:break-word">{{ r.att }}</div>',
    "attainment label")

# --- row(): never blank attainment/actual/goal ---
sub('''    const row = (label, actual, goal, fmt, note, opts) => {
      opts = opts || {};
      const att = (!opts.suppress && actual !== null && actual !== undefined && goal) ? actual / goal : null;
      return { label, actual: fmt(actual), goal: fmt(goal),
        att: opts.attText || (att === null ? "—" : (att >= 0.995 && att < 1 ? (att*100).toFixed(1) : Math.round(att * 100)) + "% of goal"),
        bar: att === null ? 0 : Math.min(100, Math.max(0, att * 100)),
        color: opts.color || attColor(att), note: note || "" };
    };''',
    '''    const row = (label, actual, goal, fmt, note, opts) => {
      opts = opts || {};
      const hasA = actual !== null && actual !== undefined, hasG = goal !== null && goal !== undefined && goal !== 0;
      const att = (!opts.suppress && hasA && hasG) ? actual / goal : null;
      const fallbackAtt = !hasA && hasG ? "awaiting actuals" : hasA && !hasG ? fmt(actual) + " actual · no goal set" : "no data yet";
      return { label, actual: hasA ? fmt(actual) : "awaiting", goal: opts.goalText || (hasG ? fmt(goal) : "no goal set"),
        att: opts.attText || (att === null ? fallbackAtt : (att >= 0.995 && att < 1 ? (att*100).toFixed(1) : Math.round(att * 100)) + "% of goal"),
        bar: opts.bar !== undefined ? opts.bar : att === null ? (hasA ? 100 : 0) : Math.min(100, Math.max(0, att * 100)),
        color: opts.color || (att === null ? "#9A9A9A" : attColor(att)), note: note || "" };
    };''',
    "row no blanks")

# --- hero data: attainment fields + views card ---
sub('''    const hero = [
      { label: "Milestone participants", value: single ? fmtN(a.partA) : fmt1(a.partAvgA) + " / phase",
        detail: single ? "unique Join creators · goal " + fmtN(a.partG)
          : fmtN(partSum) + " participant-phases across " + rows.length + " phases (not unique) · matched phase-average goal " + fmt1(a.partAvgG) + " · exit goal " + fmtN(a.partG) + " · unique cumulative needs deduped creator data" },
      { label: "SRP graduations", value: fmtN(a.srpA),
        detail: (a.srpG ? "goal " + fmtN(a.srpG) + " · " : "no FY26 goal set in tracker · ") + rows.map(x => "P" + x.n + " " + fmtN(x.srpA)).join(" · ") },
      { label: "10K+ creator HC growth", value: year === "FY26" ? "−36.0%" : fmtP(a.hcG),
        detail: year === "FY26" ? "Jul–Nov 2026 measured · target +4.4% · 5,127 to 3,281 PGC80 posts" : "Q1 benchmark path −1% / 0% / +1% · awaiting actuals" }
    ];''',
    '''    const heroAtt = (actual, goal) => (actual !== null && actual !== undefined && goal) ? actual / goal : null;
    const partAtt = heroAtt(single ? a.partA : a.partAvgA, single ? a.partG : a.partAvgG);
    const hero = [
      { label: "Milestone participants", value: single ? fmtN(a.partA) : fmt1(a.partAvgA) + " / phase",
        att: partAtt === null ? "awaiting actuals" : Math.round(partAtt * 100) + "% of goal",
        bar: partAtt === null ? 0 : Math.min(100, partAtt * 100), attColor: attColor(partAtt), barColor: attColor(partAtt),
        detail: single ? "unique Join creators · goal " + fmtN(a.partG)
          : fmtN(partSum) + " participant-phases across " + rows.length + " phases (not unique) · matched phase-average goal " + fmt1(a.partAvgG) + " · exit goal " + fmtN(a.partG) + " · unique cumulative needs deduped creator data" },
      { label: "SRP graduations", value: a.srpA === null || a.srpA === undefined ? "awaiting" : fmtN(a.srpA),
        att: a.srpG ? Math.round(a.srpA / a.srpG * 100) + "% of goal " + fmtN(a.srpG) : fmtN(a.srpA) + " actual · no FY26 goal set",
        bar: 100, attColor: a.srpG ? attColor(a.srpA / a.srpG) : "#C9C9C9",
        barColor: a.srpG ? attColor(a.srpA / a.srpG) : "#8A8A8A",
        detail: (a.srpG ? "goal " + fmtN(a.srpG) + " · " : "no FY26 goal set in tracker · ") + rows.map(x => "P" + x.n + " " + fmtN(x.srpA)).join(" · ") },
      { label: "10K+ creator HC growth", value: year === "FY26" ? "−36.0%" : fmtP(a.hcG),
        att: year === "FY26" ? "40.4pp below +4.4% target" : "benchmark · awaiting actuals",
        bar: 100, attColor: year === "FY26" ? "#FF0050" : "#C9C9C9",
        barColor: year === "FY26" ? "repeating-linear-gradient(45deg,#FF0050 0 10px,#8F002D 10px 20px)" : "#8A8A8A",
        detail: year === "FY26" ? "Jul–Nov 2026 measured · target +4.4% · 5,127 to 3,281 PGC80 posts · striped bar = gap to target" : "Q1 benchmark path −1% / 0% / +1% · awaiting actuals" },
      { label: "Qualified video views", value: a.viewsA === null || a.viewsA === undefined ? "awaiting" : fmtV(a.viewsA),
        att: a.viewsA === null || a.viewsA === undefined ? "awaiting actuals" : fmtV(a.viewsA) + " actual · not comparable",
        bar: a.viewsA === null || a.viewsA === undefined ? 0 : 100, attColor: "#C9C9C9", barColor: "#8A8A8A",
        detail: "goal not comparable · views definition pending in tracker" }
    ];''',
    "hero data")

# --- table rows SRP / HC / views filled attainment ---
sub('row("SRP graduations", a.srpA, a.srpG, fmtN, a.srpG ? "additive" : "additive · no FY26 goal set in tracker (TBC) · 240 total Phases 1–7"),',
    'row("SRP graduations", a.srpA, a.srpG, fmtN, a.srpG ? "additive" : "additive · no FY26 goal set in tracker · " + rows.map(x => "P" + x.n + " " + fmtN(x.srpA)).join(" · "), a.srpG ? {} : { attText: fmtN(a.srpA) + " actual · no FY26 goal set", bar: 100, color: "#C9C9C9", goalText: "no goal set" }),',
    "srp row")
sub('year === "FY26" && !single ? { attText: "40.4pp below target", color: "#FF0050", suppress: true } : {}),',
    'year === "FY26" && !single ? { attText: "−36.0% vs +4.4% · 40.4pp below target", color: "#FF0050", suppress: true, bar: 100 } : {}),',
    "hc row")
# striped gap bar needs background override: row color used as bar bg too; keep solid red in table, label carries gap. ok.
sub('{ suppress: true, attText: "not comparable", color: "#7C7C7C" })',
    '{ suppress: true, attText: fmtV(a.viewsA) + " actual · not comparable", color: "#C9C9C9", bar: 100, goalText: "not comparable" })',
    "views row")

# --- Health: HC gap bar + actuals group moved up, brighter ---
sub('{ name: "10K+ creator HC growth", actual: -36, goal: 4.4, pct: 0, fmt: "p", readOverride: "-36.0% vs +4.4% target · 40.4pp below" }',
    '{ name: "10K+ creator HC growth", actual: -36, goal: 4.4, pct: 0, fmt: "p", barOverride: 100, gap: true, readOverride: "-36.0% vs +4.4% target · 40.4pp below" }',
    "health hc data")
sub('''      barPct: Math.max(2, Math.min(100, h.pct)),
      color: h.pct >= 100 ? "#2ECC71" : h.pct >= 80 ? "#FF8A00" : RED,''',
    '''      barPct: h.barOverride !== undefined ? h.barOverride : Math.max(2, Math.min(100, h.pct)),
      color: h.gap ? "repeating-linear-gradient(45deg,#FF0050 0 10px,#8F002D 10px 20px)" : h.pct >= 100 ? "#2ECC71" : h.pct >= 80 ? "#FF8A00" : RED,
      readColor: h.pct >= 100 ? "#2ECC71" : h.pct >= 80 ? "#FF8A00" : RED,''',
    "health row gap")
# health markup read color uses h.color (gradient invalid as text color) -> readColor, fallback via ahead/behind both healthRow
assert tpl.count('color:{{ h.color }};font-variant-numeric:tabular-nums">{{ h.read }}')==2
tpl=tpl.replace('color:{{ h.color }};font-variant-numeric:tabular-nums">{{ h.read }}',
                'color:{{ h.readColor }};font-variant-numeric:tabular-nums;text-align:right">{{ h.read }}')
print("ok health read color x2")
# move actuals block: cut and reinsert after ahead list divider, before Behind heading
start=tpl.index('        <div style="margin-top:20px;height:1px;background:rgba(255,255,255,0.2)"></div>\n        <div style="margin-top:20px;font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#949494">Actuals')
end=tpl.index('      </div>\n      <div>\n        <div style="font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#7C7C7C">Focus next phase</div>')
block=tpl[start:end]
tpl=tpl[:start]+tpl[end:]
block=block.replace('Actuals · no comparable goal','Key actuals · SRP + views · no comparable goal')
block=block.replace('color:#949494">Key actuals','color:#EDEDED">Key actuals')
block=block.replace('<div style="font-size:13px;color:#FFFFFF">{{ h.name }}</div>\n                <div style="font-size:13px;font-weight:600;color:#949494;',
                    '<div style="font-size:13px;font-weight:700;color:#FFFFFF">{{ h.name }}</div>\n                <div style="font-size:13px;font-weight:700;color:#EDEDED;text-align:right;')
block=block.replace('background:#4A4A4A','background:#8A8A8A')
anchor='        <div style="margin-top:20px;font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#FF0050">Behind goal'
assert tpl.count(anchor)==1
tpl=tpl.replace(anchor, block+'        <div style="margin-top:20px;height:1px;background:rgba(255,255,255,0.2)"></div>\n'+anchor)
print("ok actuals moved up")

# health grid responsive
sub('<div style="margin-top:20px;display:grid;grid-template-columns:1.15fr 1fr;gap:32px;align-items:start">',
    '<div style="margin-top:20px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr));gap:32px;align-items:start;min-width:0">',
    "health grid")

html=html[:tm.start(2)]+json.dumps(tpl).replace("</","<\\/")+html[tm.end(2):]
open(f"{ROOT}/index.html","w",encoding="utf-8").write(html)
open(f"{ROOT}/work/template_current.html","w",encoding="utf-8").write(tpl)
h2=open(f"{ROOT}/index.html",encoding="utf-8").read()
man2=json.loads(re.search(r'<script type="__bundler/manifest">(.*?)</script>',h2,re.S).group(1))
assert {k:v["data"] for k,v in man2.items()}==before and len(man2)==21
tpl2=json.loads(re.search(r'<script type="__bundler/template">(.*?)</script>',h2,re.S).group(1))
for p in ["no FY26 goal set","40.4pp below","Qualified video views","Key actuals","awaiting actuals","no goal set"]:
    assert p in tpl2,p
# actuals block now before Behind goal
assert tpl2.index("Key actuals") < tpl2.index("Behind goal")
print("manifest ok 21 assets byte-identical; probes pass")
