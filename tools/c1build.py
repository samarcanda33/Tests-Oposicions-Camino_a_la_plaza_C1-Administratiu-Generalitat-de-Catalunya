import json,glob,hashlib,os
D='/tmp/claude-0/-home-user/783e0969-a6e7-580d-bd9b-c0011ee0e4c5/scratchpad/'
O=D+'c1app/data/'
noms=[("La Constitució espanyola","Constitució","Marc institucional"),("L'Estatut d'autonomia de Catalunya","Estatut","Marc institucional"),("Bon govern, transparència i ètica pública","Bon govern","Marc institucional"),("El dret a la protecció de dades de caràcter personal","Protecció de dades","Marc institucional"),("El dret d'accés a la informació pública","Accés a la informació","Marc institucional"),("L'organització de l'Administració de la Generalitat","Organització Generalitat","Organització"),("L'Administració pública","Administració pública","Organització"),("La competència administrativa","Competència","Procediment"),("Les persones interessades en el procediment","Persones interessades","Procediment"),("El procediment administratiu","Procediment","Procediment"),("L'expedient administratiu","Expedient","Procediment"),("Regulació del funcionament electrònic del sector públic","Funcionament electrònic","Administració digital"),("El model català d'administració electrònica","Administració electrònica","Administració digital"),("Els registres","Registres","Gestió documental"),("La gestió documental a l'Administració de la Generalitat","Gestió documental","Gestió documental"),("La documentació administrativa","Documentació","Gestió documental"),("El pressupost de la Generalitat","Pressupost","Gestió econòmica"),("Aspectes generals dels contractes del sector públic","Contractes","Gestió econòmica"),("La normativa reguladora de la funció pública","Funció pública","Recursos humans"),("Les situacions administratives","Situacions administratives","Recursos humans"),("Els drets dels empleats i empleades públics","Drets dels empleats","Recursos humans"),("Tracte no discriminatori i igualtat entre persones","Igualtat","Recursos humans"),("Els delictes contra l'Administració pública","Delictes","Recursos humans"),("El núvol","El núvol","Competències digitals"),("El cicle de vida de les dades","Cicle de vida de les dades","Competències digitals")]
exec(open(D+'titols.py').read())
topics=[{"id":f"t{i+1:02d}","num":str(i+1),"title":T[i+1][0],"short":T[i+1][1],"block":b} for i,(t,s,b) in enumerate(noms)]
VID={}
try: VID=json.load(open('/mnt/project-files/app/videos.json'))  # {"1":[{"label":"Tema 1","youtube":"ID"}],...}
except Exception: pass
for t in topics:
  v=VID.get(t["num"])
  if v: t["videos"]=v
json.dump({"version":1,"topics":topics,"playlist":"https://www.youtube.com/playlist?list=PLKxSyGAWvb5Y"},open(O+'topics.json','w'),ensure_ascii=False,indent=1)
shards=[];LV="GENERAL"
def put(typ,tid,qs):
  if not qs: return
  f=f"questions/{typ}/{tid}.json"; s=json.dumps(qs,ensure_ascii=False)
  open(O+f,'w').write(s)
  shards.append({"type":typ,"topic":tid,"level":LV,"file":f,"count":len(qs),"hash":hashlib.sha1(s.encode()).hexdigest()[:10]})
bank=[]
for f in sorted(glob.glob(D+'q/t*.json')): bank+=json.load(open(f))
by={}
for q in bank: by.setdefault(q['t'],[]).append(q)
for t in sorted(by):
  qs=[{"id":f"T{t:02d}-{i+1:02d}","question":q['q'],"options":q['o'],"answer":q['c'],"explanation":q['e']} for i,q in enumerate(by[t])]
  put("teoric",f"t{t:02d}",qs)
prac=json.load(open(D+'q/practic.json'))['supòsits']
pb={}
for s in prac:
  ctx=s['intro']; cal=s['calendari']
  for i,q in enumerate(s['preguntes']):
    pb.setdefault(q['tema'],[]).append({"id":f"P{s['id']}-{i+1:02d}","sup":s['id'],"supTitle":s['titol'],"ord":i,"reserva":bool(q.get('reserva')),
      "context":ctx,"calendar":cal,"question":q['q'],"options":q['o'],"answer":q['c'],"explanation":q['e'],"source":s['titol']+(" · reserva" if q.get('reserva') else "")})
for t in sorted(pb): put("practic",f"t{t:02d}",pb[t])
for s in shards: pass
tot={"teoric":sum(s['count'] for s in shards if s['type']=='teoric'),"practic":sum(s['count'] for s in shards if s['type']=='practic')}
json.dump({"version":"202612032300","total":tot['teoric']+tot['practic'],"totals":tot,"shards":shards},open(O+'index.json','w'),ensure_ascii=False,indent=1)
print(tot,len(shards))
