import json
P='/home/claude/run/proj/story.json'; s=json.load(open(P)); L=s['lines']
def cam(f,t,l,l2=None,fov=40,ease='inout',**k): return {"from":f,"to":t,"look":l,**({"look_to":l2} if l2 else {}),"fov":fov,"ease":ease,**k}
def ch(id,x,pose,expr='normal',mouth='smile',z=90,**k): return {"id":id,"look":id,"pos":[x,0,z],"pose":pose,"expr":expr,"mouth":mouth,**k}
def num(v,u,g,y=0.62,x=0,lab=.085,**k): return {"screen":[x,y],"value":v,"unit":u,"grow":g,"label":lab,**k}
def lawn(side,push=0.35,**k):   # close-up 90 m from the tower: face in the top third, the whole tower behind on the other side
    return cam([0,.35,93.6],[0,.38,93.6-push],[.24*side,.98,90],fov=42,**k)
S='pisa';C='pisa_cut'
shots=[
# 1 hook
[{"w":0,"set":S,"fx":{"lean":[5.5,8,0.1,1.5],"creak":1,"shake":.8},"cam":cam([7,1.7,64],[6,1.7,56],[4.5,26,0],[5,27,0],fov=58,ease='out')},
 {"w":5,"set":S,"fx":{"tubes":1},"shadow":25,"cam":cam([-34,6.4,8],[-31.5,5.6,5],[-10,3.4,0],fov=50)},
 {"w":9,"set":C,"fx":{"lean":[6.5,6.5],"drill":[-1,-.5],"dig":[0,.8]},"cam":cam([-13,4,58],[-10,1,46],[-8,1,10],[-7,-1.5,10],fov=40)}],
[{"w":0,"set":S,"shadow":12,"chars":[ch('kid',-.36,'scared','shock','o')],"cam":cam([0,.35,94],[0,.38,93.75],[-.24,.98,90],fov=42)}],
# 2 pisa
[{"w":0,"set":S,"trans":"zoom","fx":{"clean":1},"cam":{"orbit":{"c":[0,28,0],"r":112,"a0":1.15,"a1":1.55,"h":22,"h_to":34},"look":[2,26,0],"fov":42}},
 {"w":5,"set":S,"fx":{"hmeasure":num(14500,'tons',[0,1.0])},"shadow":40,"cam":cam([12,4,27],[15,50,34],[4,9,0],[4,44,0],fov=46)},
 {"w":9,"set":C,"fx":{"lean":[4.4,5.5,.2,1.2],"clay":[.25,.6]},"cam":cam([0,5,92],[0,0,78],[0,8,0],[0,-1,10],fov=42)}],
[{"w":0,"set":S,"fx":{"clean":1,"plumb":[.2,1.2]},"cam":cam([5,24,122],[7,24,112],[5,25,0],fov=40)},
 {"w":4,"set":S,"fx":{"clean":1,"plumb":[-1,-.5],"hmeasure":{"from":[8,.7,8.6],"to":[12.55,.7,8.6],"value":15,"unit":"ft","grow":[.05,.75],"w":.22,"at":[10.3,-1.5,8.6],"label":.095}},"shadow":25,"cam":cam([12,6,44],[11,5,38],[9,7,0],[9.5,6.5,0],fov=42)},
 {"w":8,"set":S,"fx":{"lock":.5},"shadow":12,"cam":cam([-.6,1.9,17.4],[.3,1.9,14.6],[.25,2.0,7],fov=36)}],
# 3 lead
[{"w":0,"set":S,"trans":"zoom","fx":{"lead":[.45,2.6]},"shadow":30,"cam":cam([-34,9,27],[-31,8,24],[-5,6,0],fov=46)},
 {"w":4,"set":S,"fx":{"lead":[-1.27,.9],"hmeasure":num(600,'tons',[0,1.0])},"shadow":22,"cam":cam([-25,4,16],[-24,5,10],[-7.5,3.5,1],fov=48)},
 {"w":11,"set":S,"fx":{"lead":[-3,-2]},"shadow":22,"chars":[ch('boss',-21.78,'shrug','worried','line',z=18.68)],"cam":cam([-24,.55,21.5],[-23.8,.55,21.28],[-21.55,1.1,18.87],fov=42)}],
# 4 anchor
[{"w":0,"set":C,"fx":{"anchor":[.35,1.15]},"cam":cam([-2,8,62],[-6,-6,58],[-4,5,10],[-7,-7,10],fov=44)},
 {"w":7,"set":S,"env":"night","trans":"dip","cam":cam([-10,2,80],[-7,2,74],[2,25,0],fov=50)},
 {"w":10,"set":S,"env":"night","fx":{"lean":[5.5,8,.1,1.0],"creak":1.5,"shake":1.1},"shadow":12,"chars":[ch('worker',-.36,'scared','shock','o')],"cam":cam([0,.35,94],[0,.38,93.8],[-.24,.98,90],fov=42)}],
# 5 idea
[{"w":0,"set":S,"trans":"zoom","shadow":12,"chars":[ch('eng',-.5,'think','happy',to_pose='point',at=.55)],"cam":lawn(-1,.4)}],
[{"w":0,"set":S,"shadow":12,"chars":[ch('boss',.3,'scared','shock','wide')],"cam":cam([0,.35,93.9],[.05,.4,93.3],[.2,.98,90],[.3,1.02,90],fov=42)}],
# 6 trick
[{"w":0,"set":C,"trans":"zoom","fx":{"lean":[6.5,6.5]},"cam":cam([4,12,100],[-2,8,82],[0,16,0],[-2,8,0],fov=42)},
 {"w":4,"set":C,"fx":{"lean":[6.5,6.5],"drill":[.1,.95],"high":[.85,1.15]},"cam":cam([-10,5,66],[-11,4,60],[-9,2.5,10],fov=42)}],
[{"w":0,"set":C,"fx":{"lean":[6.5,6.5],"drill":[-2,-1],"dig":[.1,1.0]},"cam":cam([-10,1,44],[-9,-1,36],[-8.5,-1.5,10],[-8,-2.5,10],fov=42)},
 {"w":6,"set":C,"fx":{"lean":[6.5,3.6,.25,1.35],"drill":[-2,-1],"dig":[-2,-1],"close":[.25,1.35]},"cam":cam([-2,9,84],[-1,12,94],[-2,12,0],[0,17,0],fov=42)}],
# 7 drills
[{"w":0,"set":S,"trans":"zoom","fx":{"tubes":1,"hmeasure":num(41,'drills',[0,.9])},"shadow":28,"cam":cam([-44,12,13],[-39,10.5,1],[-12,4.5,0],fov=48)},
 {"w":3,"set":S,"fx":{"bath":[-1.0,1.7]},"shadow":8,"cam":cam([-25.2,2.3,20.8],[-24.4,1.9,19.6],[-24,.9,14],[-24,.8,14],fov=38)},
 {"w":8,"set":S,"fx":{"bath":[-2.4,.3]},"shadow":10,"chars":[{"id":"worker","look":"worker","pos":[-25.4,0,13.7],"pose":"hips","expr":"happy","mouth":"grin"}],"cam":cam([-24.4,.95,22.9],[-24.4,.95,22.4],[-24.4,1.1,14],fov=38)}],
# 8 payoff
[{"w":0,"set":S,"fx":{"heap":[-.15,.8],"hmeasure":num(70,'tons',[0,.8],y=.7)},"shadow":14,"chars":[{"id":"eng","look":"eng","pos":[-21.9,0,21.5],"pose":"present","expr":"happy","mouth":"grin"}],"cam":cam([-23.8,1.5,37],[-23.8,1.5,35.6],[-23.7,2.0,16],fov=42)},
 {"w":5,"set":S,"trans":"flash","fx":{"clean":1,"ghost":5.5,"lean":[5.5,5.0,.3,1.25],"hmeasure":{"from":[12.49,46.62,.4],"to":[12.06,46.62,.4],"value":17,"unit":"in","grow":[.35,1.25],"w":.045,"at":[12.45,47.6,.4],"label":.12}},"shadow":25,"cam":cam([12.6,47.4,15],[12.3,46.9,9.5],[11.6,46.2,0],[11.9,46.2,0],fov=40)}],
[{"w":0,"set":S,"fx":{"lean":[5,5]},"cam":cam([-34,6,72],[-24,12,78],[1,26,0],fov=48)},
 {"w":8,"set":S,"fx":{"lean":[5,5],"hmeasure":num(200,'years',[0,.45],y=.78,pre='+')},"cam":cam([4,20,112],[3,20,106],[3,33,0],fov=44)}],
# 9 selfie
[{"w":0,"set":S,"trans":"zoom","fx":{"lean":[5,5]},"shadow":12,"chars":[ch('kid',-.5,'shrug','normal')],"cam":lawn(-1)}],
[{"w":0,"set":S,"fx":{"lean":[5,5]},"shadow":12,"chars":[ch('boss',.95,'push','smug','smirk')],"cam":cam([0,.6,95.6],[0,.6,95.2],[.42,1.1,90],fov=42)},
 {"w":5,"set":S,"fx":{"lean":[5,5]},"shadow":12,"chars":[ch('boss',.95,'push','smug','smirk')],"cam":cam([.22,.5,93.9],[.25,.5,93.6],[.6,1.0,90],fov=42)}],
[{"w":0,"set":S,"trans":"zoom","fx":{"lean":[5,5.5]},"cam":{"orbit":{"c":[0,30,0],"r":95,"a0":2.1,"a1":1.75,"h":58,"h_to":40},"look":[1,28,0],"fov":44}},
 {"w":4,"set":S,"fx":{"lean":[5.5,5.5]},"cam":cam([12,14,84],[7,1.7,64],[3,26,0],[4.5,26,0],fov=58)}],
]
assert len(shots)==len(L),(len(shots),len(L))
for x in shots:                      # the high side (-x) faces away from the normal sun: light it for the lead / drill shots
    for h in x:
        if h['set']==S and {'lead','tubes'} & set(h.get('fx',{})): h['sunDir']=[-.55,.6,.5]
for l,x in zip(L,shots): l['shots']=x
s['description']="A tower was falling. Engineers grabbed drills and dug under it.\nSounds crazy… until you see which side they picked.\nWould you dare climb it? 👀\n\n#shorts #pisa #engineering #howitworks #leaningtower #science"
s['tags']=['leaning tower of pisa','pisa','engineering','how it works','why pisa leans','italy','science facts','construction','animation','shorts']
json.dump(s,open(P,'w'),indent=1,ensure_ascii=False)
