"""
EcoBox: an exchange format for whole FSPM scenes. This package is its Python reference implementation: the codec
(openalea.ecobox.codec), the validator (openalea.ecobox.validate), the display copies (openalea.ecobox.display), the vocabulary
(openalea.ecobox.vocabulary), instances and their derived fields (openalea.ecobox.instances), shared parts
(openalea.ecobox.parts) and archives (openalea.ecobox.archive). See the specification in the repository's spec/ folder.
"""
SPECIFICATION_VERSION = "0.4"

from openalea.ecobox.model import (DataStructure, DerivedField, EntitySet, Frame, Grid, InstanceSet,  # noqa: E402
                           Mapping, Mesh, NO_ID, Operator, Ragged, Relation, Table, Template, Update, Variable,
                           column_major)
from openalea.ecobox.codec import (from_bytes, part_bytes, read, read_index, read_part, read_sequence,  # noqa: E402
                           to_bytes, write, write_index, write_parts, write_sequence)
from openalea.ecobox.parts import MissingPartError, prune_parts  # noqa: E402
from openalea.ecobox.instances import evaluate, placed_meshes  # noqa: E402
from openalea.ecobox.archive import ArchiveCheckError, check_archive, pack, unpack  # noqa: E402

__all__ = ["SPECIFICATION_VERSION", "ArchiveCheckError", "DataStructure", "DerivedField", "EntitySet", "Frame", "Grid", "InstanceSet",
           "Mapping", "Mesh", "MissingPartError", "NO_ID", "Operator", "Ragged", "Relation", "Table", "Template",
           "Update", "Variable", "check_archive", "column_major", "evaluate", "from_bytes", "pack", "part_bytes", "placed_meshes",
           "prune_parts", "read", "read_index", "read_part", "read_sequence", "to_bytes", "unpack", "write",
           "write_index", "write_parts", "write_sequence"]
