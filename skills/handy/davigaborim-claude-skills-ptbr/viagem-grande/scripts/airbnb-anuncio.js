// Rodar na página de um anúncio do Airbnb (com datas na URL). Rola a página
// para carregar o mapa e as regras, e devolve: bairro | check-in | coord | total.
// Se vier "?", a página ainda carregava: rode de novo.
await (async () => {
  for (let k = 0; k < 2; k++) for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 400)); }
  await new Promise(r => setTimeout(r, 2500));
  const b = document.body.innerText;
  const bairro = ((b.match(/Where you.ll be\s*\n([^\n]+)/) || [])[1] || '?').trim();
  const ck = ((b.match(/Check-in(?::| after)\s*([^\n]+)/) || [])[1] || '?').trim();
  const ll = [...document.querySelectorAll('a[href*="maps.google"],a[href*="google.com/maps"]')].map(a => (a.href.match(/ll=([-\d.]+,[-\d.]+)/) || [])[1]).filter(Boolean)[0] || '?';
  const total = (b.match(/€\s?[\d,.]+\s*total/) || ['?'])[0];
  return [bairro, ck, ll, total].join(' | ');
})()
