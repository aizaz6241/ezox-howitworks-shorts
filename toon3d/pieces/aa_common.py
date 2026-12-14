"""Shared helpers for library pieces (loaded first: file name starts with 'aa_').

Adds to H:
  H.nodemat(name) -> (material, nodes, links, out_node)       empty node material to build on
  H.principled(nt) -> Principled BSDF node
  H.tex_obj(nt) -> Texture Coordinate node (use .outputs["Object"])
  H.ramp(nt, stops) -> ColorRamp node, stops = [(pos, "#hex"), ...]
  H.emit_mat(color, strength) -> simple glowing material
  H.cut_ground(cutter) -> boolean-cut every big flat ground slab of the set with `cutter` (for holes, pits)
  H.key_every_frame(obj, fn) -> fn(u, t) sets obj props; keyframes location/rotation/scale each frame
"""


def register(H):
    bpy, math = H.bpy, H.math

    def nodemat(name):
        m = bpy.data.materials.new(name); m.use_nodes = True
        nt = m.node_tree
        for n in list(nt.nodes):
            nt.nodes.remove(n)
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        return m, nt.nodes, nt.links, out

    def principled(nt_nodes):
        return nt_nodes.new("ShaderNodeBsdfPrincipled")

    def tex_obj(nt_nodes):
        return nt_nodes.new("ShaderNodeTexCoord")

    def ramp(nt_nodes, stops):
        r = nt_nodes.new("ShaderNodeValToRGB")
        els = r.color_ramp.elements
        while len(els) < len(stops):
            els.new(0.5)
        for el, (pos, col) in zip(els, stops):
            el.position = pos; el.color = (*H.hexrgb(col), 1)
        return r

    def emit_mat(color, strength=3.0):
        m, N, L, out = nodemat("emit")
        e = N.new("ShaderNodeEmission")
        e.inputs["Color"].default_value = (*H.hexrgb(color), 1); e.inputs["Strength"].default_value = strength
        L.new(e.outputs[0], out.inputs["Surface"])
        return m

    def cut_ground(cutter):
        for o in list(H.COL.objects):
            if o.type != "MESH" or o is cutter or o.parent is not None:
                continue
            d = o.dimensions
            if d.x >= 15 and d.y >= 1.5 and d.z <= 0.5 and o.location.z <= 0.05:
                mod = o.modifiers.new("hole", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = cutter
                mod.solver = "EXACT"
        cutter.hide_render = True; cutter.display_type = "WIRE"; cutter.visible_camera = False

    def key_every_frame(obj, fn):
        for f in range(1, H.NF + 1):
            u = (f - 1) / max(1, H.NF - 1)
            fn(u, (f - 1) / H.FPS)
            obj.keyframe_insert("location", frame=f)
            obj.keyframe_insert("rotation_euler", frame=f)
            obj.keyframe_insert("scale", frame=f)

    H.nodemat, H.principled, H.tex_obj, H.ramp = nodemat, principled, tex_obj, ramp
    H.emit_mat, H.cut_ground, H.key_every_frame = emit_mat, cut_ground, key_every_frame
    return {}
