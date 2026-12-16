import json,re,shutil,os
ROOT=os.path.expanduser("~/workspace/repos/ecgp-status")
html=open(f"{ROOT}/index.html",encoding="utf-8").read()
shutil.copyfile(f"{ROOT}/index.html",f"{ROOT}/index.html.bak-healthactuals-20261216")
man=json.loads(re.search(r'<script type="__bundler/manifest">(.*?)</script>',html,re.S).group(1))
before={k:v["data"] for k,v in man.items()}; assert len(man)==21
tm=re.search(r'(<script type="__bundler/template">)(.*?)(</script>)',html,re.S)
tpl=json.loads(tm.group(2))
def sub(old,new,label):
    global tpl; assert tpl.count(old)==1,(label,tpl.count(old)); tpl=tpl.replace(old,new); print("ok",label)
# data: actuals array in zone3 return
sub("      ahead: ahead.map(healthRow), behind: behind.map(healthRow),",
"""      ahead: ahead.map(healthRow), behind: behind.map(healthRow),
      actuals: [
        { name: "SRP graduations (Phases 1–7)", read: "240 total · P1 10 · P2 4 · P3 11 · P4 7 · P5 82 · P6 83 · P7 43 · no FY26 goal in tracker" },
        { name: "Qualified video views (Phases 1–7)", read: "4.40B actual · goal not comparable, definition pending" }
      ],""","actuals data")
# markup after behind list, before closing left column: anchor on focus column start
sub("""      </div>
      <div>
        <div style="font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#7C7C7C">Focus next phase</div>""",
"""        <div style="margin-top:20px;height:1px;background:rgba(255,255,255,0.2)"></div>
        <div style="margin-top:20px;font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#949494">Actuals · no comparable goal</div>
        <div style="margin-top:12px;display:flex;flex-direction:column;gap:13px">
          <sc-for list="{{ z3.actuals }}" as="h" hint-placeholder-count="2">
            <div>
              <div style="display:flex;justify-content:space-between;align-items:baseline;gap:14px;flex-wrap:wrap">
                <div style="font-size:13px;color:#FFFFFF">{{ h.name }}</div>
                <div style="font-size:13px;font-weight:600;color:#949494;font-variant-numeric:tabular-nums">{{ h.read }}</div>
              </div>
              <div style="margin-top:6px;height:10px;background:#171717;border-radius:3px;overflow:hidden">
                <div style="height:100%;width:100%;background:#4A4A4A"></div>
              </div>
            </div>
          </sc-for>
        </div>
      </div>
      <div>
        <div style="font-size:12px;font-weight:600;letter-spacing:0.04em;text-transform:uppercase;color:#7C7C7C">Focus next phase</div>""","actuals markup")
html=html[:tm.start(2)]+json.dumps(tpl).replace("</","<\\/")+html[tm.end(2):]
open(f"{ROOT}/index.html","w",encoding="utf-8").write(html)
open(f"{ROOT}/work/template_current.html","w",encoding="utf-8").write(tpl)
h2=open(f"{ROOT}/index.html",encoding="utf-8").read()
man2=json.loads(re.search(r'<script type="__bundler/manifest">(.*?)</script>',h2,re.S).group(1))
assert {k:v["data"] for k,v in man2.items()}==before and len(man2)==21
tpl2=json.loads(re.search(r'<script type="__bundler/template">(.*?)</script>',h2,re.S).group(1))
for p in ["SRP graduations (Phases 1–7)","240 total","Qualified video views (Phases 1–7)","4.40B actual","Actuals · no comparable goal"]:
    assert p in tpl2,p
print("manifest ok 21 assets byte-identical; probes pass")
