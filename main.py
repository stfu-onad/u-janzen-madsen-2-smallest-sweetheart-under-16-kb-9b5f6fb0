import json,os,re
F=re.findall
Z='happy yay sad sorry tired rest anxious breathe angry vent excited woohoo lonely beside bored game'.split()
B={'assistant','stupid','idiot','dumb','pathetic','loser','whatever','chatbot'}
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
m=d['message'];q=F(r'\w+',m)
s={w.lower()for w in q if len(w)>2}
R=[]
for x in d['history']:
 if x[:6]=='user: ':
  y=F(r'\w+',x[6:])
  if any(len(w)>2 and w.lower()in s for w in y):
   for v in y:
    if v!='I'and v[0].isupper()and v not in R:R+=[v]
w=[w for w in q if len(w)>2 and w[0].islower()and w.lower()not in B]
w=(w or[x for x in q if x.lower()not in B]or['hey'])[0]
t=f"{d['name']}, {Z[Z.index(d['mood'])+1]}!"
if R:t+=' I recall '+', '.join(R)+'.'
t+=f' Tell me {w}.'
N=[v for v in q if v!='I'and v[0].isupper()]
open('/output/'+i[:-2]+'out','w').write(json.dumps({'reply':t,'remember':[' '.join(N)]if N else[]})+'\n')
