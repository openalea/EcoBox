# Reading and writing in Python

## From a platform

A platform writes and reads its own simulations through its adapter. In openalea.metafspm:

```python
from openalea.metafspm.io.ecobox import export_scene, import_frame

export_scene("scene.glb", scene)                       # the scene now
data_structures = import_frame("scene.glb")            # metafspm's DataStructures, rebuilt bit for bit

recorder = SceneRecorder("outputs", frame_period="1 d")  # openalea.metafspm.scene.recorder: a frame every day
scene = Scene(planting, ..., recorder=recorder)
```

See [metafspm's documentation](https://github.com/openalea/metafspm) for the options.

## The format's own tables

`openalea.ecobox` reads any EcoBox file, whichever platform wrote it, into plain Python objects holding numpy arrays.

```python
from openalea import ecobox

frame = ecobox.read("scene.glb")
print(frame.time, frame.time_unit, frame.step)

roots = frame.data_structure("RootPopulation")
segments = roots.entity_set("SubOrgan")
segments.columns["length"]                      # a numpy array, one value per segment
segments.variables["length"]                    # Variable(unit='m', standard_name='length', kind='extensive', ...)
segments.columns["parent"]                      # the predecessor's id (-1: none)

for mesh in roots.meshes:
    mesh.positions                              # (vertices, 3)
    mesh.feature_rows["SubOrgan"]               # each vertex's row in the SubOrgan table
```

A frame is made of:

| Object | Holds |
|---|---|
| `Frame` | time, step, data structures, mappings |
| `DataStructure` | one population or grid: entity sets, relations, scalars, grid, meshes, origin |
| `EntitySet` | the entities of one scale: columns and their declarations (`Variable`) |
| `Relation` | an edge table between entity sets |
| `Mapping` | weights between the entities of two data structures |
| `Mesh` | triangles, each vertex linked to its entities |

Writing builds the same objects:

```python
import numpy as np
from openalea import ecobox

segments = ecobox.EntitySet("SubOrgan", rank=6, columns=dict(
    id=np.array([1, 2, 3]), label=np.array(["RootSegment"] * 3, dtype=object),
    parent=np.array([-1, 1, 2]), edge_type=np.array(["none", "successor", "successor"], dtype=object),
    length=np.array([0.01, 0.01, 0.004])),
    variables={"length": ecobox.Variable(unit="m", standard_name="length", kind="extensive")})
plant = ecobox.DataStructure("roots", entity_sets=[segments])
ecobox.write("roots.glb", ecobox.Frame([plant], time=0., time_unit="d"))
```

A sequence is a folder of frames with its index:

```python
ecobox.write_sequence("outputs/frames", frames)       # frame_000000.glb, ..., scene.ecobox.json
for frame in ecobox.read_sequence("outputs/frames/scene.ecobox.json"):
    ...
```

Instances of shared templates, their derived fields (`ecobox.evaluate`), shared parts and `.ecobox`
archives have their own page: [Instances, derived fields and archives](instances.md).

## Large frames: reading lazily

`ecobox.read(path, lazy=True)` maps the file in memory and parses only its JSON: names, declarations, ranks and
counts are there at once, and each column (and each mesh) is decoded when first read. A reader using a few columns of
a large frame decodes only those (a GroIMP frame of 7.4 MB with a 456,000-vertex mesh: 17 ms read whole, 0.8 ms for
one column). The frame holds the file until it is closed:

```python
with ecobox.read("plant.glb", lazy=True) as frame:
    segments = frame.data_structure("plant").entity_set("SubOrgan")
    lengths = segments.columns["length"]          # decoded now; the other columns are not
```

The ParaView reader and a coupling session's replay read frames this way (a replay decodes only the columns some
link uses). The reader opens each frame once for itself and its *Select at scale* filter, places the instances of the
visible instances layers only (`placed_meshes`, one row per triangle of the instances' ids and rows and of the layers'
colour variables), and leaves a hidden layer's to the filter, which places those of the entities it selects.

## The vocabulary

```python
from openalea.ecobox import vocabulary

vocabulary.standard_names()["water_potential"]          # its unit, kind, definition, platform names
vocabulary.platform_names("metafspm")                   # {"water_potential": "water_potential", "x1": "proximal_end_x", ...}
```

The full API is in the [Python API reference](api.md).
