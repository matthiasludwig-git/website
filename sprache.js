// Sprachumschalter für die Unterseiten, gleiche Regeln wie auf der Startseite
{
const $=i=>document.getElementById(i);
const startLinks=[...document.querySelectorAll('a[href^="index.html"]')];
const sprache=l=>{
 document.documentElement.lang=l;
 for(const k of ['de','en'])$('lang-'+k).setAttribute('aria-pressed',k===l);
 // Links zur Startseite führen zur passenden Sprachfassung
 for(const a of startLinks)a.setAttribute('href',(l==='en'?'en/':'./')+a.hash);
};
for(const k of ['de','en'])$('lang-'+k).addEventListener('click',()=>{try{localStorage.setItem('sprache',k)}catch{}sprache(k)});
const start=()=>({'#english':'en','#deutsch':'de'})[location.hash];
let alt;try{alt=localStorage.getItem('sprache')}catch{}
sprache(start()||(alt==='de'||alt==='en'?alt:/^de/i.test(navigator.language)?'de':'en'));
addEventListener('hashchange',()=>{const l=start();if(l)sprache(l)});
}
