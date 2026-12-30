# writes falas.json and historia.json : (id, who, pausa, Roman Urdu caption, the same sentence in Devanagari, question in the viewer's head)
import json,os
L=[
('A',None,.30,"Bahar barf gir rahi hai, aur ye chowkidar sote logon ki khirkiyan khol raha hai.","बाहर बर्फ़ गिर रही है, और ये चौकीदार सोते लोगों की खिड़कियाँ खोल रहा है।","Itni thand mein ye khirkiyan kyun khol raha hai?"),
('B',None,.24,"Angeethi ki saari garmi bhi bahar bhaag rahi hai.","अँगीठी की सारी गर्मी भी बाहर भाग रही है।","Ye logon ko jama kyun raha hai?"),
('C',None,.24,"Sab wajah poochhte hain, lekin ye bas chiriya ka gaana sunta hai.","सब वजह पूछते हैं, लेकिन ये बस चिड़िया का गाना सुनता है।","Chiriya ka is se kya lena dena?"),
('D',None,.16,"Hotel ka seth is par roz chillata hai.","होटल का सेठ इस पर रोज़ चिल्लाता है।","Ye jawab kyun nahi deta?"),
('D2','boss',.34,"Hotel hai ya freezer?","होटल है या फ़्रीज़र?","Kya seth ise nikaal dega?"),
('E',None,.30,"Ek raat wo khirkiyan keelon se band karke ise naukri se nikaal deta hai.","एक रात वो खिड़कियाँ कीलों से बंद करके इसे नौकरी से निकाल देता है।","Ab ye kahan jaayega?"),
('F',None,.24,"Ye barf mein chal parta hai, lekin chiriya andar reh jaati hai.","ये बर्फ़ में चल पड़ता है, लेकिन चिड़िया अंदर रह जाती है।","Band kamre mein chiriya ka kya hoga?"),
('G',None,.40,"Kamra pehli baar garam hai, aur sab meethi neend sote hain.","कमरा पहली बार गरम है, और सब मीठी नींद सोते हैं।","To kya seth hi sahi tha?"),
('H',None,.44,"Phir ye rukta hai, kyunki chiriya ka gaana band ho gaya hai.","फिर ये रुकता है, क्योंकि चिड़िया का गाना बंद हो गया है।","Chiriya chup kyun ho gayi?"),
('I',None,.22,"Ye belcha uthata hai, aur saari khirkiyan tor deta hai.","ये बेलचा उठाता है, और सारी खिड़कियाँ तोड़ देता है।","Kya ye badla le raha hai?"),
('J','boss',.30,"Pakro is pagal ko!","पकड़ो इस पागल को!","Kya ab ye jail jaayega?"),
('K',None,.36,"Seth uthta hai, aur do qadam mein gir jaata hai.","सेठ उठता है, और दो क़दम में गिर जाता है।","Seth ko kya hua?"),
('L',None,.30,"Koi mehman apne pairon par khara nahi ho paata.","कोई मेहमान अपने पैरों पर खड़ा नहीं हो पाता।","Sab ko ek saath kya hua?"),
('M',None,.36,"Chowkidar sab ko khuli hawa mein kheench laata hai.","चौकीदार सब को खुली हवा में खींच लाता है।","Is kamre mein tha kya?"),
('N',None,.24,"Band kamre mein jalta koyla zehreeli gas banata hai, jo dikhti nahi, mehakti nahi.","बंद कमरे में जलता कोयला ज़हरीली गैस बनाता है, जो दिखती नहीं, महकती नहीं।","To chowkidar ko pata kaise chala?"),
('O',None,.34,"Sote insaan ko pata nahi chalta, lekin nanhi chiriya pehle girti hai.","सोते इंसान को पता नहीं चलता, लेकिन नन्ही चिड़िया पहले गिरती है।","Kya chiriya bach gayi?"),
('P',None,.32,"Barf mein chiriya aankh kholti hai, aur seth ke sar par gaati hai.","बर्फ़ में चिड़िया आँख खोलती है, और सेठ के सर पर गाती है।","Ab seth kya karega?"),
('Q',None,.36,"Ab angeethi sirf bahar jalti hai, aur sab se mota kambal chiriya ka hai.","अब अँगीठी सिर्फ़ बाहर जलती है, और सब से मोटा कंबल चिड़िया का है।","Aur chowkidar?"),
('R',None,None,"Lekin aadat to aadat hai, isliye aaj phir...","लेकिन आदत तो आदत है, इसलिए आज फिर...","Aaj phir kya?"),
]
H=os.path.dirname(os.path.abspath(__file__)); O=[]
for i,w,p,s,t,_ in L:
    d=dict(id=i,say=s,tts=t)
    if w: d['who']=w
    if p is not None: d['pausa']=p
    assert len(s.split())==len(t.split()),(i,len(s.split()),len(t.split())); O.append(d)
json.dump(O,open(H+'/falas.json','w'),ensure_ascii=False,indent=1)
json.dump(dict(shape='on_purpose',strange_act='Chowkidar barf ki raat mein sote mehmanon ki khirkiyan khol deta hai',big_question='Itni thand mein ye khirkiyan kyun kholta hai?',
 doubter='Hotel ka seth chillata hai aur ise nikaal deta hai, aakhir mein uski jaan isi ne bachayi',stake_kind='job',stake='Naukri jaati hai, aur band kamre mein sab ki jaan khatre mein hai',object='Pinjre ki nanhi chiriya jo har raat gaati hai',
 new_thing_learned='Band kamre mein jalta koyla (angeethi) aisi zehreeli gas banata hai jo na dikhti hai na mehakti hai',
 hooks=[L[0][3],"Ye chowkidar har raat sote mehmanon ko jaan boojh kar thand mein jama deta hai.","Is hotel mein raat ko koi aa kar sab ki khirkiyan khol jaata hai.","Barf ki raat mein is aadmi ne poore hotel ki khirkiyan tor deen.","Seth keelein thonk raha hai, aur chowkidar unhi khirkiyon ko khol raha hai.","Ye aadmi garam kamre se darta hai, aur khirki khol kar hi sota hai.","Sab kambal mein kaamp rahe hain, aur ye muskura kar ek aur khirki kholta hai.","Is chowkidar ki naukri sirf isliye gayi ke ye khirkiyan band nahi karta.","Chiriya chup hui, aur is aadmi ne belcha utha kar sheeshe tor diye.","Baarah mehman, ek angeethi, aur ek pagal jo sab khirkiyan khol deta hai."],
 questions={l[0]:l[5] for l in L},lines=dict(doubt='D',stake='E',plant='C',proof='K',reason=['N','O'],payoff='P')),open(H+'/historia.json','w'),ensure_ascii=False,indent=1)
