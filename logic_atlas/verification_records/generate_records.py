GUIDES=["Checks entailment and countermodels under a specified logic, finite domain, frame, or trace. A contradiction in supplied premises is a result to disclose, not permission to call unrelated claims true.","Checks how beliefs update under supplied observations and assumptions. A posterior or ranked revision does not establish source credibility or independence.","Compares candidate explanations, analogies, and finite constraints. A candidate covering the observations is not necessarily the best explanation or the cause.","Checks specified predictions, group contrasts, and sensitivity. A test depends on design and sample; an output does not turn a correlation into a mechanism.","Checks finite reachability, logical invariants, and scoped formal properties. Distinguish a finite counterexample from an unrestricted proof and partial correctness from termination.","Evaluates explicit causal graphs, interventions, and fault conditions. Graph direction and structural assumptions are inputs, not discoveries of the code.","Computes outcomes in an argument graph and separates the parts of an argument. Acceptance in a chosen semantics is not independent verification of its factual claims.","Finds and organizes material with ranking, categories, and explicit support relations. Retrieved text is a lead, not a logical consequence or a verified citation.","Explores specified dynamics, graph components, and interactions. A model trajectory does not establish that the model describes a real system.","Compares choices using stated payoffs, probabilities, or robustness criteria. The program does not choose the user's values or validate a forecast.","Flags calibration, unusual values, and detection error under declared assumptions. A warning is not a verdict on truth, intent, or misconduct."]
HARNESS="\nimport io,json,os,pathlib,sys,unittest\nroot=pathlib.Path(sys.argv[1]);scope=sys.argv[2]; here=pathlib.Path.cwd()\nsys.path.insert(0,str(here))\nclass Result(unittest.TextTestResult):\n    def __init__(self,*args):\n        super().__init__(*args);self.rows=[]\n    def startTest(self,test):\n        super().startTest(test)\n        self.active=set()\n        sys.setprofile(self.hit)\n    def hit(self,frame,event,arg):\n        if event!=\"call\":return\n        f=frame.f_code.co_filename\n        if not f.endswith(\".py\") or not f.lower().startswith((str(root)+os.sep).lower()):return\n        file=pathlib.Path(f).relative_to(root).as_posix()\n        if file.endswith(\"/operations.py\") or \"/reference/\" in file:\n            self.active.add((file,frame.f_code.co_name))\n    def save(self,test,outcome):\n        sys.setprofile(None)\n        self.rows.append(dict(id=scope+\":\"+test.id(),outcome=outcome,calls=[{\"file\":f,\"function\":fn} for f,fn in sorted(self.active)]))\n    def addSuccess(self,test):self.save(test,\"PASS\");super().addSuccess(test)\n    def addFailure(self,test,err):self.save(test,\"FAIL\");super().addFailure(test,err)\n    def addError(self,test,err):self.save(test,\"ERROR\");super().addError(test,err)\n    def addSkip(self,test,reason):self.save(test,\"SKIP\");super().addSkip(test,reason)\n    def stopTest(self,test):sys.setprofile(None);super().stopTest(test)\ntest=unittest.defaultTestLoader.discover(str(here))\nr=unittest.TextTestRunner(stream=sys.stderr,verbosity=2,resultclass=Result).run(test)\nprint(json.dumps({\"ok\":r.wasSuccessful(),\"tests\":r.rows}))\nsys.exit(0 if r.wasSuccessful() else 1)\n"

import argparse,csv,datetime,hashlib,io,json,os,pathlib,re,shutil,subprocess,sys,tempfile,zipfile
A=argparse.ArgumentParser()
A.add_argument("atlas_root",type=pathlib.Path)
args=A.parse_args()
root=args.atlas_root.resolve()
destination=root/"verification_records"
assert not destination.exists(),destination
sha=lambda b:hashlib.sha256(b).hexdigest()
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
old_manifest=(root/"SHA256SUMS.txt").read_bytes()
def manifest_files():
    m={}
    for line in old_manifest.decode("utf8").splitlines():
        h,name=line.split("  ",1)
        p=(root/name).resolve(); assert p.is_relative_to(root)
        raw=p.read_bytes()
        assert sha(raw)==h,name
        m[name]=raw
    return m
raw=manifest_files()
assert len(raw)==61
with tempfile.TemporaryDirectory(prefix="atlas_records_") as tmp:
    t=pathlib.Path(tmp)
    pack=t/"atlas"
    for k,v in raw.items():
        p=pack/k;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(v)
    (pack/"SHA256SUMS.txt").write_bytes(old_manifest)
    harness=t/"capture.py"
    harness.write_text(HARNESS,encoding="utf-8")
    reference=pack/"01_Foundational_Logic/reference"
    env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"}
    def run(cmd,cwd):
        q=subprocess.run([sys.executable,"-B",*map(str,cmd)],cwd=cwd,env=env,capture_output=True,timeout=90)
        if q.returncode: print(q.stdout.decode(errors="replace"),q.stderr.decode(errors="replace"),flush=True);q.check_returncode()
        return q
    tests=[];m={}
    for scope,where in (("atlas",pack),("reference",reference)):
        report=run([harness,pack,scope],where)
        parsed=json.loads(report.stdout)
        assert parsed["ok"],parsed
        tests.extend(parsed["tests"])
        m["receipts/"+scope+"_unittest.log"]=report.stderr
    assert len(tests)==64 and all(c["outcome"]=="PASS" for c in tests)
    norm=lambda b:b.replace(b"\r\n",b"\n")
    examples=json.loads(raw["run_examples.json"])
    rexs=json.loads(raw["01_Foundational_Logic/reference/examples.json"])
    mainrun=run(["run_atlas.py"],pack).stdout
    refrun=run(["run_logic.py"],reference).stdout
    cases=json.loads(mainrun);refs=json.loads(refrun)
    assert norm(mainrun)==norm(raw["receipts/eleven_sections.json"])
    assert norm(refrun)==norm(raw["receipts/reference_logic.json"])
    assert len(examples)==len(cases)==11 and len(rexs)==len(refs)==14
    m["receipts/fresh_atlas_demo.json"]=mainrun
    m["receipts/fresh_reference_demo.json"]=refrun
    m["receipts/UNIT_TEST_CASES.json"]=json.dumps(tests,indent=2).encode()
    demo={}
    for i,(inp,output) in enumerate(zip(examples,cases),1):
        key=f"ATLAS-{i:02}"
        assert inp["section"]==output["section"] and inp["operation"]==output["operation"]
        val=dict(case_id=key,run_mode="bundled fixture",input=inp,output=output,receipt="matched frozen output; this is not a pass verdict on the underlying claim")
        m["receipts/cases/"+key+".json"]=json.dumps(val,indent=2).encode()
        demo.setdefault((inp["section"],inp["operation"]),[]).append(key)
    refdemo={}
    for i,(inp,output) in enumerate(zip(rexs,refs),1):
        key=f"REF-{i:02}"
        assert inp["id"]==output["id"] and inp["mode"]==output["mode"]
        val=dict(case_id=key,run_mode="bundled formal fixture",input=inp,output=output,receipt="matched frozen output; a returned countermodel may be the correct result")
        m["receipts/cases/"+key+".json"]=json.dumps(val,indent=2).encode()
        refdemo.setdefault(inp["mode"],[]).append(key)
    catalog=list(csv.DictReader(io.StringIO(raw["CATALOG.csv"].decode("utf-8-sig"))))
    assert len(catalog)==len({r["id"] for r in catalog})==146
    aggregated=[];section_counts=[]
    observed={}
    for c in tests:
        for call in c["calls"]:
            observed.setdefault((call["file"],call["function"]),set()).add(c["id"])
    for i,folder in enumerate(sorted({c["folder"] for c in catalog}),1):
        selected=[c for c in catalog if c["folder"]==folder]
        registry=json.loads(raw[folder+"/registry.json"])
        assert [c["id"] for c in selected]==[c["id"] for c in registry]
        counts={"entries":len(selected),"scoped":0,"mapped":0,"route_evidence":0}
        for c in selected:
            assert c["github_map"] in raw
            routes=[x.strip() for x in c["code_routes"].split(";") if x.strip()]
            matched_demos=set(); matched_tests=set()
            for route in routes:
                if route.startswith("ref:"):
                    matched_demos.update(refdemo.get(route.split(":",1)[1],[]))
                else:
                    matched_demos.update(demo.get((i,route),[]))
                    matched_tests.update(observed.get((folder+"/operations.py",route),[]))
            supported=c["status"]=="scoped_python_or_shared_primitive"
            counts["scoped" if supported else "mapped"]+=1
            link_count=int(bool(matched_tests or matched_demos))
            counts["route_evidence"]+=link_count
            if not supported: evidence="mapped_not_implemented"
            elif link_count: evidence="matched_route_fixture_not_entry_verdict"
            else: evidence="scoped_route_no_matched_fixture"
            entry=dict(c,code_routes=routes,evidence_status=evidence,
                        directly_matched_fixture_ids=sorted(matched_demos),
                        tests_observed_calling_listed_section_function=sorted(matched_tests),
                        source_registry_sha256=sha(raw[folder+"/registry.json"]),
                        source_module_sha256=sha(raw[folder+"/operations.py"]),
                        source_candidate_map_sha256=sha(raw[c["github_map"]]),
                        empirical_or_unrestricted_claim_verified=False,
                        run_utc=stamp)
            recpath=folder+"/entries/"+c["id"]+".json"
            m[recpath]=json.dumps(entry,indent=2).encode()
            aggregated.append(dict(id=c["id"],system=folder,entry=c["entry"],implementation_status=c["status"],receipt_status=evidence,
               operations="; ".join(routes),fixture_ids="; ".join(sorted(matched_demos)),test_ids="; ".join(sorted(matched_tests)),scope_guard=c["guard"],record=recpath))
        section_counts.append(dict(system=folder,**counts))
        doc=["# "+folder.split("_",1)[1].replace("_"," "), "", GUIDES[i-1], "", "## System files and checks","",
             f"- [Repository and bibliography map](../../{folder}/GITHUB.md) (candidate links, not packages all executed).",
             f"- [Python operations](../../{folder}/operations.py) and [entry registry](../../{folder}/registry.json).",
             f"- [Bundled run {i}](../receipts/cases/ATLAS-{i:02}.json): exact input and observed result.",
             "- [Unit test records](../receipts/UNIT_TEST_CASES.json): outcome and observed function calls.",
             "", f"Catalog: {counts['entries']} entries, {counts['scoped']} scoped or shared routes, {counts['mapped']} mapped only. {counts['route_evidence']} entries link to matching route-level evidence, not separate verdicts.", "",
             "## Entry records","",
             "| ID | Entry | Status | Scope boundary |", "|---|---|---|---|"]
        for item in aggregated[-len(selected):]:
            scope=item["scope_guard"].replace("|","\\|")
            doc.append(f"| [{item['id']}](entries/{item['id']}.json) | {item['entry']} | {item['receipt_status']} | {scope} |")
        m[folder+"/SYSTEM.md"]="\n".join(doc).encode("utf-8")
    assert sum(x["scoped"] for x in section_counts)==78 and sum(x["mapped"] for x in section_counts)==68
    f=io.StringIO(newline="")
    w=csv.DictWriter(f,fieldnames=list(aggregated[0]),lineterminator="\n")
    w.writeheader();w.writerows(aggregated)
    m["ALL_ENTRIES.csv"]=f.getvalue().encode("utf-8-sig")
    hit=sum(c["route_evidence"] for c in section_counts)
    meta=dict(run_utc=stamp,base_manifest_sha256=sha(old_manifest),base_files_checked=len(raw),unit_tests_passed=len(tests),system_demos_reproduced=len(cases),reference_demos_reproduced=len(refs),per_system=section_counts,index_entries=146,scoped_or_shared=78,mapped_only=68,with_at_least_one_matched_route=hit,upstream_candidate_repositories_run=False)
    m["SUMMARY.json"]=json.dumps(meta,indent=2).encode()
    table=["# Thinking Systems Atlas | Verification report","",f"Run: {stamp}","",
       f"All **64** bundled unit tests passed on the copied Atlas. The **11** system demos and **14** formal reference examples reproduced their frozen outputs. The checksum check covered **61** original files.","",
       f"The 11 systems have **146** individually indexed records: **78** with a scoped Python path or shared function and **68** mapped only. **{hit}** entries match at least one observed route or demo; a shared check can attach to several entries, so that is not a count of independent proofs.","",
       "## How to read this report","","Open [ALL_ENTRIES.csv](ALL_ENTRIES.csv) in Excel. Each row links by relative path to exact metadata: scope, implementation status, source map, fixture IDs, and observed test calls. Results below distinguish a passed unit test from a correct countermodel, an unimplemented entry, and a broader claim not tested.","",
       "| System | Entries | Scoped/shared | Mapped only | Matched route evidence |","|---|---:|---:|---:|---:|"]
    for row in section_counts:
        sysname=row["system"]
        table.append(f"| [{sysname.replace('_',' ')}]({sysname}/SYSTEM.md) | {row['entries']} | {row['scoped']} | {row['mapped']} | {row['route_evidence']} |")
    table+=["","## What counted as evidence","","A demo is matched to an Atlas route by section and operation, or to a reference route by mode. Unit tests were linked only when the listed section function was actually called; those links do not establish that every entry-specific interpretation was tested. A repository in a source map is not an installed dependency. Optional upstream comparisons were not rerun here; the original package's historical upstream receipt is unchanged.","","## Rebuild","","From a directory outside the source tree, run:","", "    python generate_records.py PATH_TO_LOGIC_ATLAS","","The generator verifies the original hash list, replays tests in a temporary copy, and refuses to overwrite an existing verification_records folder. Original sources, tests, README, and hashes are unchanged. Use a fresh copy for another run.",""]
    m["REPORT.md"]="\n".join(table).encode()
    m["generate_records.py"]=pathlib.Path(__file__).read_bytes()
    m["SHA256SUMS"]="".join(sha(b)+"  "+k+"\n" for k,b in sorted(m.items())).encode("ascii")
    for row in aggregated:
        q=row["record"]
        assert q in m
    for k,v in raw.items(): assert (root/k).read_bytes()==v
    assert (root/"SHA256SUMS.txt").read_bytes()==old_manifest
    assert len([k for k in m if "/entries/" in k])==146
    assert len([k for k in m if k.endswith("/SYSTEM.md")])==11
    with tempfile.TemporaryDirectory(prefix="atlas_records_stage_",dir=root.parent) as stage:
        pending=pathlib.Path(stage)/"verification_records"
        for k,b in m.items():
            p=pending/k; p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        assert all((pending/k).read_bytes()==b for k,b in m.items())
        assert not destination.exists()
        pending.rename(destination)
    assert all((destination/k).read_bytes()==b for k,b in m.items())
    print(json.dumps({**meta,"files_written":len(m),"report":str(destination/"REPORT.md")}),flush=True)

