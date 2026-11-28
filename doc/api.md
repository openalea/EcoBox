# Python API

`openalea.ecobox` is the reference codec: reading and writing frames and sequences, the validator, display copies,
the vocabulary and units.

## Reading and writing

```{eval-rst}
.. automodule:: openalea.ecobox.codec
   :members: read, write, from_bytes, to_bytes, write_sequence, read_sequence, write_index, read_index,
             write_parts, part_bytes, read_part, frame_part_keys
```

## The data model

```{eval-rst}
.. automodule:: openalea.ecobox.model
   :members: Frame, DataStructure, EntitySet, Relation, Table, Grid, Mesh, Mapping, Variable, Update, LazyColumns, LazyList,
             InstanceSet, Template, Operator, DerivedField, Ragged, column_major
```

## Validation

```{eval-rst}
.. automodule:: openalea.ecobox.validate
   :members: validate_file, validate_bytes, validate_sequence, Report, Issue
```

## Display copies

```{eval-rst}
.. automodule:: openalea.ecobox.display
   :members: add_display, remove_display
```

## Instances, derived fields and shared parts

```{eval-rst}
.. automodule:: openalea.ecobox.instances
   :members: evaluate, placed_meshes, find_instance_set, PlacedMeshes

.. automodule:: openalea.ecobox.parts
   :members: Parts, MissingPartError, prune_parts, content_key, part_file
```

## Archives

```{eval-rst}
.. automodule:: openalea.ecobox.archive
   :members: pack, check_archive, ArchiveCheckError, unpack, read_bytes, exists, split
```

## Views

```{eval-rst}
.. automodule:: openalea.ecobox.views
   :members: read_views, write_views, views_path, check_views, configuration, configuration_names, selected,
             display_settings, layer_from_display, save_configuration, block_selector
```

## Vocabulary and units

```{eval-rst}
.. automodule:: openalea.ecobox.vocabulary
   :members: standard_names, platform_names, labels, enums, version

.. automodule:: openalea.ecobox.ucum
   :members: dimension, is_valid, convertible, conversion_factor
```

## Comparing with expected values

```{eval-rst}
.. automodule:: openalea.ecobox.compare
   :members: compare, compare_files, compare_all
```

## Expected values

```{eval-rst}
.. automodule:: openalea.ecobox.dump
   :members: frame_to_dict
```

## Coupling

```{eval-rst}
.. automodule:: openalea.ecobox.coupling.messages
   :members: Declaration, EntitySetSpec, VariableSpec, Link, CouplingError

.. automodule:: openalea.ecobox.coupling.participant
   :members: Participant, Turn

.. automodule:: openalea.ecobox.coupling.coordinator
   :members: Coordinator

.. automodule:: openalea.ecobox.coupling.resolution
   :members: resolve, stages, Coupling

.. automodule:: openalea.ecobox.coupling.replay
   :members: Replay

.. automodule:: openalea.ecobox.coupling.conformance
   :members: run_session, run_all, subject
```

## Command line

```{eval-rst}
.. automodule:: openalea.ecobox.cli
```
