/* Le um produto do site da Maranne (Bagy): cores, tamanhos, ids das variacoes,
   estoque, preco e fotos. Rodar no navegador embutido, numa pagina aberta de
   www.maranne.com.br (o site barra leitura por Python/curl com erro 403).
   Troque SLUG pelo slug do produto (a parte da URL antes da cor).
   Pede uma cor por vez: em paralelo a Bagy devolve erro 429. */
const SLUG = "camiseta-de-malha-de-viscose-gola-v";
const pausa = ms => new Promise(r => setTimeout(r, ms));
async function pagina(url, t = 0) {
  const r = await fetch(url, { credentials: "same-origin" });
  if (r.status === 429 && t < 3) { await pausa(2000 + 2000 * t); return pagina(url, t + 1); }
  const h = await r.text();
  const i = h.indexOf("product: {");
  if (i < 0) return null;
  return JSON.parse(h.slice(i + 9, h.indexOf("\n", i)).trim().replace(/,$/, ""));
}
const p = await pagina("/" + SLUG);
const out = { produto_id: p.id, nome: p.name, preco: p.price, preco_de: p.price_compare, cores: [] };
const cores = (p.colors || []).length ? p.colors : [{ name: null, slug: null, hexadecimal: null, url: "/" + SLUG }];
for (const [n, c] of cores.entries()) {
  if (n) await pausa(1200);
  const pc = await pagina(c.url);
  const vs = (pc && pc.variations) || [];
  if (!vs.length) continue;
  out.cores.push({
    cor: c.name, slug: c.slug, hex: c.hexadecimal, url: c.url,
    fotos: (vs[0].images || []).map(x => x.src),
    variacoes: vs.map(v => ({ tamanho: v.attribute && v.attribute.name, id: v.id, estoque: v.balance || 0, preco: v.price, sku_erp: v.external_id }))
  });
}
JSON.stringify(out);
