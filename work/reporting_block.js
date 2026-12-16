  /* ================================================================
     REPORTING — FY26 final tracker (Dec 15, 2026) + FY27 Q1 benchmarks.
     Cumulative rules: additive metrics sum; rates/averages are weighted
     by their denominators, never simple averages. Creators are unique:
     phase participant counts are never summed into a unique total.
     Enrolled creators auto-enrol next phase; milestone participants are
     unique Join creators in the period. Unique cumulative participants
     need creator-level/deduped data, which the trackers do not contain.
     ================================================================ */
  REPORT_PHASES = [
    { n:1, fy:"FY26", q:"Q1", dates:"Apr 16 – May 14, 2026", status:"closed", eligible:1024, optinA:0.048828125, optinG:0.15, partA:50, partG:null, activeA:0.341796875, activeG:0.8, avgA:null, avgG:14, pubA:650, pubG:8134, pgcA:250, pgcG:null, viewsA:375000000, viewsG:41000000, srpA:10, srpG:null, rateG:null, hcA:null, hcG:null },
    { n:2, fy:"FY26", q:"Q3", dates:"Jun 22 – Jul 19, 2026", status:"closed", eligible:375, optinA:0.9893333333, optinG:0.11, partA:371, partG:41.25, activeA:0.8038, activeG:null, avgA:8.66, avgG:13, pubA:1500, pubG:1716, pgcA:300, pgcG:705, viewsA:2900000, viewsG:8600000, srpA:4, srpG:null, rateG:0.41, hcA:null, hcG:null },
    { n:3, fy:"FY26", q:"Q3", dates:"Jul 20 – Aug 19, 2026", status:"closed", eligible:1141, optinA:0.2120946538, optinG:0.13, partA:242, partG:148.33, activeA:0.8491, activeG:0.8, avgA:8.6983471074, avgG:13.5, pubA:2105, pubG:2552, pgcA:null, pgcG:2170, viewsA:89408208, viewsG:12800000, srpA:11, srpG:null, rateG:0.425, hcA:null, hcG:null },
    { n:4, fy:"FY26", q:"Q3", dates:"Aug 20 – Sep 15, 2026", status:"closed", eligible:1516, optinA:0.1523746702, optinG:0.14, partA:231, partG:224, activeA:0.7452, activeG:null, avgA:16.4675324675, avgG:14, pubA:3804, pubG:3136, pgcA:1944, pgcG:2825, viewsA:1164909584, viewsG:15700000, srpA:7, srpG:null, rateG:0.45, hcA:null, hcG:null },
    { n:5, fy:"FY26", q:"Q3", dates:"Sep 16 – Oct 14, 2026 · spans Q3/Q4", status:"closed", eligible:1748, optinA:0.1235697941, optinG:0.15, partA:216, partG:510, activeA:null, activeG:0.8, avgA:13.0138888889, avgG:14.5, pubA:2811, pubG:3698, pgcA:1645, pgcG:3210, viewsA:1572039212, viewsG:18500000, srpA:82, srpG:null, rateG:0.46, hcA:null, hcG:null },
    { n:6, fy:"FY26", q:"Q4", dates:"Oct 15 – Nov 12, 2026", status:"closed", eligible:1901, optinA:0.0978432404, optinG:0.15, partA:186, partG:581, activeA:null, activeG:0.8, avgA:11.9623655914, avgG:14, pubA:2225, pubG:8134, pgcA:1256, pgcG:null, viewsA:1135159052, viewsG:41000000, srpA:83, srpG:null, rateG:0.45, hcA:null, hcG:null },
    { n:7, fy:"FY26", q:"Q4", dates:"Nov 13 – Dec 11, 2026", status:"closed", eligible:2007, optinA:0.0513203787, optinG:0.15, partA:103, partG:581, activeA:null, activeG:0.8, avgA:4.8252427184, avgG:14, pubA:497, pubG:8134, pgcA:213, pgcG:null, viewsA:63484395, viewsG:41000000, srpA:43, srpG:null, rateG:0.45, hcA:null, hcG:null },
    { n:8, fy:"FY26", q:"Q4", dates:"Dec 11, 2026 – about Jan 5, 2027", status:"in progress · no actuals yet", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:9, fy:"FY27", q:"Q1", dates:"Jan 8 – Feb 4, 2027", status:"benchmark locked · awaiting actuals", eligible:null, optinA:null, optinG:0.05, partA:null, partG:110, activeA:null, activeG:0.76, avgA:null, avgG:9, pubA:null, pubG:1230, pgcA:null, pgcG:660, viewsA:null, viewsG:355000000, srpA:null, srpG:29, rateG:0.46, hcA:null, hcG:-0.01 },
    { n:10, fy:"FY27", q:"Q1", dates:"Feb 5 – Mar 4, 2027", status:"benchmark locked · awaiting actuals", eligible:null, optinA:null, optinG:0.055, partA:null, partG:120, activeA:null, activeG:0.8, avgA:null, avgG:9.5, pubA:null, pubG:1425, pgcA:null, pgcG:770, viewsA:null, viewsG:410000000, srpA:null, srpG:28, rateG:0.48, hcA:null, hcG:0 },
    { n:11, fy:"FY27", q:"Q1", dates:"Mar 5 – Apr 1, 2027", status:"benchmark locked · awaiting actuals", eligible:null, optinA:null, optinG:0.06, partA:null, partG:130, activeA:null, activeG:0.84, avgA:null, avgG:10, pubA:null, pubG:1620, pgcA:null, pgcG:880, viewsA:null, viewsG:465000000, srpA:null, srpG:27, rateG:0.5, hcA:null, hcG:0.01 },
    { n:12, fy:"FY27", q:"Q2", dates:"Apr 2 – Apr 29, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:13, fy:"FY27", q:"Q2", dates:"Apr 30 – May 27, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:14, fy:"FY27", q:"Q2", dates:"May 28 – Jun 24, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:15, fy:"FY27", q:"Q3", dates:"Jun 25 – Jul 22, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:16, fy:"FY27", q:"Q3", dates:"Jul 23 – Aug 19, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:17, fy:"FY27", q:"Q3", dates:"Aug 20 – Sep 16, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:18, fy:"FY27", q:"Q4", dates:"Sep 17 – Oct 14, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:19, fy:"FY27", q:"Q4", dates:"Oct 15 – Nov 11, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:20, fy:"FY27", q:"Q4", dates:"Nov 12 – Dec 9, 2027", status:"benchmarks not yet aligned", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null },
    { n:21, fy:"FY28", q:"Q1", dates:"Dec 10, 2027 – Jan 6, 2028", status:"next financial year", eligible:null, optinA:null, optinG:null, partA:null, partG:null, activeA:null, activeG:null, avgA:null, avgG:null, pubA:null, pubG:null, pgcA:null, pgcG:null, viewsA:null, viewsG:null, srpA:null, srpG:null, hcA:null, hcG:null }
  ];

  repAgg(rows) {
    const has = v => v !== null && v !== undefined && !isNaN(v);
    const sum = k => { const r = rows.filter(x => has(x[k])); return r.length ? r.reduce((s, x) => s + x[k], 0) : null; };
    const cov = k => rows.filter(x => has(x[k])).length + " of " + rows.length + " phases";
    const wavg = (vk, wk) => { const r = rows.filter(x => has(x[vk]) && has(x[wk]) && x[wk] > 0);
      return r.length ? r.reduce((s, x) => s + x[vk] * x[wk], 0) / r.reduce((s, x) => s + x[wk], 0) : null; };
    const optRows = rows.filter(x => has(x.partA) && has(x.eligible));
    const optGoalRows = rows.filter(x => has(x.optinG) && (has(x.eligible) || (has(x.partG) && x.optinG > 0)));
    const rateRows = rows.filter(x => has(x.pgcA) && has(x.pubA));
    const rateGoalRows = rows.filter(x => has(x.pubG) && has(x.rateG));
    const partGoalRows = rows.filter(x => has(x.partG));
    const partActRows = rows.filter(x => has(x.partA));
    return {
      eligible: rows.length === 1 ? rows[0].eligible : null,
      optinA: optRows.length ? optRows.reduce((s, x) => s + x.partA, 0) / optRows.reduce((s, x) => s + x.eligible, 0) : null,
      optinG: optGoalRows.length ? optGoalRows.reduce((s, x) => s + (has(x.eligible) ? x.optinG * x.eligible : x.partG), 0) /
        optGoalRows.reduce((s, x) => s + (has(x.eligible) ? x.eligible : x.partG / x.optinG), 0) : null,
      partA: rows.length === 1 ? rows[0].partA : null,
      partUniqueA: null,
      partAvgA: partActRows.length ? partActRows.reduce((s, x) => s + x.partA, 0) / partActRows.length : null,
      partG: rows.length === 1 ? rows[0].partG : (partGoalRows.length ? partGoalRows[partGoalRows.length - 1].partG : null),
      partAvgG: partGoalRows.length ? partGoalRows.reduce((s, x) => s + x.partG, 0) / partGoalRows.length : null,
      activeA: wavg("activeA", "partA"), activeG: wavg("activeG", "partG"),
      avgA: (sum("pubA") !== null && partActRows.length) ? sum("pubA") / partActRows.reduce((s, x) => s + x.partA, 0) : null,
      avgG: wavg("avgG", "partG"),
      pubA: sum("pubA"), pubG: sum("pubG"), pgcA: sum("pgcA"), pgcG: sum("pgcG"),
      rateA: rateRows.length ? rateRows.reduce((s, x) => s + x.pgcA, 0) / rateRows.reduce((s, x) => s + x.pubA, 0) : null,
      rateG: rateGoalRows.length ? rateGoalRows.reduce((s, x) => s + x.rateG * x.pubG, 0) /
        rateGoalRows.reduce((s, x) => s + x.pubG, 0) : null,
      viewsA: sum("viewsA"), viewsG: sum("viewsG"), srpA: sum("srpA"), srpG: sum("srpG"),
      hcA: rows.length === 1 ? rows[0].hcA : null,
      hcG: rows.length === 1 ? rows[0].hcG : (rows.every(x => has(x.hcG)) && rows.length ? rows.reduce((s, x) => s + x.hcG, 0) / rows.length : null),
      cov: { pubA: cov("pubA"), pgcA: cov("pgcA"), pgcG: cov("pgcG"), viewsA: cov("viewsA"), activeA: cov("activeA") }
    };
  }

  repModel() {
    const S = this.state;
    const year = S.repYear || "FY26", view = S.repView || "ytd";
    const all = this.REPORT_PHASES;
    const inYear = all.filter(p => p.fy === year);
    const quarters = [...new Set(inYear.map(p => p.q))];
    const quarter = quarters.includes(S.repQuarter) ? S.repQuarter : quarters[0];
    const phaseN = inYear.some(p => p.n === S.repPhase) ? S.repPhase : inYear[0].n;
    let rows, title, status;
    if (view === "phase") { rows = inYear.filter(p => p.n === phaseN);
      title = year + " · Phase " + phaseN; status = rows[0].dates + " · " + rows[0].status; }
    else if (view === "quarter") { rows = inYear.filter(p => p.q === quarter);
      title = year + " · " + quarter + " (Phases " + rows.map(p => p.n).join(", ") + ")";
      status = rows.some(p => p.partA === null) ? "IN PROGRESS · cumulative actual vs cumulative goal for phases with data; incomplete phases are not counted as zero" : "complete"; }
    else if (view === "full") { rows = inYear;
      title = year + " · Full year (Phases " + rows[0].n + "–" + rows[rows.length - 1].n + ")";
      status = year === "FY26" ? "IN PROGRESS · completes when Phase 8 lands; actuals below are Phases 1–7 only" :
        "IN PROGRESS · Q1 benchmarks locked; Q2–Q4 benchmarks not yet aligned"; }
    else { rows = year === "FY26" ? inYear.filter(p => p.n <= 7) : inYear.filter(p => p.q === "Q1");
      title = year + " · Year to date (" + (year === "FY26" ? "Phases 1–7" : "Q1, Phases 9–11") + ")";
      status = year === "FY26" ? "Phase 8 has no actuals yet and is excluded, not zeroed" :
        "IN PROGRESS · benchmarks only, awaiting Phase 9 actuals"; }
    const a = this.repAgg(rows), single = rows.length === 1;
    const fmtN = v => v === null || v === undefined ? "—" : Math.round(v).toLocaleString("en-US");
    const fmtP = v => v === null || v === undefined ? "—" : (v * 100).toFixed(1) + "%";
    const fmtV = v => v === null || v === undefined ? "—" : v >= 1e9 ? (v / 1e9).toFixed(2) + "B" : Math.round(v / 1e6) + "M";
    const fmt1 = v => v === null || v === undefined ? "—" : v.toFixed(1);
    const row = (label, actual, goal, fmt, note) => {
      const att = (actual !== null && actual !== undefined && goal) ? actual / goal : null;
      return { label, actual: fmt(actual), goal: fmt(goal),
        att: att === null ? "—" : Math.round(att * 100) + "% of goal",
        bar: att === null ? 0 : Math.min(100, att * 100),
        color: att === null ? "#3A3A3A" : att >= 1 ? "#2DCCD3" : att >= 0.8 ? "#FBEB35" : "#FF0050", note: note || "" };
    };
    const partNote = single ? "unique Join creators this phase" :
      "unique cumulative actual awaiting creator-level/deduped data · phase average actual " + fmt1(a.partAvgA) +
      " vs phase average goal " + fmt1(a.partAvgG) + " · goal shown is exit-phase target";
    const outRows = [
      row("Milestone participants (unique)", single ? a.partA : a.partUniqueA, a.partG, fmtN, partNote),
      row("Program opt-in rate", a.optinA, a.optinG, fmtP, "weighted: participants / eligible roster"),
      row("Active participation rate", a.activeA, a.activeG, fmtP, "weighted by participants · actual coverage " + a.cov.activeA + " (FY26 Phases 5–7 row was opt-in, not active)"),
      row("Avg videos per participant", a.avgA, a.avgG, fmt1, "weighted: publishes / participant-phases"),
      row("Qualified publishes", a.pubA, a.pubG, fmtN, "additive · actual coverage " + a.cov.pubA),
      row("PGC80 qualified publishes", a.pgcA, a.pgcG, fmtN, "additive · actual coverage " + a.cov.pgcA + " · goal coverage " + a.cov.pgcG),
      row("PGC80 qualified video rate", a.rateA, a.rateG, fmtP, "weighted: PGC80 publishes / qualified publishes, phases with both only"),
      row("Qualified video views", a.viewsA, a.viewsG, fmtV, "additive · FY26 definition pending: tracker flags views may count all enrolled-creator views"),
      row("SRP graduations", a.srpA, a.srpG, fmtN, "additive · FY26 actuals from final tracker status (240 total, Phases 1–7)"),
      row("10K+ creator HC post growth", a.hcA, a.hcG, fmtP, year === "FY27" ? "primary · Q1 benchmark path −1% / 0% / +1%, average 0% · attainment is distance from target" :
        "primary · FY26 measured Jul–Nov 2026: −36.0% vs +4.4% target; not a phase metric")
    ];
    const btn = (label, on, fn) => ({ label, onClick: fn,
      color: on ? "#000000" : "#FFFFFF", bg: on ? "#2DCCD3" : "#141414",
      border: on ? "#2DCCD3" : "rgba(255,255,255,0.25)" });
    /* Year on year: FY26 per-phase basis (Phases 1–7) vs FY27 Q1 benchmark
       per-phase basis. Benchmark vs actual, labelled as such. */
    const fy26 = this.repAgg(all.filter(p => p.fy === "FY26" && p.n <= 7));
    const fy27 = this.repAgg(all.filter(p => p.fy === "FY27" && p.q === "Q1"));
    const yoyDef = [
      ["Participants / phase", fy26.partAvgA, fy27.partAvgG, fmt1],
      ["Opt-in rate", fy26.optinA, fy27.optinG, fmtP],
      ["Active participation", fy26.activeA, fy27.activeG, fmtP],
      ["Avg videos / participant", fy26.avgA, fy27.avgG, fmt1],
      ["Qualified publishes / phase", fy26.pubA / 7, fy27.pubG / 3, fmtN],
      ["PGC80 publishes / phase", fy26.pgcA / 6, fy27.pgcG / 3, fmtN],
      ["PGC80 rate", fy26.rateA, fy27.rateG, fmtP],
      ["Views / phase", fy26.viewsA / 7, fy27.viewsG / 3, fmtV],
      ["SRP graduations / phase", fy26.srpA / 7, fy27.srpG / 3, fmt1]
    ];
    const yoy = yoyDef.map(([label, oldV, newV, fmt]) => {
      const d = (oldV && newV !== null) ? (newV / oldV - 1) * 100 : null, mx = Math.max(oldV || 0, newV || 0);
      return { label, old: fmt(oldV), neu: fmt(newV),
        delta: d === null ? "—" : (d >= 0 ? "+" : "") + d.toFixed(0) + "% vs FY26",
        dColor: d === null ? "#7C7C7C" : d >= 0 ? "#2DCCD3" : "#FF0050",
        oldBar: mx ? (oldV / mx) * 100 : 0, newBar: mx ? (newV / mx) * 100 : 0 };
    });
    return {
      title, status, rows: outRows, yoy,
      years: ["FY26", "FY27"].map(y => btn(y, year === y, () => this.setState({ repYear: y,
        repPhase: y === "FY26" ? 7 : 9, repQuarter: y === "FY26" ? "Q4" : "Q1" }))),
      views: [["phase", "Phase"], ["quarter", "Quarter"], ["ytd", "Year to Date"], ["full", "Full Year"]]
        .map(([v, l]) => btn(l, view === v, () => this.setState({ repView: v }))),
      phases: inYear.map(p => btn("P" + p.n, view === "phase" && phaseN === p.n,
        () => this.setState({ repView: "phase", repPhase: p.n }))),
      quarters: quarters.map(q => btn(q, view === "quarter" && quarter === q,
        () => this.setState({ repView: "quarter", repQuarter: q }))),
      caveats: "Sources: FY26 Reporting Tracker v4 FINAL (Dec 15, 2026), phase tabs + finalization status; FY27 Q1 Benchmarks FINAL (locked Dec 15, 2026), benchmarks shown exactly as aligned, including the flagged publish/PGC80 math. " +
        "Phase 3 PGC80 publishes are missing in the tracker, so cumulative PGC80 and rate cover 6 of 7 FY26 phases. Phase 7 campaign rows carry a partial-window note in the tracker. " +
        "Enrolled creators auto-enrol into the next phase; participants are unique Join creators. Phase participant counts are never summed into a unique total."
    };
  }

