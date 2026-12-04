"""Extract actual assembly instances and material colors from the frozen STEP."""
import os, json, math, collections
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ColorSurf, XCAFDoc_ColorGen
from OCP.Quantity import Quantity_Color
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDataStd import TDataStd_Name
from OCP.IFSelect import IFSelect_RetDone
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRep import BRep_Tool
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location

doc=TDocStd_Document(TCollection_ExtendedString("CH04"))
reader=STEPCAFControl_Reader()
reader.SetColorMode(True)
assert reader.ReadFile(os.environ["CH04_STEP"])==IFSelect_RetDone
assert reader.Transfer(doc)
st=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
ct=XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
shape=reader.Reader().OneShape()
box=Bnd_Box()
BRepBndLib.Add_s(shape,box)
xmin,ymin,zmin,xmax,ymax,zmax=box.Get()
bounds=[xmax-xmin,ymax-ymin,zmax-zmin]
assert abs(bounds[0]-100)<1 and abs(bounds[1]-70)<1,bounds
center=[(a+b)/2 for a,b in zip((xmin,ymin,zmin),(xmax,ymax,zmax))]
def label_color(label):
    for kind in (XCAFDoc_ColorSurf,XCAFDoc_ColorGen):
        c=Quantity_Color()
        if ct.GetColor_s(label,kind,c):
            return [round(c.Red(),5),round(c.Green(),5),round(c.Blue(),5)]
    return None
def seq(fn,label):
    s=TDF_LabelSequence()
    fn(label,s)
    return [s.Value(i) for i in range(1,s.Length()+1)]
vertices,faces,colors=[],[],[]
stats=collections.Counter()
def surface(face,loc,rgb):
    local=TopLoc_Location()
    tri=BRep_Tool.Triangulation_s(face,local)
    if tri is None or not tri.NbTriangles(): return
    base=len(vertices)
    tr=loc.Multiplied(local).Transformation()
    for i in range(1,tri.NbNodes()+1):
        point=tri.Node(i).Transformed(tr)
        vertices.append([round(v-c,5) for v,c in zip((point.X(),point.Y(),point.Z()),center)])
    for i in range(1,tri.NbTriangles()+1):
        a,b,c=tri.Triangle(i).Get()
        if face.Orientation()==TopAbs_REVERSED: b,c=c,b
        faces.append([base+a-1,base+b-1,base+c-1])
        colors.append(rgb)
def name_of(label):
    attr=TDataStd_Name()
    if label.FindAttribute(TDataStd_Name.GetID_s(),attr):
        return attr.Get().ToExtString()
    return ""
# The frozen STEP contains only one explicit COLOUR_RGB (board substrate).
# Assign a clearly documented illustrative palette to unstyled component bodies.
def illustrative(name):
    n=name.lower()
    for key,rgb in [
        ("r_axial", [.78,.61,.36]),("sw_dip",[.10,.32,.76]),
        ("dip-16",[.13,.14,.16]),("led_d3",[.85,.045,.045]),
        ("c_disc",[.78,.35,.12]),("pinheader",[.19,.19,.20]),
        ("jst_xh",[.91,.89,.80]),("cp_radial",[.12,.32,.66]),
        ("pcb",[.22,.38,.28])]:
        if key in n:return rgb
    return [.55,.55,.55]
def walk(label,loc,inherited=None):
    own=label_color(label) or inherited
    if st.IsReference_s(label):
        target=TDF_Label()
        assert st.GetReferredShape_s(label,target)
        walk(target,loc.Multiplied(st.GetLocation_s(label)),own)
        return
    children=seq(st.GetComponents_s,label)
    if children:
        for child in children: walk(child,loc,own)
        return
    s=st.GetShape_s(label)
    if s.IsNull(): return
    stats["parts"]+=1
    name=name_of(label)
    fallback=illustrative(name)
    print("Part",name,"native",own,"display fallback",fallback,flush=True)
    subcolors=[]
    def collect_sub(parent,base_color):
        for sub in seq(st.GetSubShapes_s,parent):
            rgb=label_color(sub) or base_color
            if rgb:
                subshape=st.GetShape_s(sub)
                ex=TopExp_Explorer(subshape,TopAbs_FACE)
                while ex.More():
                    subcolors.append((TopoDS.Face_s(ex.Current()),rgb))
                    ex.Next()
            collect_sub(sub,rgb)
    collect_sub(label,own)
    mesher=BRepMesh_IncrementalMesh(s,.15,False,.4,True)
    assert mesher.IsDone()
    ex=TopExp_Explorer(s,TopAbs_FACE)
    while ex.More():
        face=TopoDS.Face_s(ex.Current())
        rgb=None
        for sub,c in reversed(subcolors):
            if face.IsSame(sub):
                rgb=c
                break
        if rgb is None:
            for kind in (XCAFDoc_ColorSurf,XCAFDoc_ColorGen):
                c=Quantity_Color()
                if ct.GetColor(face,kind,c):
                    rgb=[round(c.Red(),5),round(c.Green(),5),round(c.Blue(),5)]
                    break
        rgb=rgb or own
        stats["colored" if rgb else "uncolored"]+=1
        surface(face,loc,rgb or fallback)
        ex.Next()
roots=TDF_LabelSequence()
st.GetFreeShapes(roots)
for i in range(1,roots.Length()+1): walk(roots.Value(i),TopLoc_Location())
palette=collections.Counter(map(tuple,colors))
print("Assembly extraction:",stats,"palette:",palette.most_common(20),flush=True)
assert len(vertices)>1000 and len(faces)>1000
assert len(palette)>=6,"Component display palette incomplete"
assert all(math.isfinite(v) for p in vertices for v in p)
assert all(0<=i<len(vertices) for f in faces for i in f)
mesh_bounds=[max(p[i] for p in vertices)-min(p[i] for p in vertices) for i in range(3)]
assert all(abs(a-b)<.3 for a,b in zip(mesh_bounds,bounds)),(mesh_bounds,bounds)
with open(os.environ["CH04_MESH"],"w") as f:
    json.dump({"source":"CH04.step","bounds":bounds,"vertices":vertices,"faces":faces,"colors":colors,"appearance":"Native STEP board color; illustrative component-family colors"},f,separators=(",",":"))
print("PASS: actual STEP mesh",len(vertices),len(faces),bounds,"colors",len(palette))
