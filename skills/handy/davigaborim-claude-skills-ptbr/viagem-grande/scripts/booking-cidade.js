// Rodar na página de busca do Booking (hostels, com as datas na URL). Pega os
// 5 hostels mais baratos com nota 8+ e 50+ avaliações, abre cada um com as
// mesmas datas e devolve uma linha por hostel:
// nome | km do centro | nota (avaliações) | check-in | 24h | cama | individual | duplo | coord | slug
// Preços: total da estadia. Passe as coordenadas ao perto.py.
await (async () => {
  const u = new URLSearchParams(location.search), ci = u.get('checkin'), co = u.get('checkout');
  const cards = [...document.querySelectorAll('[data-testid="property-card"]')].map(c => {
    const t = s => (c.querySelector(s)?.innerText || '').replace(/\s+/g, ' ').trim();
    const r = t('[data-testid="review-score"]');
    return {
      nome: t('[data-testid="title"]').slice(0, 28),
      dist: t('[data-testid="distance"]').replace(/ from (the )?centre.*/, ''),
      nota: parseFloat((r.match(/(\d+[.,]\d)/) || [])[1] || '0'),
      aval: parseInt(((r.match(/([\d,.]+) reviews?/) || [])[1] || '0').replace(/[,.]/g, '')),
      preco: parseFloat(((t('[data-testid="price-and-discounted-price"]').match(/[\d.,]+(?!.*[\d.,])/) || [])[0] || '0').replace(/,/g, '')),
      slug: (c.querySelector('a[data-testid="title-link"]')?.href || '').split('?')[0].replace(/.*\/hotel\//, '')
    };
  }).filter(c => c.nota >= 8 && c.aval >= 50).sort((a, b) => a.preco - b.preco).slice(0, 5);
  const resumo = q => {
    const min = f => Object.entries(q).filter(([k]) => f(k)).sort((a, b) => a[1] - b[1])[0];
    const cama = min(k => /bed in|dorm|bunk|pod|capsule/i.test(k));
    const indiv = min(k => /single/i.test(k) && !/bed in|dorm|bunk|pod|capsule/i.test(k));
    const duplo = min(k => /double|twin/i.test(k) && !/bed in|dorm|bunk/i.test(k));
    return [cama, indiv, duplo].map(e => e ? e[1] : '-').join(' | ');
  };
  const linhas = await Promise.all(cards.map(async c => {
    const r = await fetch(`/hotel/${c.slug}?checkin=${ci}&checkout=${co}&group_adults=1&no_rooms=1&selected_currency=EUR&lang=en-gb`, {credentials: 'include'});
    const html = await r.text();
    const d = new DOMParser().parseFromString(html, 'text/html');
    const ll = (html.match(/data-atlas-latlng="([-\d.]+),([-\d.]+)"/) || []).slice(1, 3).map(x => (+x).toFixed(5)).join(',');
    let tipo = ''; const q = {};
    d.querySelectorAll('#hprt-table tbody tr').forEach(tr => {
      const n = tr.querySelector('.hprt-roomtype-icon-link')?.textContent?.trim(); if (n) tipo = n;
      const p = tr.querySelector('.bui-price-display__value, .prco-valign-middle-helper')?.textContent?.replace(/[^0-9.,]/g, '');
      if (p) { const v = parseFloat(p.replace(/,/g, '')); if (!(tipo in q) || v < q[tipo]) q[tipo] = v; }
    });
    const b = d.body.textContent.replace(/\s+/g, ' ');
    const ck = (b.match(/Check-in\s*(?:From )?([0-9]{1,2}:[0-9]{2})/) || [])[1] || '?';
    return [c.nome, c.dist, c.nota + '(' + c.aval + ')', ck, /24-hour front desk/i.test(b) ? '24h' : '-', resumo(q), ll, c.slug.replace('.en-gb.html', '')].join(' | ');
  }));
  return ci + '>' + co + ' | cama | individual | duplo\n' + linhas.join('\n');
})()
