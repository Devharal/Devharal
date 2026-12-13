"""Rebuilds every SVG next to this file: python build.py"""
from pathlib import Path
BG,LINE,TXT,DIM,HOT,COOL="#0d1726","#263a55","#e6edf7","#8ba0bd","#ffb454","#5ccfe6"
OUT=Path(__file__).resolve().parent

def T(x,y,s,size=15,fill=TXT,extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" xml:space="preserve" {extra}>{s}</text>'
def R(x,y,w,h,fill,extra="",inner=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" {extra}>{inner}</rect>'
def show(t): return f'class="t" style="animation-delay:{t:.2f}s"'
def save(name,w,h,label,body):
    (OUT/f"{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" role="img" aria-label="{label}">
<style>text{{font-family:ui-monospace,Menlo,Consolas,monospace}}.t{{opacity:0;animation:in .3s forwards}}@keyframes in{{to{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.t{{animation:none;opacity:1}}}}</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="{BG}" stroke="{LINE}"/>
{"".join(body)}</svg>''',encoding="utf-8")

# 1. hero: a chat completion streaming
b=[T(32,42,"dev-haral-1.0 / chat",15,DIM),T(32,88,"user",18,COOL),T(152,88,"Who is Dev?",18),T(32,132,"assistant",18,HOT)]
n=0
for row,line in enumerate(["Data Scientist at Xenvolt AI.","Mechanical engineer turned model mechanic.","I open the black box and measure it."]):
    spans=""
    for word in line.split():
        spans+=f'<tspan {show(.6+n*.18)}>{word} </tspan>'; n+=1
    b.append(T(152,132+row*34,spans,20))
b.append(T(32,256,"kv cache",14,DIM))
for i in range(n):
    b+= [R(152+i*32,243,26,16,LINE),R(152+i*32,243,26,16,HOT,show(.6+i*.18))]
save("hero",840,284,"Who is Dev? Data Scientist at Xenvolt AI.",b)

# 2. attention map
w="I build systems that run models well".split()
b=[T(32,40,"attention, head 0",17),T(32,62,"an illustration, not real model weights",13,DIM)]
for i,a in enumerate(w):
    b+=[T(330,112+i*34,a,15,TXT,'text-anchor="end"'),T(360+i*48,92,a,11,DIM,'text-anchor="middle"')]
    for j in range(i+1):
        o={0:1,1:.55,2:.3}.get(i-j,.14)
        if (i,j) in {(5,1),(4,2),(5,4)}: o=.9
        b.append(R(340+j*48,95+i*34,40,26,HOT,f'fill-opacity="{o}"',f'<animate attributeName="fill-opacity" values="{o};1;{o}" dur="{len(w)*.6}s" begin="{i*.6}s" repeatCount="indefinite" keyTimes="0;.08;1"/>'))
b+=[T(32,150,"Lower triangle only:",14,COOL),T(32,172,"a decoder never",14,DIM),T(32,192,"looks ahead.",14,DIM)]
save("attention",840,350,"Illustrative causal attention map over: I build systems that run models well.",b)

# 3. quantization
b=[T(32,40,"same 7B-parameter model, smaller weights",17),T(32,62,"weights only, 1 GB = 10^9 bytes",13,DIM)]
for i,(name,gb) in enumerate([("FP32",28),("FP16",14),("INT8",7),("INT4",3.5)]):
    y=88+i*40; width=gb*21
    b+=[T(32,y+18,name,15),R(100,y,width,24,COOL if i<2 else HOT,"",f'<animate attributeName="width" from="0" to="{width}" dur="1.2s" begin="{i*.3}s" fill="freeze"/>'),T(112+width,y+18,f"{gb} GB",15,DIM)]
save("quantization",840,262,"Weight memory of a 7B model: FP32 28 GB, FP16 14 GB, INT8 7 GB, INT4 3.5 GB.",b)

# 4. continuous batching
b=[T(32,40,"continuous batching",17),T(32,62,"a finished request frees its slot for the next one",13,DIM)]
for s,row in enumerate([[5,8,4],[9,3,5],[3,6,8],[7,7,3]]):
    y=88+s*40; x=110
    b.append(T(32,y+19,f"slot {s}",14,DIM))
    for k,length in enumerate(row):
        px=length*40-4
        b.append(R(x,y,px,28,[COOL,HOT,"#9d8cff"][(s+k)%3],show((x-110)/120)))
        x+=length*40
b.append(f'<path d="M110 82V246" stroke="{TXT}" stroke-width="2"><animateTransform attributeName="transform" type="translate" from="0 0" to="680 0" dur="6s" repeatCount="indefinite"/></path>')
save("batching",840,262,"Animated schedule showing continuous batching across four slots.",b)

# 5. career as a training curve
curve="M70 80 C 180 90, 200 190, 300 200 S 450 235, 560 248 S 720 262, 800 264"
b=[T(32,40,"training run: dev-haral",17),T(36,76,"loss",12,DIM),f'<path d="M70 70V280H810" fill="none" stroke="{LINE}" stroke-width="2"/>',
   f'<path d="{curve}" fill="none" stroke="{HOT}" stroke-width="3" stroke-dasharray="1000" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" from="1000" to="0" dur="3s" fill="freeze"/></path>']
for i,(x,y,a,c,dy) in enumerate([(100,85,"Mechanical Eng.","IIT Mandi",0),(300,200,"Data Science","minor, IIT Mandi",-52),(560,248,"Data Scientist","Xenvolt AI",-52),(790,264,"LLM inference","still training",-110)]):
    anchor="end" if i==3 else "start"
    b+=[f'<circle cx="{x}" cy="{y}" r="6" fill="{COOL}" {show(i*.8)}/>',T(x+(8 if i<3 else 0),y+dy,a,15,TXT,f'text-anchor="{anchor}" {show(i*.8)}'),T(x+(8 if i<3 else 0),y+dy+19,c,12,DIM,f'text-anchor="{anchor}" {show(i*.8)}')]
save("journey",840,304,"Path: Mechanical Engineering and Data Science minor at IIT Mandi, Data Scientist at Xenvolt AI, now LLM inference.",b)

# 6. project cards
for name,title,l1,l2,tag in [
 ("card-curarag","curRAG","Retrieve, summarise and question","arXiv papers","RAG / arXiv"),
 ("card-densenet","DenseNet Optimization","Quantize, prune, distil and benchmark","DenseNet-121","TensorRT / KNative"),
 ("card-retail","Retail Sales MLOps","Streaming data to monitored forecasts","with XGBoost","Kafka / Airflow / MLflow"),
 ("card-icapnet","ICapNet 2023","Final loss 0.406 after","20 epochs","research code")]:
    save(name,410,160,f"{title}: {l1} {l2}",[T(24,40,title,19,HOT),T(24,74,l1,14),T(24,96,l2,14),T(24,136,tag,13,COOL)])
