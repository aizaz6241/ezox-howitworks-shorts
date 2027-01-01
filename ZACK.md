# What Zack D. Films does (measured 2027-01-01 on six Shorts that Aizaz sent) and how we do it in Hindi
Method: word times with Whisper, pitch and loudness with Praat. Learn the SHAPE. Never copy a sentence, a topic, a title or a picture of his.

## Numbers
| film | s | words | sentences | words a minute | words a sentence |
|---|---|---|---|---|---|
| lightning stool | 28.6 | 81 | 4 | 175 | 20 |
| awnings | 43.2 | 118 | 9 | 167 | 13 |
| New Year's Eve marathon | 64.0 | 183 | 9 | 173 | 20 |
| searching the unknown | 47.7 | 136 | 10 | 173 | 14 |
| bats in the golf net | 38.8 | 121 | 7 | 190 | 17 |
| pyramid ball drop | 66.5 | 171 | 9 | 161 | 19 |
Our model film `charger`: 53 s, 156 Hindi words, 11 sentences, about 175 words a minute, pitch 89 / 138 / 235 Hz.

## The voice: why it never sounds flat
1. **Every sentence starts high and comes down.** Start about +4 to +6 semitones above his middle, end about -4. So every sentence sounds finished and the next one sounds like news.
2. **Big range, same loudness.** Pitch 90 to 246 Hz, middle about 147, about 20 semitones inside one sentence, while the loudness changes by only 2 to 3 dB. "Louder and softer" is really higher and lower. Never solve it with volume.
3. **Fast on what is easy, slow on what matters.** Inside one sentence he goes from 6-9 syllables a second (linking words: "while the others became", "but you don't even") down to 2-3.5 on the number, the danger or the new thing ("floor 68, you might", "says it's yours if").
4. **Breaths.** .30-.45 s between sentences, .20-.30 at a comma, and ONE or TWO long ones of .5-.75 s just before the payoff ("And somewhere around floor 68, [.74] you might actually stop falling").
5. No shouting, no "wow", no questions to the audience like a teacher. He tells it as if it is happening now.
How we get it: ElevenLabs model eleven_v4 (NEVER eleven_v3, see BIMBLE.md 3), the WHOLE script in one request (melody runs through), 3 seeds, tools/voz.py measures each take against these numbers and keeps the best. Directions in square brackets ([curious], [surprised], [serious], [whispers]) at most 5 times.

## The script
**Hook (first sentence, 3.5-5.5 s, 11-17 words).** No greeting, no topic, no "did you know". The film is already running. Four kinds that he uses:
- *strange act:* a person does something odd with an object, reason unknown ("He twisted the glass feet of the stool before climbing on top as the thunderstorm approached").
- *you, in trouble:* "You fall out of a helicopter, hundreds of feet above a skyscraper."
- *a thing that cannot see its danger:* "The bat couldn't see the net and flew straight into it."
- *impossible order / bet:* "Grind down all four sides of the Great Pyramid", "He says it's yours if you can run a marathon before the year ends."
Every hook holds ONE thing you can see + ONE thing that is wrong + no explanation.
**Sentence 2 makes it matter.** Who, what is at stake ("You see, his job was ...", "if lightning struck, he could get instantly electrocuted").
**Then a chain.** Each sentence exists because of the one before. First words in the six films: So, But, Now, Then, Which, And, By, As, Because, That way. Test: if two sentences can be swapped, the chain is broken.
**Something rises all the time.** A countdown (floor 93, 86, 78, 68), miles, hours, tons, more bats. Exact numbers, never "many".
**A new problem every 6-9 seconds.** Solve one, the next one appears. The question of the hook stays open until the last quarter.
**Everyday pictures for hard things:** "stretches like a cheap hammock", "wrapped around you like a sleeping bag". Never a technical word without a picture.
**The last sentence hits and stops.** 10-17 words, a twist, a joke or a cold fact: "...minus the cost of the private jet and the lawyer you'll need", "the net was approved by the city, so it stayed up". No goodbye, no "follow". The film is over within .5 s.
**The picture shows exactly the noun that is being said**, and a new view comes about every 2 seconds (the shots flow into each other, hard cuts are rare).

## Our shape for "how it works" (model: filmes/charger/falas.json)
1. Hook: what this machine keeps away from YOU, or the mad thing it does, with one exact number. "Charger lagate hi, tumhare aur 230 volt ke beech sirf chaar millimeter bachte hain."
2. Kyunki: the two things that do not fit together (230 against 5).
3. What would happen without the machine. SHOW the disaster (the phone burns). This is the strongest picture, before second 15.
4-5. Isliye / Phir: the energy or the material goes in, part 1 works on it, and it gets STUCK.
6. The secret, short (4-10 words): "Kyunki agli coil is se judi hui hai hi nahi!"
7-8. Lekin: how it gets across anyway, and the number that changes (230 falls to 5 on the screen).
9. Yani: the thought that turns the head: "us ne deewar ko kabhi chhua hi nahi".
10. Lekin: the real-world sting with a fact from a real test (400 fakes, 3 passed).
11. One short whispered line to the viewer. The last picture is the first picture again.
Change the shape from film to film: start with a disaster, with a person, with a bet, with a mistake. Never three films in a row with the same kind of hook (write `gancho` in log.json).

## Hindi
Think in Hindi, as a friend tells it at a tea stall, understood in India and Pakistan alike. Only words a 10-year-old uses; English words that everybody says (charger, coil, chip, engine, fuel, phone) stay. No Sanskrit-heavy or Persian-heavy words. Measured: 156 words = 52 s.
