import sys; sys.path.insert(0,'.')
import render_turnfix as rt
import numpy as np
nodes, params, textures = rt.load_inp(sys.argv[1] if len(sys.argv)>1 else "Ashes_turnfix2.inp")
by_name={n["name"]:n for n in nodes.values() if n.get("type")=="Part"}
def audit(pose_ax, pose_ay, label):
    tot_flip=0; worst=[]
    for name,n in by_name.items():
        if name=="03_face_underplate": continue
        m=n["mesh"]; v=np.array(m["verts"]).reshape(-1,2); uv=np.array(m["uvs"]).reshape(-1,2)
        px,py=uv[:,0]*400, uv[:,1]*864
        ax_=np.polyfit(v[:,0],px,1); ay_=np.polyfit(v[:,1],py,1)
        dst=np.column_stack([px,py]).astype(float)
        for pid,val in (("ParamAngleX",pose_ax),("ParamAngleY",pose_ay)):
            if val!=0:
                off=rt.interp_offsets(params[pid],val,n["uuid"])
                if off is not None: dst=dst+off*np.array([ax_[0],ay_[0]])
        idx=np.array(m["indices"]).reshape(-1,3)
        def areas(P):
            a,b,c=P[idx[:,0]],P[idx[:,1]],P[idx[:,2]]
            return 0.5*((b[:,0]-a[:,0])*(c[:,1]-a[:,1])-(b[:,1]-a[:,1])*(c[:,0]-a[:,0]))
        A0=areas(np.column_stack([px,py])); A1=areas(dst)
        flip=int(np.sum((A0*A1)<0)); tot_flip+=flip
        with np.errstate(divide='ignore',invalid='ignore'):
            r=np.where(np.abs(A0)>1e-9, A1/A0, 1.0)
        bad=int(np.sum((r<0.3)|(r>3.0)))
        if flip or bad: worst.append((name,flip,bad,round(float(r.min()),2),round(float(r.max()),2)))
    print(f"{label}: total flipped={tot_flip}")
    for w in worst: print("   ",w)
audit(-30,0,"LEFT"); audit(30,0,"RIGHT"); audit(0,-30,"NOD")
