"""The JSON Schemas of EcoBox (spec/schema/): ecobox_scene.schema.json (the ECOBOX_scene extension),
index.schema.json (a sequence's scene.ecobox.json), views.schema.json (a sequence's views.json) and coupling.schema.json
(a coupling session's messages)."""
import json
from functools import lru_cache

from openalea.ecobox import _spec


@lru_cache(maxsize=None)
def load(name: str) -> dict:
    with open(_spec.path("schema", f"{name}.schema.json"), encoding="utf-8") as file:
        return json.load(file)
