import json
def C(i,look,pos,**k): return {"id":i,"look":look,"pos":pos,**k}
BAL=-1  # balcony floor (damper local)
L=[]
def line(say,*shots): L.append({"say":say,"shots":list(shots)})
HOOK={"set":"damper","fx":{"ball":[0.012,1.0]},"chars":[C("eng","eng",[-2.2,BAL,-8.6],pose="think",expr="normal",scale=1.0)],
      "cam":{"from":[4.2,-6.3,6.8],"to":[3.2,-4.6,5.4],"look":[0,-1.2,0],"look_to":[0,0.8,0],"fov":52,"ease":"out"}}
line("Engineers hung a 660-ton steel ball inside a skyscraper.",
 {"w":0,**HOOK},
 {"w":3,"set":"damper","fx":{"ball":[0.012,1.0]},"cam":{"from":[3.9,-1.4,1.6],"to":[3.3,1.0,2.4],"look":[0,-0.8,0],"look_to":[0,0.9,0],"fov":34,"dof":{"aperture":0.00018}}},
 {"w":6,"set":"city","cam":{"from":[70,372,95],"to":[240,430,390],"look":[0,360,0],"look_to":[0,330,0],"fov":38,"ease":"inout"}})
line("On purpose.",
 {"w":0,"set":"damper","fx":{"ball":[0.012,1.0]},"chars":[C("eng","eng",[0,BAL,-9.0],pose="hips",expr="smug",mouth="smirk")],
  "cam":{"from":[0.15,0.35,-11.5],"to":[0.12,0.33,-11.2],"look":[0,0.3,-9.0],"fov":36,"dof":{"aperture":0.0006,"max":0.012}}})
line("This is Taipei 101. When it opened, it was the tallest building on Earth. Half a kilometer high.",
 {"w":0,"set":"city","chars":[C("kid","kid",[0.15,0,39.6],pose="phone",expr="shock",mouth="o",hold="phone")],
  "cam":{"from":[0.9,0.35,43.0],"to":[0.7,0.3,42.4],"look":[-0.3,30,0],"look_to":[-0.3,90,0],"fov":58},"shadow":20},
 {"w":4,"set":"city","cam":{"orbit":{"c":[0,250,0],"r":300,"a0":0.6,"a1":1.05,"h":230,"h_to":330},"look":[0,250,0],"look_to":[0,320,0],"fov":40}},
 {"w":9,"set":"city","cam":{"orbit":{"c":[0,440,0],"r":130,"a0":2.0,"a1":2.45,"h":455,"h_to":495},"look":[0,445,0],"fov":42}},
 {"w":14,"set":"city","fx":{"ruler":1},"cam":{"from":[-560,250,620],"to":[-520,255,570],"look":[-25,250,0],"fov":46}})
line("But Taiwan gets hit by typhoons… and earthquakes.",
 {"w":0,"set":"city","env":"storm","trans":"dip","fx":{"rain":1,"sway":[0.006,1.1],"wind":1.2},"cam":{"from":[380,300,420],"to":[330,320,370],"look":[0,300,0],"fov":40}},
 {"w":6,"set":"city","fx":{"quake":1,"shake":1.3},"chars":[C("kid","kid",[-0.45,0,38.2],pose="scared",expr="shock",mouth="o"),C("worker","worker",[0.5,0,38.5],pose="scared",expr="worried",mouth="wavy")],
  "cam":{"from":[0,1.15,42.3],"look":[0,1.25,36],"fov":40},"shadow":14})
line("Up top, strong winds can make a tower sway. Lamps swing. Coffee sloshes. People feel seasick.",
 {"w":0,"set":"city","fx":{"sway":[0.02,1.3]},"cam":{"from":[95,405,125],"to":[85,412,112],"look":[0,385,0],"fov":36}},
 {"w":9,"set":"office","fx":{"office_sway":1},"cam":{"from":[1.7,1.75,-0.4],"look":[0.4,2.0,-2.4],"fov":42}},
 {"w":11,"set":"office","fx":{"office_sway":1,"spill":0.35},"cam":{"from":[0.48,0.98,-1.72],"to":[0.42,0.95,-1.8],"look":[0.05,0.83,-2.15],"fov":30,"dof":{"aperture":0.0012,"max":0.01}}},
 {"w":13,"set":"office","fx":{"office_sway":1},"chars":[C("worker","worker",[-0.3,0,-1.5],pose="hold",expr="sick",mouth="wavy",hold="cup",sway=[0.06,1.6])],
  "cam":{"from":[0.35,1.45,0.75],"look":[-0.3,1.35,-1.5],"fov":38,"roll":-3,"roll_to":3}})
line("The obvious fix? Pile on more steel.",
 {"w":0,"set":"city","fx":{"beams":1},"chars":[C("boss","boss",[2.7,0,31.6],pose="hips",expr="smug",mouth="smile")],
  "cam":{"from":[2.9,1.25,35.2],"look":[3.1,1.2,31.0],"fov":38,"dof":{"aperture":0.0004}},"shadow":12},
 {"w":3,"set":"city","fx":{"beams":1,"beams_drop":0.05},"chars":[C("boss","boss",[2.6,0,31.8],pose="point",expr="happy",mouth="grin")],
  "cam":{"from":[6.5,0.7,36.5],"to":[6.0,0.9,35.6],"look":[3.6,1.0,30.6],"fov":44},"shadow":12})
line("So the engineers tried something that sounds crazy.",
 {"w":0,"set":"office","chars":[C("eng","eng",[0.55,0,-3.15],pose="present",expr="happy",mouth="grin")],
  "cam":{"from":[0.6,2.35,-1.55],"to":[0.58,2.15,-1.75],"look":[0.55,0.9,-2.55],"fov":42}},
 {"w":6,"set":"office","chars":[C("boss","boss",[-0.35,0,-1.4],pose="idle",expr="normal",mouth="line",at=0.25,to_expr="shock",to_mouth="o",to_pose="shrug")],
  "cam":{"from":[0.15,1.5,0.6],"to":[0.05,1.48,0.25],"look":[-0.35,1.42,-1.4],"fov":38}})
line("41 steel plates, stacked into a ball five and a half meters wide, hung from 92 cables, near the top.",
 {"w":0,"set":"damper","fx":{"build":1,"build_dur":1.7},"cam":{"from":[7.2,0.2,-6.2],"to":[6.8,0.6,-5.6],"look":[0,-0.3,0],"fov":42}},
 {"w":7,"set":"damper","chars":[C("eng","eng",[3.9,-7,2.0],pose="wave",expr="happy")],"fx":{"ball":[0.006,1.0]},
  "cam":{"from":[10.5,-6.0,8.0],"to":[10.0,-5.6,7.2],"look":[1.0,-3.0,0.5],"fov":48},"shadow":14},
 {"w":13,"set":"damper","fx":{"ball":[0.006,1.0]},"cam":{"from":[3.0,1.8,4.2],"to":[2.6,3.5,3.6],"look":[0,2.5,0],"look_to":[0,14,0],"fov":50}},
 {"w":17,"set":"xray","fx":{"xray":1},"cam":{"from":[105,395,150],"to":[95,390,135],"look":[0,368,0],"fov":38}})
line("A wrecking ball… inside your own building.",
 {"w":0,"set":"damper","fx":{"ball":[0.01,1.0]},"chars":[C("boss","boss",[0,BAL,-9.1],pose="scared",expr="worried",mouth="wavy")],
  "cam":{"from":[0.35,0.4,-11.7],"to":[0.25,0.32,-11.0],"look":[0,0.3,-9.1],"fov":36,"dof":{"aperture":0.0006,"max":0.012}}})
line("Then, in 2015, Typhoon Soudelor slammed into Taipei.",
 {"w":0,"set":"city","env":"storm","trans":"dip","fx":{"rain":1,"sway":[0.01,1.2],"wind":1.4},"cam":{"from":[-320,240,520],"to":[-270,265,440],"look":[0,280,0],"fov":42}},
 {"w":5,"set":"city","env":"storm","fx":{"rain":1,"shake":0.4,"wind":1.6},"cam":{"from":[6,0.9,46],"to":[5.5,1.0,45],"look":[0,120,0],"fov":54},"shadow":20})
line("The tower leaned one way. The ball swung the other. A full meter. Its biggest swing ever.",
 {"w":0,"set":"xray","env":"storm","fx":{"xray":1,"rain":1,"sway":[0.014,1.2]},"cam":{"from":[115,388,175],"look":[0,362,0],"fov":38}},
 {"w":5,"set":"damper","fx":{"ball":[0.068,1.2]},"chars":[C("eng","eng",[-2.6,BAL,-8.7],pose="shrug",expr="shock",mouth="o"),C("boss","boss",[-1.6,BAL,-8.9],pose="scared",expr="shock",mouth="o")],
  "cam":{"from":[2.8,0.9,-14.6],"to":[2.4,0.8,-14.0],"look":[-0.5,-0.2,0],"fov":44},"shadow":16},
 {"w":10,"set":"damper","fx":{"ball":[0.068,1.2],"marks":1},"cam":{"from":[1.2,9.5,5.5],"look":[0,-7,0.5],"fov":52}},
 {"w":13,"set":"damper","fx":{"ball":[0.068,1.2]},"chars":[C("eng","eng",[-0.35,BAL,-9.0],pose="cheer",expr="happy",mouth="grin"),C("kid","kid",[0.4,BAL,-9.2],pose="cheer",expr="happy",mouth="grin")],
  "cam":{"from":[0.05,0.5,-12.0],"look":[0,0.4,-9.0],"fov":40,"dof":{"aperture":0.0005,"max":0.012}}})
line("The wind's push went into the ball, not the people. Up to 40% less sway.",
 {"w":0,"set":"damper","fx":{"ball":[0.05,1.2]},"cam":{"from":[6.2,-4.6,3.2],"to":[5.6,-4.2,2.6],"look":[0,-3.6,0],"fov":42}},
 {"w":7,"set":"office","fx":{"office_sway":0.05},"chars":[C("worker","worker",[-0.3,0,-1.5],pose="hold",expr="happy",mouth="smile",hold="cup")],
  "cam":{"from":[0.6,1.42,0.9],"look":[-0.3,1.32,-1.5],"fov":38}},
 {"w":10,"set":"xray","fx":{"xray":1,"sway":[0.014,1.3,0.35]},"cam":{"from":[-120,398,165],"to":[-110,394,150],"look":[0,366,0],"fov":38}})
line("Today, it's painted gold, and you can go see it.",
 {"w":0,"set":"damper","trans":"flash","fx":{"ball":[0.008,1.0]},"cam":{"orbit":{"c":[0,0,0],"r":7.2,"a0":4.0,"a1":4.75,"h":0.6,"h_to":1.2},"look":[0,0,0],"fov":44}},
 {"w":4,"set":"damper","fx":{"ball":[0.008,1.0]},"chars":[C("kid","kid",[0.3,BAL,-9.0],pose="phone",expr="happy",mouth="grin",hold="phone"),C("worker","worker",[-0.5,BAL,-9.25],pose="wave",expr="happy")],
  "cam":{"from":[0.6,0.45,-12.0],"look":[0,0.35,-9.0],"fov":40,"dof":{"aperture":0.0005,"max":0.012}}})
line("The 660-ton ball… that keeps a skyscraper standing still.",
 {"w":0,"set":"xray","fx":{"xray":1},"cam":{"from":[260,430,400],"to":[150,405,230],"look":[0,370,0],"fov":38}},
 {"w":3,**{**HOOK,"cam":{**HOOK["cam"],"ease":"inout"}}})
story={"title":"Why This Skyscraper Hides a 660-Ton Ball 🏙️ #shorts",
 "description":"Engineers hung a giant steel ball near the top of Taipei 101. On purpose.\nHere's the wild reason why.\nWould you go see it? 👀",
 "tags":["taipei 101","tuned mass damper","skyscraper","engineering","how it works","typhoon","earthquake","science facts","animation","shorts"],
 "voice":"x0zyVzEOyBsW5ZIYSbLe","kokoro_voice":"am_michael","lines":L}
json.dump(story,open('/home/claude/run/reel/p1/story.json','w'),ensure_ascii=False,indent=1)
print(sum(len(l['say'].split()) for l in L),'words',sum(len(l['shots']) for l in L),'shots')
