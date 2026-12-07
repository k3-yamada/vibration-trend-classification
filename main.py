import os,json
for f in os.listdir("/input"):
 t,v=json.load(open("/input/"+f)).values();s=sorted;n=len(v);m=s(v)[n//2]/4
 t,v=zip(*[p for p in zip(t,v)if p[1]>m]);n=len(v);q=n//5;a=s(v[:n//3])[n//6];e=s(v[-q:])[q//2];c=0;L="no_change";o=None
 if n<15or t[-1]<15+t[0]:L="insufficient_data"
 elif s(v)[-n//20]>e*1.5:L="spike_recovery"
 elif e>a*1.1:L=["step_stable","sustained_rise"][e>s(v[-2*q:-q])[q//2]*1.1]
 if L>"s":o=min(zip([c:=c+x-a*1.05-e/30 for x in v],t))[1]
 json.dump(dict(label=L,onset_time=o),open("/output/"+f[:-2]+"out","w"))
