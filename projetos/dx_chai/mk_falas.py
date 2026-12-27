import json,os
H=os.path.dirname(os.path.abspath(__file__))
D=[
('A','Ye aadmi har raat chai chhor kar bhaagta hai, sirf train ki peeth dekhne ke liye.','ये आदमी हर रात चाय छोड़ कर भागता है, सिर्फ़ ट्रेन की पीठ देखने के लिए।',.30,None),
('B','Ise bas garam chai chahiye, lekin train hamesha pehle aa jaati hai.','इसे बस गरम चाय चाहिए, लेकिन ट्रेन हमेशा पहले आ जाती है।',None,None),
('C','Aur ye sirf aakhri dabbe ka bada X dekhta hai.','और ये सिर्फ़ आख़िरी डब्बे का बड़ा एक्स देखता है।',.28,None),
('D','Chai wala kehta hai, us dabbe mein iski mehbooba baithi hai.','चाय वाला कहता है, उस डब्बे में इसकी महबूबा बैठी है।',.16,None),
('D2','Phir chala aashiq!','फिर चला आशिक़!',.34,'boss'),
('E','Ye muskura kar thandi chai pee leta hai.','ये मुस्कुरा कर ठंडी चाय पी लेता है।',.34,None),
('F','Phir ek raat station dhund mein doob jaata hai.','फिर एक रात स्टेशन धुंध में डूब जाता है।',None,None),
('G','Train guzarti hai, aur iske haath se glass gir jaata hai.','ट्रेन गुज़रती है, और इसके हाथ से गिलास गिर जाता है।',.36,None),
('H','Aaj aakhri dabbe par X hai hi nahi.','आज आख़िरी डब्बे पर एक्स है ही नहीं।',.42,None),
('I','Ye bhaag kar lever dabata hai, aur signal laal ho jaata hai.','ये भाग कर लीवर दबाता है, और सिग्नल लाल हो जाता है।',None,None),
('J','Peeche aati express cheekhti hui raaste mein ruk jaati hai.','पीछे आती एक्सप्रेस चीख़ती हुई रास्ते में रुक जाती है।',.24,None),
('L','Driver aur saare musafir is par chillate hain.','ड्राइवर और सारे मुसाफ़िर इस पर चिल्लाते हैं।',.16,None),
('K','Pagal ho gaye ho?','पागल हो गए हो?',.32,'miner'),
('M','Lekin ye laltain uthata hai, aur dhund mein chal parta hai.','लेकिन ये लालटेन उठाता है, और धुंध में चल पड़ता है।',.40,None),
('N','Engine se das qadam aage, andhere mein wohi X chamakta hai.','इंजन से दस क़दम आगे, अंधेरे में वही एक्स चमकता है।',.46,None),
('O','Wahan aadhi train khari hai, aur andar sab so rahe hain.','वहाँ आधी ट्रेन खड़ी है, और अंदर सब सो रहे हैं।',.34,None),
('P','Raaste mein dabbon ka jor toota, aur engine aadhi train le gaya.','रास्ते में डब्बों का जोड़ टूटा, और इंजन आधी ट्रेन ले गया।',None,None),
('Q','X sirf aakhri dabbe par hota hai, X dikha matlab poori train aa gayi.','एक्स सिर्फ़ आख़िरी डब्बे पर होता है, एक्स दिखा मतलब पूरी ट्रेन आ गई।',.34,None),
('R','Us raat sab ise garam chai pilana chahte hain.','उस रात सब इसे गरम चाय पिलाना चाहते हैं।',.26,None),
('S','Lekin pehle ghoont se pehle, agli train aa jaati hai.','लेकिन पहले घूँट से पहले, अगली ट्रेन आ जाती है।',None,None),
]
L=[]
for i,s,t,p,w in D:
    d=dict(id=i,say=s,tts=t)
    if w: d['who']=w
    if p: d['pausa']=p
    L.append(d); assert len(s.split())==len(t.split()),(i,len(s.split()),len(t.split()))
json.dump(L,open(H+'/falas.json','w'),ensure_ascii=False,indent=1)
