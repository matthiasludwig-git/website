// Gemeinsames Skript der Startseite, Deutsch (index.html) und Englisch (en/index.html)
{
const $=i=>document.getElementById(i);
const lang=document.documentElement.lang;
const EN={
 "Bayern": "Bavaria",
 "Hessen": "Hesse",
 "Mecklenburg-Vorpommern": "Mecklenburg-Western Pomerania",
 "Niedersachsen": "Lower Saxony",
 "Nordrhein-Westfalen": "North Rhine-Westphalia",
 "Rheinland-Pfalz": "Rhineland-Palatinate",
 "Sachsen": "Saxony",
 "Sachsen-Anhalt": "Saxony-Anhalt",
 "Thüringen": "Thuringia",
 "ganz Deutschland, inkl. English Shows": "all of Germany, incl. English Shows",
 "nur English Shows": "English Shows only"
};
const t=s=>lang==='en'?EN[s]||s:s;

// Sprachwahl: Jede Sprache hat eine eigene Adresse. Links mit #english oder #deutsch und die gemerkte Wahl führen dorthin
const andere=lang==='en'?'../':'en/',wunsch={'#english':'en','#deutsch':'de'}[location.hash];
let alt;try{alt=localStorage.getItem('sprache')}catch{}
if(wunsch?wunsch!==lang:lang==='de'&&alt==='en')location.replace(andere+(wunsch?'':location.hash));
document.querySelectorAll('.sprache a,.auch-englisch').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('sprache',a.hreflang)}catch{}}));
if($('auch-englisch'))$('auch-englisch').hidden=!!alt||/^de/i.test(navigator.language);

// Anmeldung geht im Hintergrund an Brevo, die Antwort erscheint hier auf der Seite.
// Zwei Brevo-Formulare, gleiche Liste: das deutsche steht im action-Attribut, dieses verschickt die englische Bestätigungsmail
const FORM_EN='https://01e1861d.sibforms.com/serve/MUIFAKNDIjImjA2Rocjq-9Ci8EMC6Tyjf5WGOLUBR_Zo1-i7hlDqjbKGtmgJCFg_EAY6zL4sZHIRwzFgVcx_KRhz--pAFAUn2FbxbuYat9WNW0WKdB3e-LymTcxLz3I-A1o-PhwuWP716kJGcDum1Nmn01xoAV1xDfetI2yT5t5jTdd5D9CTK7TPEZt0dNXEXu1puaDYuXCPqHf_Tg==';
$('nl-form').addEventListener('submit',async e=>{
 e.preventDefault();
 const f=e.currentTarget,knopf=f.querySelector('[type=submit]');
 $('nl-fehler').hidden=true;knopf.disabled=true;
 // Englische Mail bei englischer Seite oder wenn nur English Shows gewählt ist
 const daten=new FormData(f),nurEn=daten.getAll('REGION[]').join()==='English Shows',en=lang==='en'||nurEn;
 daten.set('locale',en?'en':'de');
 let ok=false;
 try{ok=(await(await fetch(en?FORM_EN:f.action,{method:'POST',body:new URLSearchParams(daten)})).json()).success===true}catch{}
 knopf.disabled=false;
 if(!ok){$('nl-fehler').hidden=false;return}
 f.hidden=true;$('nl-fertig').hidden=false;$('nl-fertig').focus();
});

const laender=[...document.querySelectorAll('.chip input')];
// Ohne Auswahl gibt es alles inklusive English Shows, sonst genau das Angeklickte
const wahl=()=>{const w=laender.filter(l=>l.checked).map(l=>t(l.value)).join(', '),en=$('nl-en').checked;
 $('nl-wahl').textContent=w?w+(en?' + English Shows':''):t(en?'nur English Shows':'ganz Deutschland, inkl. English Shows')};
$('nl-form').addEventListener('change',wahl);wahl();

// Vergangene Termine fallen automatisch raus
const d=new Date(),z=n=>String(n).padStart(2,'0'),heute=`${d.getFullYear()}-${z(d.getMonth()+1)}-${z(d.getDate())}`;
document.querySelectorAll('[data-datum]').forEach(li=>{if(li.dataset.datum<heute)li.remove()});

// Mix Shows: erst vier zeigen, der Rest kommt über „Mehr laden“
const mix=[...document.querySelectorAll('#mixliste [data-datum]')];
let anzahl=4;
const zeig=()=>{mix.forEach((li,i)=>li.hidden=i>=anzahl);$('mehr').hidden=anzahl>=mix.length};
$('mix-leer').hidden=mix.length>0;
$('mehr').addEventListener('click',()=>{anzahl+=4;zeig()});zeig();
}
