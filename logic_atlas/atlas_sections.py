"""Local loader for fixed numbered folders; never imports caller-selected paths."""
from importlib.util import module_from_spec, spec_from_file_location
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent

@lru_cache(maxsize=11)
def section(number):
    if type(number) is not int or not 1<=number<=11: raise ValueError("section 1..11 required")
    folder, = (p for p in ROOT.glob(f"{number:02d}_*") if p.is_dir())
    spec = spec_from_file_location(f"atlas_section_{number:02d}",folder/"operations.py")
    m = module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
