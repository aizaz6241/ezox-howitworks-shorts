# mk_falas.py : say (Roman Urdu) + tts (Devanagari) -> falas.json
import json,os
H=os.path.dirname(os.path.abspath(__file__))
L=[
('A','Ye pilot udte helicopter ka engine roz apne haath se band kar deta hai.','ये पायलट उड़ते हेलिकॉप्टर का इंजन रोज़ अपने हाथ से बंद कर देता है।',dict(pausa=.30)),
('B','Saath baitha seth cheekhta hai, aur uske nakli baal chhat se chipak jaate hain.','साथ बैठा सेठ चीख़ता है, और उसके नक़ली बाल छत से चिपक जाते हैं।',dict(pausa=.32)),
('C','Phir pilot engine chala deta hai, bina kuch kahe.','फिर पायलट इंजन चला देता है, बिना कुछ कहे।',dict(pausa=.16)),
('D','Petrol bacha rahe ho?','पेट्रोल बचा रहे हो?',dict(who='boss',pausa=.34)),
('E','Seth kehta hai, ek baar aur kiya to naukri gayi.','सेठ कहता है, एक बार और किया तो नौकरी गई।',dict(pausa=.28)),
('F','Pilot ek bachchi se kaghaz ki phirki khareedta hai.','पायलट एक बच्ची से काग़ज़ की फिरकी ख़रीदता है।',dict()),
('G','Wo use helicopter par laga deta hai, aur nahi batata kyun.','वो उसे हेलिकॉप्टर पर लगा देता है, और नहीं बताता क्यों।',dict(pausa=.30)),
('H','Agle din seth engine ke button par taala laga deta hai.','अगले दिन सेठ इंजन के बटन पर ताला लगा देता है।',dict()),
('I','Chaabi wo apni jeb mein daal kar hansta hai.','चाबी वो अपनी जेब में डाल कर हँसता है।',dict(pausa=.24)),
('J','Pilot bas muskura kar phirki par phoonk maarta hai.','पायलट बस मुस्कुरा कर फिरकी पर फूँक मारता है।',dict(pausa=.32)),
('K','Phir oonche pahaaron par engine khaansta hai, aur khud band ho jaata hai.','फिर ऊँचे पहाड़ों पर इंजन खाँसता है, और ख़ुद बंद हो जाता है।',dict(pausa=.42)),
('M','Chaabi kahan gayi?','चाबी कहाँ गई?',dict(who='boss',pausa=.28)),
('N','Pilot lever neeche dabata hai, aur helicopter patthar ki tarah girta hai.','पायलट लीवर नीचे दबाता है, और हेलिकॉप्टर पत्थर की तरह गिरता है।',dict(pausa=.30)),
('O','Seth aankhen band kar leta hai, lekin upar pankha ghoomta rehta hai.','सेठ आँखें बंद कर लेता है, लेकिन ऊपर पंखा घूमता रहता है।',dict(pausa=.34)),
('P','Zameen se zara pehle pilot lever kheenchta hai, aur helicopter phool ki tarah utarta hai.','ज़मीन से ज़रा पहले पायलट लीवर खींचता है, और हेलिकॉप्टर फूल की तरह उतरता है।',dict(pausa=.44)),
('R','Girte waqt hawa neeche se aati hai, aur pankhe ko phirki ki tarah ghumati hai.','गिरते वक़्त हवा नीचे से आती है, और पंखे को फिरकी की तरह घुमाती है।',dict(pausa=.26)),
('S','Wo petrol nahi bacha raha tha, roz girne ki practice kar raha tha.','वो पेट्रोल नहीं बचा रहा था, रोज़ गिरने की प्रैक्टिस कर रहा था।',dict(pausa=.36)),
('T','Us shaam seth bachchi ki saari phirkiyan khareed leta hai.','उस शाम सेठ बच्ची की सारी फिरकियाँ ख़रीद लेता है।',dict(pausa=.28)),
('U','Lekin agli subah wo phir cheekhta hai, kyunki...','लेकिन अगली सुबह वो फिर चीख़ता है, क्योंकि...',dict()),
]
J=[]
for i,s,t,k in L:
    assert len(s.split())==len(t.split()),(i,len(s.split()),len(t.split())); J.append(dict(id=i,say=s,tts=t,**k))
json.dump(J,open(H+'/falas.json','w'),ensure_ascii=False,indent=1)
json.dump({
 "field":"plane","shape":"on_purpose",
 "strange_act":"Pilot udte helicopter ka engine roz apne haath se band kar deta hai",
 "big_question":"Wo apni hi jaan se kyun khelta hai, aur phirki ka kya kaam hai?",
 "doubter":"Saath baitha seth cheekhta hai, petrol bachane ka ilzaam lagata hai, button par taala laga deta hai, aakhir mein saari phirkiyan khareed leta hai",
 "stake_kind":"life","stake":"Pehle naukri, phir pahaaron ke upar dono ki jaan",
 "object":"Kaghaz ki phirki jo pilot helicopter par lagata hai",
 "new_thing_learned":"Engine band ho to bhi girte helicopter ka pankha neeche ki hawa se phirki ki tarah ghoomta hai, isliye wo utar sakta hai",
 "hooks":[
  "Ye pilot udte helicopter ka engine roz apne haath se band kar deta hai.",
  "Hawa mein engine band, aur ye pilot muskura raha hai.",
  "Is pilot ne seth ke saamne helicopter ka engine band kar diya, jaan boojh kar.",
  "Roz subah nau baje ye pilot apne helicopter ko aasman se gira deta hai.",
  "Ye seth roz helicopter se daftar jaata hai, aur roz raaste mein cheekhta hai.",
  "Is pilot ke helicopter par engine se zyada zaroori ek kaghaz ki phirki hai.",
  "Seth ne helicopter ke button par taala laga diya, kyunki pilot engine band kar deta tha.",
  "Ye pilot do hazaar foot upar engine band kar ke haath chhor deta hai.",
  "Is pilot ki naukri jaane wali hai, kyunki ye hawa mein engine band karta hai.",
  "Sab pilot engine chalate hain, ye pilot udte udte use band kar deta hai."],
 "questions":{
  "A":"Kya ye pagal hai, kyun band karta hai?","B":"Ab dono girenge?","C":"Phir band kiya hi kyun?","D":"Sach mein petrol ke liye?",
  "E":"Kya wo phir bhi karega?","F":"Pilot ko khilona kyun chahiye?","G":"Phirki se kya hoga?","H":"Ab pilot kya karega?",
  "I":"Aur agar button ki zaroorat par gayi?","J":"Wo chup kyun hai, usay kya pata hai?","K":"Ab kaun bachayega?","M":"Chaabi mil bhi gayi to kya hoga?",
  "N":"Lever neeche kyun, wo to aur gir raha hai?","O":"Engine band hai to pankha kaise ghoom raha hai?","P":"Ye kaise mumkin hua?","R":"To wo roz isi liye karta tha?","S":"Ab seth kya karega?"},
 "lines":{"doubt":"D","stake":"E","plant":"F","proof":"P","reason":["R","S"],"payoff":"T"}
},open(H+'/historia.json','w'),ensure_ascii=False,indent=1)
