// Rodar na busca do Airbnb (quarto privativo, com datas e currency=EUR na URL).
// Devolve os 4 mais baratos com nota 4,7+ e 10+ avaliações:
// título | nota (avaliações) | banheiro | total da estadia com taxas | id
// O anúncio é montado no navegador: para ver bairro e check-in, abra
// airbnb.com/rooms/<id> só se o preço ficar a até €10/noite da cama em hostel.
[...document.querySelectorAll('[data-testid="card-container"]')].map(c => {
  const x = c.innerText;
  const nota = x.match(/([\d.]+) out of 5 average rating, (\d+) reviews?/) || [];
  const total = parseFloat(((x.match(/€\s?([\d,.]+)\s*total/) || x.match(/€\s?([\d,.]+)/) || [])[1] || '0').replace(/,/g, ''));
  const L = x.split('\n').map(s => s.trim()).filter(Boolean);
  const i = L.findIndex(l => /^(Room|Private room|Home|Rental unit|Guesthouse|Condo|Hostel|Hotel) in/.test(l));
  const nome = L.slice(i + 1).find(l => !/out of 5|^\d|^New$|Guest favorite|·|^,$/.test(l)) || '';
  const id = (c.querySelector('a[href*="/rooms/"]')?.href || '').match(/rooms\/(\d+)/)?.[1] || '';
  return {total, nota: +(nota[1] || 0), aval: +(nota[2] || 0), t: ((L[i] || '') + ': ' + nome).slice(0, 45), banho: (L.find(l => /bath/i.test(l)) || '').slice(0, 18), id};
}).filter(c => c.nota >= 4.7 && c.aval >= 10 && c.total > 0).sort((a, b) => a.total - b.total).slice(0, 4)
  .map(c => [c.t, c.nota + '(' + c.aval + ')', c.banho, '€' + c.total, c.id].join(' | ')).join('\n') || 'nenhum com nota 4,7+ e 10+ avaliações'
