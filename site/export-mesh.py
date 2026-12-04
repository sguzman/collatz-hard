"""Tessellate the frozen STEP with OCCT via OCP, without a desktop CAD session."""
import os, json, math
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location
reader = STEPControl_Reader()
assert reader.ReadFile(os.environ["CH04_STEP"]) == IFSelect_RetDone
assert reader.TransferRoots() > 0
shape = reader.OneShape()
assert not shape.IsNull()
box = Bnd_Box()
BRepBndLib.Add_s(shape, box)
xmin,ymin,zmin,xmax,ymax,zmax = box.Get()
bounds = [xmax-xmin,ymax-ymin,zmax-zmin]
assert abs(bounds[0]-100)<1 and abs(bounds[1]-70)<1, bounds
center = [(lo+hi)/2 for lo,hi in zip((xmin,ymin,zmin),(xmax,ymax,zmax))]
mesher = BRepMesh_IncrementalMesh(shape,0.15,False,0.4,True)
assert mesher.IsDone()
vertices,faces = [],[]
it = TopExp_Explorer(shape,TopAbs_FACE)
while it.More():
    face = TopoDS.Face_s(it.Current())
    loc = TopLoc_Location()
    tri = BRep_Tool.Triangulation_s(face,loc)
    if tri is not None and tri.NbTriangles():
        base = len(vertices)
        for i in range(1,tri.NbNodes()+1):
            point = tri.Node(i).Transformed(loc.Transformation())
            vertices.append([round(v-c,5) for v,c in zip((point.X(),point.Y(),point.Z()),center)])
        for i in range(1,tri.NbTriangles()+1):
            a,b,c = tri.Triangle(i).Get()
            if face.Orientation() == TopAbs_REVERSED:
                b,c = c,b
            faces.append([base+a-1,base+b-1,base+c-1])
    it.Next()
assert len(vertices)>1000 and len(faces)>1000
assert all(math.isfinite(v) for p in vertices for v in p)
assert all(0<=i<len(vertices) for f in faces for i in f)
with open(os.environ["CH04_MESH"],"w") as f:
    json.dump({"source":"CH04.step","bounds":bounds,"vertices":vertices,"faces":faces},f,separators=(",",":"))
print("PASS: actual STEP mesh",len(vertices),len(faces),bounds)
