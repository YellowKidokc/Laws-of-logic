import json,subprocess,sys,unittest
from pathlib import Path
from atlas_sections import section,ROOT

class Catalog(unittest.TestCase):
    def test_catalog_rows_and_operation_routes(self):
        intake=json.loads((ROOT/'intake.json').read_text(encoding='utf-8'))['rows']
        folders=[p for p in sorted(ROOT.glob('[0-9][0-9]_*')) if p.is_dir()]
        self.assertEqual(len(folders),11)
        row_list=sum((json.loads((p/'registry.json').read_text(encoding='utf-8')) for p in folders),[])
        ids={x['id'] for x in row_list}
        self.assertEqual(len(ids),len(row_list))
        self.assertEqual([x['id'] for x in intake],[x['id'] for x in row_list])
        ref_modes={x['mode'] for x in json.loads((folders[0]/'reference'/'examples.json').read_text(encoding='utf-8'))}
        for x in row_list:
            self.assertIn(x['status'],{'scoped_python_or_shared_primitive','mapped_not_implemented'})
            self.assertTrue((ROOT/x['github_map']).is_file())
            for key in x['code_routes']:
                if key.startswith('ref:'): self.assertIn(key[4:],ref_modes)
                elif key in ids: self.assertNotEqual(key,x['id'])
                else: self.assertTrue(callable(getattr(section(int(x['id'][:2])),key)), key)

    def test_semantic_dedup_respects_context(self):
        s=section(1); p,q=['atom','P'],['atom','Q']
        self.assertEqual(s.classical_equivalent(['implies',p,q],['or',['not',p],q])['status'],'equivalent_in_context')
        self.assertEqual(s.classical_equivalent(p,q)['status'],'different_in_context')
        self.assertEqual(s.classical_equivalent(p,q,[p,['not',p]])['status'],'inconsistent_context_no_merge')
        self.assertEqual(s.classical_equivalent(p,q,[p,q])['status'],'equivalent_in_context')

    def test_packaged_json_entrypoint_and_refusal(self):
        host=subprocess.run([sys.executable,'-B',str(ROOT/'run_atlas.py')],check=True,capture_output=True)
        rows=json.loads(host.stdout)
        self.assertEqual([i['section'] for i in rows],list(range(1,12)))
        self.assertEqual(rows[4]['result']['path'],['s0','s1','bad'])
        self.assertEqual(rows[7]['result']['supported'],['B','C'])
        self.assertEqual(host.stdout.replace(b'\r\n',b'\n'),(ROOT/'receipts'/'eleven_sections.json').read_bytes())

if __name__ == '__main__': unittest.main()
