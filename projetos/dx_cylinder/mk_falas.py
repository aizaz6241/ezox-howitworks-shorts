import json,os
H=os.path.dirname(os.path.abspath(__file__))
D=[
('A','Is aadmi ko gas cylinder par ek khufiya code mila, aur ye use khazane ka pata samajh baitha.','इस आदमी को गैस सिलेंडर पर एक ख़ुफ़िया कोड मिला, और ये उसे ख़ज़ाने का पता समझ बैठा।',.30,None),
('B','Biwi ko roti banani hai, lekin ye cylinder utha kar nikal parta hai.','बीवी को रोटी बनानी है, लेकिन ये सिलेंडर उठा कर निकल पड़ता है।',None,None),
('C','Pehle ye cinema jaata hai, aur C-25 wali seat phaar deta hai.','पहले ये सिनेमा जाता है, और सी-पच्चीस वाली सीट फाड़ देता है।',.26,None),
('D','Andar se sirf purana popcorn nikalta hai.','अंदर से सिर्फ़ पुराना पॉपकॉर्न निकलता है।',.34,None),
('E','Phir ye hotel ka kamra C-25 kholta hai, jahan ek pehelwan naha raha hai.','फिर ये होटल का कमरा सी-पच्चीस खोलता है, जहाँ एक पहलवान नहा रहा है।',.16,None),
('F','Nikal yahan se!','निकल यहाँ से!',.36,'miner'),
('G','Raat tak aankh kaali hai, lekin cylinder ab bhi bahon mein hai.','रात तक आँख काली है, लेकिन सिलेंडर अब भी बाहों में है।',None,None),
('H','Tabhi ek andheri gali mein ise ghar number C-25 dikhta hai.','तभी एक अंधेरी गली में इसे घर नंबर सी-पच्चीस दिखता है।',.36,None),
('I','Ye ghanti bajata hai, aur darwaza kholne wale baba cylinder dekh kar kaanp jaate hain.','ये घंटी बजाता है, और दरवाज़ा खोलने वाले बाबा सिलेंडर देख कर काँप जाते हैं।',.20,None),
('J','Ise neeche rakho!','इसे नीचे रखो!',.40,'boss'),
('K','Baba ne saari umar cylinder hi check kiye hain.','बाबा ने सारी उमर सिलेंडर ही चेक किए हैं।',None,None),
('L','Wo batate hain ke ye khazana nahi, agle test ki tareekh hai.','वो बताते हैं कि ये ख़ज़ाना नहीं, अगले टेस्ट की तारीख़ है।',.32,None),
('M','A se D tak har letter teen mahine hain, aur number saal hai.','ए से डी तक हर लेटर तीन महीने हैं, और नंबर साल है।',None,None),
('N','Yani is cylinder ka test September 2025 tak hona tha.','यानी इस सिलेंडर का टेस्ट सितंबर दो-हज़ार-पच्चीस तक होना था।',.30,None),
('O','Test mein dekhte hain ke cylinder kamzor ya leak to nahi.','टेस्ट में देखते हैं कि सिलेंडर कमज़ोर या लीक तो नहीं।',.34,None),
('P','Aur ye subah se usi ko gale laga kar ghoom raha hai.','और ये सुबह से उसी को गले लगा कर घूम रहा है।',.42,None),
('Q','Ab ye har cylinder ka code parhta hai, aur tareekh guzri ho to wapas karta hai.','अब ये हर सिलेंडर का कोड पढ़ता है, और तारीख़ गुज़री हो तो वापस करता है।',.30,None),
('R','Lekin biwi aaj bhi sab ko batati hai ke...','लेकिन बीवी आज भी सब को बताती है कि...',None,None),
]
L=[]
for i,s,t,p,w in D:
    d=dict(id=i,say=s,tts=t)
    if w: d['who']=w
    if p: d['pausa']=p
    L.append(d); assert len(s.split())==len(t.split()),(i,len(s.split()),len(t.split()))
json.dump(L,open(H+'/falas.json','w'),ensure_ascii=False,indent=1)
