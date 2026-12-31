# mk_falas.py : writes falas.json (caption in Roman Urdu | voice in Devanagari) and historia.json
import json,os
H=os.path.dirname(os.path.abspath(__file__))
T='''A||.32|Ye driver poori baraat ki train rok kar baitha hai, sirf ek lohe ke chhalle ke liye.|ये ड्राइवर पूरी बारात की ट्रेन रोक कर बैठा है, सिर्फ़ एक लोहे के छल्ले के लिए।
B||.26|Suraj doobne tak dulha nahi pahuncha, to rishta toot jayega.|सूरज डूबने तक दूल्हा नहीं पहुँचा, तो रिश्ता टूट जाएगा।
C||.16|Dulhe ke abba chillate hain, kyunki saamne patri bilkul khaali hai.|दूल्हे के अब्बा चिल्लाते हैं, क्योंकि सामने पटरी बिल्कुल ख़ाली है।
C2|boss|.34|Ek chhalle ke liye!|एक छल्ले के लिए!
D||.32|Driver jawab nahi deta, bas apna sweater bunta rehta hai.|ड्राइवर जवाब नहीं देता, बस अपना स्वेटर बुनता रहता है।
E||.24|Do ghante baad dulha use apni sone ki anguthi de deta hai.|दो घंटे बाद दूल्हा उसे अपनी सोने की अँगूठी दे देता है।
F||.38|Driver anguthi jeb mein rakhta hai, aur kehta hai, ye wala nahi.|ड्राइवर अँगूठी जेब में रखता है, और कहता है, ये वाला नहीं।
G||.24|Ab abba khud engine mein ghus kar lever kheench dete hain.|अब अब्बा ख़ुद इंजन में घुस कर लीवर खींच देते हैं।
H||.26|Do sau baraati nachte hue andheri surang ki taraf chal parte hain.|दो सौ बाराती नाचते हुए अँधेरी सुरंग की तरफ़ चल पड़ते हैं।
I||.18|Driver bhaag kar charhta hai, aur surang se zara pehle brake laga deta hai.|ड्राइवर भाग कर चढ़ता है, और सुरंग से ज़रा पहले ब्रेक लगा देता है।
I2|boss|.42|Teri naukri gayi!|तेरी नौकरी गई!
J||.44|Tabhi andheri surang mein ek roshni chamakti hai.|तभी अँधेरी सुरंग में एक रोशनी चमकती है।
K||.36|Aur usi patri se doosri train garajti hui nikalti hai.|और उसी पटरी से दूसरी ट्रेन गरजती हुई निकलती है।
L||.36|Aur uske driver ke baazu mein wohi lohe ka chhalla hai.|और उसके ड्राइवर के बाज़ू में वही लोहे का छल्ला है।
M||.24|Surang mein patri ek hai, isliye chhalla bhi ek hai.|सुरंग में पटरी एक है, इसलिए छल्ला भी एक है।
N||.34|Jis ke paas chhalla ho, sirf wohi train andar ja sakti hai.|जिस के पास छल्ला हो, सिर्फ़ वही ट्रेन अंदर जा सकती है।
O||.28|Doosra driver chhalla phenkta hai, aur ye use hawa mein pakar leta hai.|दूसरा ड्राइवर छल्ला फेंकता है, और ये उसे हवा में पकड़ लेता है।
P||.32|Baraat waqt par pahunchti hai, aur abba wohi sweater pehen kar naachte hain.|बारात वक़्त पर पहुँचती है, और अब्बा वही स्वेटर पहन कर नाचते हैं।
Q||.2|Lekin dulhan uthti hi nahi, use bhi pehle chhalla chahiye.|लेकिन दुल्हन उठती ही नहीं, उसे भी पहले छल्ला चाहिए।'''
L=[]
for r in T.split('\n'):
    i,w,p,s,t=r.split('|'); d=dict(id=i,say=s,tts=t,pausa=float(p)); w and d.update(who=w); L.append(d)
json.dump(L,open(H+'/falas.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
S=dict(shape='on_purpose',strange_act='Train ka driver poori baraat ko rok kar aaram se sweater bunta hai',
 big_question='Lohe ke chhalle mein aisa kya hai ke iske bina train nahi chalti?',
 doubter='Dulhe ke abba chillate hain, khud train chala dete hain, naukri se nikaalte hain, aakhir mein usi ka sweater pehente hain',
 stake_kind='life',stake='Pehle rishta aur naukri, phir do sau baraatiyon ki jaan',object='Dulhe ki sone ki anguthi, jo driver ki jeb mein reh jaati hai',
 new_thing_learned='Ek patri, ek chhalla: jis ke paas chhalla ho sirf wohi train andar ja sakti hai',
 hooks=[L[0]['say'],
 'Do sau log is driver par chilla rahe hain, aur ye engine par baith kar sweater bun raha hai.',
 'Is driver ko sone ki anguthi mili, lekin ise lohe ka chhalla chahiye.',
 'Signal khula hai, patri khaali hai, phir bhi ye driver train nahi chalata.',
 'Ek lohe ke chhalle ne poori baraat ko jungle mein rok diya.',
 'Dulhe ka baap khud train chalane laga, kyunki driver sweater bun raha tha.',
 'Ye driver kehta hai, pehle mera chhalla lao, phir dulha aage jayega.',
 'Baraat naach rahi hai, dulha ro raha hai, aur train ka driver hil nahi raha.',
 'Is aadmi ne ek chhalle ke liye apni naukri daao par laga di.',
 'Ye train tab tak nahi chalegi, jab tak is driver ko ek chhalla nahi milta.'],
 questions=dict(A='Lohe ke chhalle mein aisa kya hai?',B='Kya ye waqt par pahunchenge?',C='Patri khaali hai to rukna kyun?',C2='Sach mein, itni si cheez ke liye?',D='Ye batata kyun nahi?',E='Kya sone se maan jayega?',F='To phir kaun sa chhalla?',G='Kya abba train chala lenge?',H='Surang mein kya hai?',I='Isne kyun roka?',I2='Kya driver sach mein pagal tha?',J='Ye roshni kis ki hai?',K='Agar ye andar hote to?',L='Chhalla uske paas kyun tha?',M='Ek hone se kya hota hai?',N='Ab chhalla ise kaise milega?',O='Kya shaadi ho jayegi?'),
 lines=dict(doubt='C',stake='B',plant='F',proof='K',reason=['M','N'],payoff='Q'))
json.dump(S,open(H+'/historia.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
