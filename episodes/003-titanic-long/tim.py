import sys,json;sys.path.insert(0,'../../engine');import voice
from script import S
T,Q=voice.build(S,'a.wav',scene_gap=1.3,gap=.5,tail=2.6,dark=(.45,.85));json.dump([T,Q],open('t.json','w'))
print(T,[round(q['t'],1) for q in Q])
