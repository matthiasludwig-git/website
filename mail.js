// Mailadressen stehen im HTML nur als „name (at) domain“, damit einfache Sammel-Bots sie nicht finden.
// Hier werden daraus normale, klickbare Adressen
for(const a of document.querySelectorAll('a[data-name]')){
 const adresse=a.dataset.name+String.fromCharCode(64)+a.dataset.domain;
 a.href='mailto:'+adresse;a.textContent=adresse;
}
