// Word times of the narration. em('C','jal') = second in which the word "jal" of sentence C starts; em('C') = start of the sentence; fim('C') = its end.
const T = await (await fetch('./tempo.json')).json(), F = Object.fromEntries(T.frases.map(f => [f.id, f])), L = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
export const DUR = T.dur, fim = id => F[id].ate;
export const em = (id, w, n = 0) => { if (!w) return F[id].de; const r = F[id].w.filter(x => L(x[0]) === L(w))[n]; if (!r) throw new Error(`no word "${w}" in sentence ${id}`); return r[1]; };
