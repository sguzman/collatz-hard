"""Tessellate the frozen STEP with OCCT via OCP, without a desktop CAD session."""
import os, json, math
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorSurf, XCAFDoc_ColorGen
from OCP.Quantity import Quantity_Color
from OCP.TDF import TDF_LabelSequence
from OCP.IFSelect import IFSelect_RetDone
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED, TopAbs_FORWARD as TopAbs_FACE_FORWARD
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location
doc = TDocStd_Document(TCollection_ExtendedString("CH04"))
reader = STEPCAFControl_Reader()
reader.SetColorMode(True)
assert reader.ReadFile(os.environ["CH04_STEP"]) == IFSelect_RetDone
assert reader.Transfer(doc)
shape_tool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
color_tool = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
shape = reader.Reader().OneShape()
# Read actual STEP appearance through XCAF shape and face assignments.
def color_for(s):
    color=Quantity_Color()
    for kind in (XCAFDoc_ColorSurf,XCAFDoc_ColorGen):
        if color_tool.GetColor(s,kind,color):
            return [round(color.Red(),5),round(color.Green(),5),round(color.Blue(),5)]
    return None
# STEP assembly instances can differ from definition shapes by a location.
# Index colors by unlocated face identity as well as full located shape.
face_colors={}
def collect(label,inherited=None):
    s=shape_tool.GetShape_s(label)
    if s.IsNull(): return
    color=Quantity_Color()
    own=inherited
    for kind in (XCAFDoc_ColorSurf,XCAFDoc_ColorGen):
        if color_tool.GetColor_s(label,kind,color):
            own=[round(color.Red(),5),round(color.Green(),5),round(color.Blue(),5)]
            break
    children=TDF_LabelSequence()
    shape_tool.GetSubShapes_s(label,children)
    for i in range(1,children.Length()+1):
        collect(children.Value(i),own)
    components=TDF_LabelSequence()
    shape_tool.GetComponents_s(label,components)
    for i in range(1,components.Length()+1):
        collect(components.Value(i),own)
    if own:
        ex=TopExp_Explorer(s,TopAbs_FACE)
        while ex.More():
            f=TopoDS.Face_s(ex.Current())
            face_colors.setdefault(f.Located(TopLoc_Location()).Oriented(TopAbs_FACE_FORWARD),own)
            ex.Next()
labels=TDF_LabelSequence()
shape_tool.GetShapes(labels)
for i in range(1,labels.Length()+1): collect(labels.Value(i))
assert not shape.IsNull()
box = Bnd_Box()
BRepBndLib.Add_s(shape, box)
xmin,ymin,zmin,xmax,ymax,zmax = box.Get()
bounds = [xmax-xmin,ymax-ymin,zmax-zmin]
assert abs(bounds[0]-100)<1 and abs(bounds[1]-70)<1, bounds
center = [(lo+hi)/2 for lo,hi in zip((xmin,ymin,zmin),(xmax,ymax,zmax))]
mesher = BRepMesh_IncrementalMesh(shape,0.15,False,0.4,True)
assert mesher.IsDone()
vertices,faces,colors = [],[],[]
it = TopExp_Explorer(shape,TopAbs_FACE)
while it.More():
    face = TopoDS.Face_s(it.Current())
    loc = TopLoc_Location()
    tri = BRep_Tool.Triangulation_s(face,loc)
    if tri is not None and tri.NbTriangles():
        base = len(vertices)
        rgb = color_for(face) or face_colors.get(face.Located(TopLoc_Location()).Oriented(TopAbs_FACE_FORWARD)) or [0.55,0.55,0.55]
        for i in range(1,tri.NbNodes()+1):
            point = tri.Node(i).Transformed(loc.Transformation())
            vertices.append([round(v-c,5) for v,c in zip((point.X(),point.Y(),point.Z()),center)])
        for i in range(1,tri.NbTriangles()+1):
            a,b,c = tri.Triangle(i).Get()
            if face.Orientation() == TopAbs_REVERSED:
                b,c = c,b
            faces.append([base+a-1,base+b-1,base+c-1])
            colors.append(rgb)
    it.Next()
assert len(vertices)>1000 and len(faces)>1000
assert len(set(map(tuple,colors)))>=4, "STEP color extraction incomplete"
print("PASS: STEP material colors",len(set(map(tuple,colors))))
assert all(math.isfinite(v) for p in vertices for v in p)
assert all(0<=i<len(vertices) for f in faces for i in f)
with open(os.environ["CH04_MESH"],"w") as f:
    json.dump({"source":"CH04.step","bounds":bounds,"vertices":vertices,"faces":faces,"colors":colors},f,separators=(",",":"))
print("PASS: actual STEP mesh",len(vertices),len(faces),bounds)
