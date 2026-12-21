"""Bring one editable, solid-colour part into the current IR group."""

from io import BytesIO


def add_part(mesh, paint, path):
    """Read metres in the mesh's local frame (-X forward, +Y up)."""
    import numpy as np
    import trimesh

    data = path.read_bytes()
    objects = faces = 0
    for line in data.splitlines():
        fields = line.partition(b"#")[0].split()
        if not fields:
            continue
        key, *values = fields
        if key == b"o":
            objects += 1
        elif (
            key == b"f"
            and len(values) == 3
            and all(v.isdigit() and int(v) for v in values)
        ):
            faces += 1
        elif (key == b"v" and len(values) == 3) or key == b"s":
            continue
        else:
            raise ValueError(
                f"{path}: export only triangulated positions, no UV, normals or materials"
            )
    if objects > 1 or not faces:
        raise ValueError(f"{path}: expected one triangulated object")

    part = trimesh.load_mesh(
        BytesIO(data), file_type="obj", process=False, skip_materials=True
    )
    if len(part.faces) != faces or not np.isfinite(part.vertices).all():
        raise ValueError(f"{path}: missing faces or invalid positions")
    group = mesh.faces[mesh.group]
    start = len(group)
    for triangle in part.triangles:
        mesh.face(paint, *triangle.tolist())
    if len(group) - start != faces:
        raise ValueError(f"{path}: triangle collapsed at IR export precision")
