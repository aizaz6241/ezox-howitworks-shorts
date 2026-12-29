# writes falas.json : (id, who, pausa, Roman Urdu caption, the same sentence in Devanagari)
import json,os
SAAS='XrExE9yKIg1WjnnlVkGX'
L=[
('A',None,.30,"Is larke ki gaari ke brake fail hain, aur peeche iski hone wali saas baithi hai.","इस लड़के की गाड़ी के ब्रेक फ़ेल हैं, और पीछे इसकी होने वाली सास बैठी है।"),
('B',None,.20,"Saas ki god mein kheer ka pateela hai, aur shart bilkul saaf hai.","सास की गोद में खीर का पतीला है, और शर्त बिल्कुल साफ़ है।"),
('C',SAAS,.36,"Ek boond giri, to rishta khatam!","एक बूँद गिरी, तो रिश्ता ख़त्म!"),
('D',None,.30,"Ab gaari flyover se neeche bhaag rahi hai, aur aage sadak par bhains baithi hai.","अब गाड़ी फ़्लाईओवर से नीचे भाग रही है, और आगे सड़क पर भैंस बैठी है।"),
('E',None,None,"Ye pedal baar baar dabata hai, lekin brake wapas nahi aate.","ये पैडल बार बार दबाता है, लेकिन ब्रेक वापस नहीं आते।"),
('F',None,.36,"Peeche saas ko lagta hai ke ye naach raha hai.","पीछे सास को लगता है कि ये नाच रहा है।"),
('G',None,.26,"Phir iska haath handbrake par jaata hai, lekin kheer dekh kar ruk jaata hai.","फिर इसका हाथ हैंडब्रेक पर जाता है, लेकिन खीर देख कर रुक जाता है।"),
('H',None,.38,"Zor se kheencha, to kheer sadak par, aur dulhan kisi aur ke ghar.","ज़ोर से खींचा, तो खीर सड़क पर, और दुल्हन किसी और के घर।"),
('I',None,None,"To ye ek ek kar ke chhote gear lagata hai, aur engine gaari ko rokne lagta hai.","तो ये एक एक कर के छोटे गियर लगाता है, और इंजन गाड़ी को रोकने लगता है।"),
('J',None,.40,"Bhains bohot qareeb hai, phir bhi ye handbrake aahista aahista kheenchta hai.","भैंस बहुत क़रीब है, फिर भी ये हैंडब्रेक आहिस्ता आहिस्ता खींचता है।"),
('K',None,None,"Gaari bhains ki naak se ek ungli pehle ruk jaati hai.","गाड़ी भैंस की नाक से एक उँगली पहले रुक जाती है।"),
('L',None,.38,"Aur kheer ki ek boond bhi nahi giri.","और खीर की एक बूँद भी नहीं गिरी।"),
('M',None,None,"Asal mein kheer ke isi dar ne dono ki jaan bachayi.","असल में खीर के इसी डर ने दोनों की जान बचाई।"),
('N',None,.36,"Handbrake zor se kheencho, to pichhle pahiye jam ho jaate hain, aur gaari cycle ki tarah phisalti hai.","हैंडब्रेक ज़ोर से खींचो, तो पिछले पहिये जाम हो जाते हैं, और गाड़ी साइकिल की तरह फिसलती है।"),
('P',SAAS,.30,"Rishta pakka, beta!","रिश्ता पक्का, बेटा!"),
('Q',None,.44,"Khushi mein ye bata deta hai ke brake to fail hain.","ख़ुशी में ये बता देता है कि ब्रेक तो फ़ेल हैं।"),
('R',None,None,"Saas kaanp uthti hai, aur poora pateela iske sar par aa girta hai.","सास काँप उठती है, और पूरा पतीला इसके सर पर आ गिरता है।"),
]
O=[]
for i,w,p,s,t in L:
    d=dict(id=i,say=s,tts=t)
    if w: d['who']=w
    if p is not None: d['pausa']=p
    O.append(d)
json.dump(O,open(os.path.dirname(os.path.abspath(__file__))+'/falas.json','w'),ensure_ascii=False,indent=1)
