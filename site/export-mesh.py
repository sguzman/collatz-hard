"""Run using FreeCADCmd; export actual STEP tessellation, not approximated parts."""
import os, json, math
import Part
shape = Part.read(os.environ["CH04_STEP"])
assert not shape.isNull()
box = shape.BoundBox
assert abs(box.XLength-100)<1 and abs(box.YLength-70)<1, str(box)
vertices, faces = shape.tessellate(0.15)
assert len(vertices)>1000 and len(faces)>1000
center = box.Center
points = [[round(v.x-center.x,5),round(v.y-center.y,5),round(v.z-center.z,5)] for v in vertices]
assert all(math.isfinite(x) for v in points for x in v)
with open(os.environ["CH04_MESH"],"w") as f:
    json.dump({"source":"CH04.step","bounds":[box.XLength,box.YLength,box.ZLength],"vertices":points,"faces":[list(t) for t in faces]},f,separators=(",",":"))
print("PASS: actual STEP mesh",len(points),len(faces),box)
