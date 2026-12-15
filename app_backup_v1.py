import streamlit as st
from content import DATA
from extras import diagram, report
import numpy as np
import pandas as pd
import control as ct
import plotly.graph_objects as go

st.set_page_config(page_title="BioControl Virtual Laboratory",page_icon="🧪",layout="wide")
names=["Mathematical modelling","Transfer function analysis","First-order response","Second-order response","Mechanical translation","Mechanical rotation","Block diagram reduction","Time-domain specifications","Routh–Hurwitz stability","Root locus","Bode plot","Nyquist plot","P / PI / PID control","Body temperature regulation","Blood glucose regulation","Blood pressure regulation","Respiratory regulation","Pupil control"]
st.sidebar.title("KIT | BioControl VLab 2.0")
st.sidebar.caption("Department of Biomedical Engineering")
with st.sidebar.expander("Student details"):
    student=st.text_input("Student name",max_chars=100)
    reg=st.text_input("Register number",max_chars=40)
    section=st.text_input("Class / section",max_chars=60)
st.sidebar.caption("Details are used for your report; no central student database.")
st.markdown("### KIT – Kalaignar Karunanidhi Institute of Technology")
st.caption("Department of Biomedical Engineering | Virtual Laboratory V2.0")
i=st.sidebar.selectbox("Select experiment",range(18),format_func=lambda n:f"{n+1:02d} · {names[n]}")
st.title(f"{i+1:02d} | {names[i]}")
st.caption("Interactive educational simulations • SI units unless specified • Not a clinical decision tool")
theory,formula,procedure,question,correct,wrong1,wrong2=DATA[i]
with st.expander("Aim, theory and procedure",expanded=True):
    st.write("Aim: Investigate "+names[i].lower()+" and interpret the system response.")
    st.write(theory); st.latex(formula); st.write("Procedure: "+procedure)
s=ct.tf("s")
def slider(label,lo,hi,v,step=.1):
    return st.sidebar.slider(label,float(lo),float(hi),float(v),float(step))
def plot(x,ys,xlabel,ylabel):
    f=go.Figure()
    for label,y in ys.items(): f.add_scatter(x=x,y=np.asarray(y).real,name=label,mode="lines")
    f.update_layout(xaxis_title=xlabel,yaxis_title=ylabel,template="plotly_white",height=440)
    st.plotly_chart(f,use_container_width=True)
def tf_input():
    a=st.sidebar.text_input("Numerator coefficients","1")
    b=st.sidebar.text_input("Denominator coefficients","1, 2, 1")
    try:
        n=[float(x) for x in a.split(",")]; d=[float(x) for x in b.split(",")]
        if not np.all(np.isfinite(n+d)) or d[0]==0 or len(n)>len(d): raise ValueError()
        return ct.tf(n,d)
    except Exception:
        st.error("Enter finite comma-separated coefficients for a proper transfer function with nonzero leading denominator.")
        st.stop()
def routh(d):
    d=np.asarray(d,float); n=len(d); r=np.zeros((n,(n+1)//2))
    r[0,:len(d[::2])]=d[::2]
    if n>1:r[1,:len(d[1::2])]=d[1::2]
    notes=[]
    for j in range(1,n):
        if np.allclose(r[j],0,atol=1e-12):
            power=n-j
            r[j]=r[j-1]*np.maximum(power-2*np.arange(r.shape[1]),0)
            notes.append("Zero row: auxiliary polynomial derivative used.")
        if abs(r[j,0])<1e-12:
            r[j,0]=1e-8; notes.append("Zero pivot: positive epsilon approximation used.")
        if j+1<n:
            r[j+1,:-1]=(r[j,0]*r[j-1,1:]-r[j-1,0]*r[j,1:])/r[j,0]
    return r,notes
aim="Observe the effect of parameter variation on the system response."
baseline=0.; units="Output"; disturbance=None
if i==0:
    st.markdown("Model a dynamic process using **a₂ y″ + a₁ y′ + a₀ y = b u** with zero initial conditions.")
    a2=slider("a₂",.1,10,1); a1=slider("a₁",.1,10,2); a0=slider("a₀",.1,10,1); b=slider("b",.1,10,1)
    G=ct.tf([b],[a2,a1,a0])
elif i in [1,7,8,9,10,11]: G=tf_input()
elif i==2:
    k=slider("Gain",.1,10,1); tau=slider("Time constant (s)",.1,20,2); G=k/(tau*s+1)
elif i==3:
    w=slider("Natural frequency (rad/s)",.1,10,2); z=slider("Damping ratio",0,2,.4,.05); G=w*w/(s*s+2*z*w*s+w*w)
elif i in [4,5]:
    m=slider("Mass (kg)" if i==4 else "Inertia (kg m²)",.1,20,1)
    b=slider("Viscous damping",.1,20,2); k=slider("Spring stiffness",.1,30,5)
    G=1/(m*s*s+b*s+k); units="Displacement (m)" if i==4 else "Angle (rad)"
    st.markdown("Force/torque balance: inertia × acceleration + damping × velocity + stiffness × displacement = input.")
elif i==6:
    a=slider("Forward gain 1",.1,10,2); b=slider("Forward gain 2",.1,10,1); h=slider("Feedback gain",.1,5,1)
    g1=a/(s+1); g2=b/(2*s+1)
    topology=st.sidebar.radio("Topology",["Series","Parallel","Negative feedback"])
    G=ct.series(g1,g2) if topology=="Series" else ct.parallel(g1,g2) if topology=="Parallel" else ct.feedback(g1*g2,h)
    st.write("G₁ ="); st.latex(ct.series(g1)._repr_latex_().strip("$")) if False else st.code(str(g1))
    st.write("G₂ ="); st.code(str(g2))
elif i==12:
    plant=tf_input(); kind=st.sidebar.radio("Controller",["P","PI","PID"])
    kp=slider("Kp",0,20,2); ki=slider("Ki",0,10,1) if kind!="P" else 0; kd=slider("Kd",0,10,.5) if kind=="PID" else 0
    C=ct.tf([kp],[1])
    if ki:C+=ki/s
    if kd:C+=kd*s/(.05*s+1)
    G=ct.feedback(C*plant,1); st.code(str(C)); st.caption("Derivative uses a 0.05 s filter.")
else:
    configs=[(37,"Temperature (°C)",60,1,"Thermal disturbance"),(90,"Glucose (mg/dL)",120,1,"Meal disturbance"),(95,"Mean arterial pressure (mmHg)",10,1,"Pressure disturbance"),(15,"Respiratory rate (breaths/min)",5,1,"Ventilation demand"),(4,"Pupil diameter (mm)",1,1,"Light disturbance")]
    baseline,units,tau0,k0,dl=configs[i-13]
    st.info("Illustrative linearized negative-feedback model around a nominal baseline. Parameters are teaching assumptions, not fitted physiological values.")
    tau=slider("Plant time constant (s)",.1,300,tau0); gain=slider("Plant gain",.1,5,k0); kp=slider("Feedback controller gain",.1,10,2)
    P=gain/(tau*s+1); G=ct.feedback(kp*P,1)
    disturbance=(ct.feedback(P,kp),slider(dl+" (model units)",-20,20,1))
    st.markdown("Reference → controller → physiological plant → measured output → negative feedback. Disturbance enters the plant input.")
st.subheader("Animated signal-flow diagram")
labels=["Input", "Dynamic system", "Output"]
if i>=13: labels[1]=["Thermal regulation","Glucose regulation","Pressure regulation","Respiratory regulation","Pupil reflex"][i-13]
if i==12: labels[1]="Controller + plant"
if i==6: labels=["G1","G1 + G2" if topology=="Parallel" else "G1 × G2","Output"]
diagram(labels,feedback=(i>=12 or (i==6 and topology=="Negative feedback")),parallel=(i==6 and topology=="Parallel"))
st.caption("Animated schematic of signal flow, not a physical animation of the calculated response.")
st.subheader("System model")
st.code(str(G))
poles=ct.poles(G)
stable=bool(np.all(np.real(poles)<-1e-9))
a,b,c=st.columns(3)
a.metric("Stability","Asymptotically stable" if stable else "Not asymptotically stable")
b.metric("Poles",len(poles)); c.metric("Zeros",len(ct.zeros(G)))
st.write("Poles:",[str(complex(round(x.real,4),round(x.imag,4))) for x in poles])
if i==8:
    r,notes=routh(G.den[0][0]); st.dataframe(pd.DataFrame(r,index=[f"s^{len(r)-1-j}" for j in range(len(r))]))
    st.write("First-column sign changes:",int(np.sum(np.diff(np.sign(r[:,0]))!=0)))
    for note in notes: st.warning(note)
    st.caption("Numerical poles independently check stability, including imaginary-axis cases.")
if i==9:
    gains=np.r_[0,np.logspace(-3,4,400)]
    data=ct.root_locus_map(G,gains=gains)
    f=go.Figure()
    for j in range(data.loci.shape[1]):
        f.add_scatter(x=data.loci[:,j].real,y=data.loci[:,j].imag,mode="lines",name=f"Branch {j+1}")
    f.add_vline(x=0,line_dash="dash"); f.update_layout(xaxis_title="Real",yaxis_title="Imaginary",height=440)
    st.plotly_chart(f,use_container_width=True)
if i in [10,11]:
    w=np.logspace(-3,3,800); H=np.array([complex(ct.evalfr(G,1j*x)) for x in w])
    if i==10:
        for y,label in [(20*np.log10(np.maximum(abs(H),1e-15)),"Magnitude (dB)"),(np.unwrap(np.angle(H))*180/np.pi,"Phase (degrees)")]:
            f=go.Figure(go.Scatter(x=w,y=y)); f.update_xaxes(type="log",title="Frequency (rad/s)"); f.update_yaxes(title=label); st.plotly_chart(f,use_container_width=True)
        gm,pm,wcg,wcp=ct.margin(G); st.write("Gain margin (ratio):",gm,"Phase margin (degrees):",pm)
    else:
        f=go.Figure(); f.add_scatter(x=H.real,y=H.imag,name="Positive frequencies"); f.add_scatter(x=H.real,y=-H.imag,name="Negative frequencies"); f.add_scatter(x=[-1],y=[0],mode="markers",name="Critical point")
        f.update_layout(xaxis_title="Real",yaxis_title="Imaginary"); st.plotly_chart(f,use_container_width=True)
        st.caption("Sampled frequency locus; imaginary-axis poles require contour indentation for a formal Nyquist test.")
duration=slider("Simulation duration (s)",1,1000,200 if i>=13 else 20,1)
amplitude=slider("Step amplitude",.1,10,1)
t=np.linspace(0,duration,1500)
summary="Response unavailable"
try:
    _,y=ct.step_response(G,T=t); y=np.asarray(y)*amplitude
    if disturbance:
        _,d=ct.step_response(disturbance[0],T=t); y+=np.asarray(d)*disturbance[1]
    y+=baseline
    summary=f"Duration: {duration:g} s; input amplitude: {amplitude:g}; final sampled output: {y[-1]:.5g}; peak sampled output: {np.max(y):.5g}; stability: {stable}"
    st.subheader("Step response")
    plot(t,{"Response":y,"Reference":np.full_like(t,baseline+amplitude)},"Time (s)",units)
    if stable and not disturbance:
        try:
            info=ct.step_info(G*amplitude,T=t)
            summary += "\n"+"; ".join(f"{k}: {v:.5g}" for k,v in info.items())
            st.dataframe(pd.DataFrame({"Specification":list(info),"Value":list(info.values())}),hide_index=True)
        except Exception: st.warning("Time specifications unavailable for this model or simulation window.")
    df=pd.DataFrame({"time_s":t,"response":y,"reference":baseline+amplitude})
    st.download_button("Download experiment data (CSV)",df.to_csv(index=False),f"experiment_{i+1}.csv","text/csv")
except Exception as e: st.warning(f"Response calculation failed: {e}")
with st.expander("Laboratory worksheet",expanded=True):
    st.write("Aim:",aim)
    st.write("Procedure: Set parameters, observe plots, change one parameter, compare results, and export the data.")
    observation=st.text_area("Observations and inference",key=f"obs{i}")
    st.download_button("Download observation sheet",f"Experiment {i+1}: {names[i]}\nModel: {G}\nObservations: {observation}",f"experiment_{i+1}_notes.txt")

st.subheader("Self-assessment")
questions=[(question,correct,[wrong1,wrong2]),("What should be held constant when studying one parameter?","Other model parameters",["Nothing","Only the plot title"]),("What is the purpose of the simulation?","Investigate model behaviour",["Replace clinical validation","Guarantee real-world performance"])]
with st.form(f"quiz{i}"):
    answers=[]
    for j,(q,ans,wrong) in enumerate(questions):
        opts=sorted([ans]+wrong)
        answers.append(st.radio(q,opts,index=None,key=f"q{i}_{j}"))
    submitted=st.form_submit_button("Submit assessment")
if submitted:
    if None in answers: st.warning("Answer all questions first.")
    else:
        st.session_state[f"score{i}"]=sum(a==q[1] for a,q in zip(answers,questions))
        for a,q in zip(answers,questions): st.write(("Correct: " if a==q[1] else "Correct answer: ")+q[1])
score=st.session_state.get(f"score{i}")
score_text="Not attempted" if score is None else f"{score}/3"
st.metric("Assessment score",score_text)
st.subheader("Laboratory report")
if student.strip() and reg.strip():
    st.download_button("Download PDF laboratory record",report(student,reg,section,names[i],theory,procedure,str(G),observation,score_text,summary),f"BioControl_Experiment_{i+1:02d}.pdf","application/pdf")
else: st.info("Enter student name and register number in the sidebar to enable PDF download.")
