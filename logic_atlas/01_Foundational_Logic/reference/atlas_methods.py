"""Compatibility facade for reference CLI; canonical implementations are in numbered folders."""
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path

def _load(section, file):
    root = Path(__file__).resolve().parents[2]
    folder, = root.glob(f"{section:02d}_*")
    spec = spec_from_file_location(f"atlas_section_{section}_{file}", folder / (file+".py"))
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ds = _load(2, "dempster_shafer")
mass_assignment, belief_bounds, combine_dempster = ds.mass_assignment, ds.belief_bounds, ds.combine_dempster
grounded = _load(7, "grounded").grounded
fca_closure = _load(8, "formal_concepts").fca_closure
