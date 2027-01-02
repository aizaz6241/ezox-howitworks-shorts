# mk_falas.py : say (Roman Urdu) + tts (Devanagari) -> falas.json
import json,os
H=os.path.dirname(os.path.abspath(__file__))
L=[
('A','Ye jailer khatarnak qaidiyon ko roz garam paani se nehlata hai, bachchon ki tarah.','ये जेलर ख़तरनाक क़ैदियों को रोज़ गरम पानी से नहलाता है, बच्चों की तरह।',dict(pausa=.30)),
('B','Naya sahab ye dekh kar apna sar pakar leta hai.','नया साहब ये देख कर अपना सर पकड़ लेता है।',dict(pausa=.16)),
('C','Ye jail hai ya hotel?','ये जेल है या होटल?',dict(who='boss',pausa=.34)),
('D','Ek bhi qaidi bhaaga, to jailer khud jail mein baithega.','एक भी क़ैदी भागा, तो जेलर ख़ुद जेल में बैठेगा।',dict(pausa=.30)),
('E','Jailer muskura kar aur garam paani daal deta hai.','जेलर मुस्कुरा कर और गरम पानी डाल देता है।',dict()),
('F','Poori jail mein thande paani ka nal hi nahi hai.','पूरी जेल में ठंडे पानी का नल ही नहीं है।',dict(pausa=.28)),
('G','Aur har raat wo samundar kinare ek tauliya rakh deta hai.','और हर रात वो समंदर किनारे एक तौलिया रख देता है।',dict(pausa=.26)),
('H','Sahab hansta hai, shayad machhliyan bhi nahati hain.','साहब हँसता है, शायद मछलियाँ भी नहाती हैं।',dict(pausa=.36)),
('I','Phir ek raat sab se chalaak chor khidki se samundar mein kood jaata hai.','फिर एक रात सब से चालाक चोर खिड़की से समंदर में कूद जाता है।',dict(pausa=.34)),
('K','Siren bajta hai, lekin jailer bistar se uthta hi nahi.','सायरन बजता है, लेकिन जेलर बिस्तर से उठता ही नहीं।',dict(pausa=.16)),
('L','Wo bhaag gaya!','वो भाग गया!',dict(who='boss',pausa=.34)),
('M','Jailer kehta hai, chai pi lo, wo paanch minute mein wapas aayega.','जेलर कहता है, चाय पी लो, वो पाँच मिनट में वापस आएगा।',dict(pausa=.28)),
('N','Sahab ghari dekhta hai, aur hathkari nikaal leta hai.','साहब घड़ी देखता है, और हथकड़ी निकाल लेता है।',dict(pausa=.42)),
('O','Paanchve minute par koi zor se darwaza bajata hai.','पाँचवें मिनट पर कोई ज़ोर से दरवाज़ा बजाता है।',dict(pausa=.36)),
('P','Bahar wohi chor tauliye mein lipta kaanp raha hai.','बाहर वही चोर तौलिए में लिपटा काँप रहा है।',dict(pausa=.16)),
('Q','Mujhe andar aane do!','मुझे अंदर आने दो!',dict(who='miner',pausa=.36)),
('R','Jism ko thand ki aadat na ho, to thande paani mein girte hi saans ukhar jaati hai.','जिस्म को ठंड की आदत न हो, तो ठंडे पानी में गिरते ही साँस उखड़ जाती है।',dict(pausa=.28)),
('S','Isliye jailer ne kisi ko wo aadat parne hi nahi di.','इसलिए जेलर ने किसी को वो आदत पड़ने ही नहीं दी।',dict(pausa=.36)),
('T','Agli subah nahane ki line mein sab se aage sahab hai.','अगली सुबह नहाने की लाइन में सब से आगे साहब है।',dict(pausa=.36)),
('U','Lekin kone mein ek boorha qaidi chupke se apne tub mein baraf daal raha hai.','लेकिन कोने में एक बूढ़ा क़ैदी चुपके से अपने टब में बर्फ़ डाल रहा है।',dict()),
]
J=[]
for i,s,t,k in L:
    assert len(s.split())==len(t.split()),(i,len(s.split()),len(t.split())); J.append(dict(id=i,say=s,tts=t,**k))
json.dump(J,open(H+'/falas.json','w'),ensure_ascii=False,indent=1)
json.dump({
 "field":"jail","shape":"on_purpose",
 "strange_act":"Jailer khatarnak qaidiyon ko roz khud garam paani se nehlata hai aur raat ko samundar kinare tauliya rakhta hai",
 "big_question":"Jailer itna pyaar kyun karta hai, aur samundar par tauliya kis ke liye hai?",
 "doubter":"Naya sahab sar pakar leta hai, jail ko hotel kehta hai, hansta hai, hathkari nikaalta hai, aakhir mein khud nahane ki line mein sab se aage hai",
 "stake_kind":"freedom","stake":"Ek bhi qaidi bhaaga to jailer khud jail mein baithega",
 "object":"Tauliya jo jailer har raat samundar kinare rakhta hai",
 "new_thing_learned":"Jism ko thand ki aadat na ho to thande paani mein girte hi saans ukhar jaati hai, aur ye aadat thande paani mein baar baar jaane se hi banti hai",
 "hooks":[
  "Ye jailer khatarnak qaidiyon ko roz garam paani se nehlata hai, bachchon ki tarah.",
  "Ye jailer har raat samundar ke kinare ek garam tauliya rakh kar so jaata hai.",
  "Is jail mein thanda paani maangna sab se bara jurm hai.",
  "Qaidi bhaag gaya, aur ye jailer bistar mein chai pi raha hai.",
  "Is jail mein roz subah chor aur daaku jhaag wale tub mein baithte hain.",
  "Jail toot gayi, siren baj raha hai, aur jailer sirf ghari dekh raha hai.",
  "Sab se sakht jail ka jailer apne qaidiyon ki peeth khud malta hai.",
  "Ye chor samundar ke raaste jail se bhaaga, aur paanch minute baad khud wapas aa gaya.",
  "Is jail ki deewar chhoti hai, lekin paani bohot garam hai.",
  "Ye jailer chor ko pakarne nahi jaata, bas ek tauliya rakh deta hai."],
 "questions":{
  "A":"Jailer daakuon ko kyun nehla raha hai?","B":"Ab jailer ka kya hoga?","C":"Sach mein, itna aaraam kyun?","D":"Kya koi bhaagega?",
  "E":"Wo darta kyun nahi?","F":"Thanda paani kyun nahi rakha?","G":"Tauliya kis ke liye hai?","H":"Jailer pagal hai ya chalaak?",
  "I":"Kya wo bach kar nikal jayega?","K":"Wo uthta kyun nahi?","L":"Ab jailer jail jayega?","M":"Usay itna yaqeen kyun hai?",
  "N":"Kya paanch minute mein koi aayega?","O":"Darwaze par kaun hai?","P":"Wo khud wapas kyun aaya?","Q":"Samundar mein kya hua?","R":"Aur garam paani ka is se kya taalluq?","S":"Ab sahab kya karega?"},
 "lines":{"doubt":"C","stake":"D","plant":"G","proof":"P","reason":["R","S"],"payoff":"U"}
},open(H+'/historia.json','w'),ensure_ascii=False,indent=1)
