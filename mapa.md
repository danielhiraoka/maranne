# Mapa

Índice do que existe nesta pasta. Atualize ao criar uma pasta ou tipo de página novo.

## Repositório
- GitHub privado: https://github.com/danielhiraoka/maranne (branch `main`). Antes de trabalhar: `git pull`; depois: commit, `git pull --rebase`, `git push`.

## Regras
- `AGENTS.md` — regras da wiki para qualquer agente (Claude Code, Codex…). `CLAUDE.md` e `.agents/rules/maranne.md` (Antigravity) só apontam para ele.

- `.agents/agora.py` — data/hora de São Paulo e o arquivo de log do dia (usar antes de registrar)
- `.agents/configurar.py` — prepara um computador novo (Mac ou Windows): atalho de skills + `.venv`
- `.gitignore` / `.gitattributes` — o que não vai para o GitHub e fim de linha igual nos dois sistemas

## Comece por aqui
- `pendencias.md` — lista única do que está em aberto, com prazos e descontos ativos (ler no começo; dar baixa ao resolver)
- `regras-comerciais.md` — decisões em vigor de preço, promoção, ads e Amazon (ler antes de agir nesses temas)
- `.agents/indice.py` — linha do tempo de um SKU, anúncio, loja ou tema a partir das etiquetas do log (`python3 .agents/indice.py sku/2605084`)

## Wiki
- `guias/api-producao-emori.md` — API de produção do Admin Emori (corte, fila de corte, costura nas oficinas): como chamar com `.agents/producao.py`, parâmetros, ações de escrita e cuidados
- `guias/descricao-produto.md` — padrão de títulos, descrições, medidas, tecidos e kits (usado pelas skills de cadastro)
- `pessoas.md` — sócios, equipe, quem cuida de quê, contatos externos
- `precos/<data>_<loja>-<tema>-antes.csv` — preços salvos antes de uma mudança em lote (para poder voltar)
- `analises/<data>_<tema>.md` — análises de vendas, margem, promoções e ads (relatórios completos; o log aponta para elas; ex.: `2026-12-04_monte-seu-kit-vs-kit6.md`)
- `analises/dados/<data>_*` — dados brutos e scripts de uma análise (JSON da produção, estoque real, cálculo), para refazer ou conferir
- `analises/acompanhamento-<tema>.md` — páginas vivas de acompanhamento (uma linha por semana + registro das mudanças); ex.: `acompanhamento-pagina-kit23.md` (conversão da página do Kit23 no site)
- `site/<data>_script-<tema>.html` — scripts prontos para colar na Bagy (Scripts), com o que fazem e como desligar; `site/<data>_<pagina>.html` — blocos de HTML para landing pages da Bagy (ex.: `2026-11-30_monte-seu-kit-camisetas.html`, bloco "Leve 5, pague 4" da página /kit-5-camisetas-malha-gola-v-manga-curta-feminina; `site/2026-12-07_monte-seu-kit-regatas-decote-quadrado.html`, leve 5 pague 4 da regata decote quadrado); `site/banners-black-friday/` — banners da Black (molde.html + PNGs); `site/banners-novidades/` — banner Novidades pós-Black (home 1920×650 e 650×900; faixa das categorias 1920×300 e 800×300); `site/banners-kits-essenciais/` — banner Kits essenciais da home (1920×650 e 650×900); `site/banners-monte-seu-kit/` — banner Monte seu kit / Leve 5, pague 4 (1920×650 e 650×900)
- `site/whatsapp-<tema>/` — artes e textos para o grupo de WhatsApp (molde.html, fotos, PNG, `texto-whatsapp.md`; link do Canva editável no log). Ex.: `site/whatsapp-promo-1212/`
- `ads/google/<data>_<tema>/` — imagens de anúncio do Google Ads exportadas do Canva (link editável no log). Ex.: `ads/google/2026-12-18_calcas/` e `ads/google/2026-12-18_pijamas/` (grupos da PMax)
- `ads/videos/<data>_<origem>/` — vídeos de anúncio baixados (ex.: `ads/videos/2026-12-18_meta/`, reels da Meta usados na PMax do Google; ids e grupos no log)
- `site/banners-<tema>/` — banners do site (molde.html, fotos, PNG; link do Canva no log). Banner de categoria da Bagy: 1680×400. Ex.: `site/banners-promo-1212/`
- `site/tabelas-medidas/` — tabelas de medidas com croqui (SVG/PNG/PDF, prontas para importar no Canva) e o script que as gera
- `log/AAAA/MM/` — diário de ações, análises e decisões (buscar por etiqueta)

## Ferramentas
- Skills ficam em `.agents/skills/` (`.claude/skills` é atalho)
- Plugin MCP do Antigravity em `.agents/plugins/maranne-mcps/` — declara os 5 servidores MCP da Maranne (Bling, Clent, DAH Digital, Emori, NFE DAH) apenas para este projeto (sem segredos; cada pessoa faz o próprio login OAuth)
- Skill `find-skills` (`.agents/skills/find-skills/`, da Vercel) — procura skills prontas no ecossistema (skills.sh) quando pedirem "tem skill para X?"; usa `npx skills` (precisa de Node)
- Skill `criar-combos` (`.agents/skills/criar-combos/`) — fotos de kits 3:4 para a Bagy a partir das fotos individuais
- Skill `converter-heic` (`.agents/skills/converter-heic/`) — converte fotos .HEIC do iPhone para .JPG: abre a caixa para escolher as fotos e salva na subpasta `jpg` da pasta delas, sem apagar o original. Dois cliques: `converter-heic.command` (Mac) ou `converter-heic.bat` (Windows), na raiz
- Skill `criar-produto` (`.agents/skills/criar-produto/`) — cadastra produto novo no Bling (título, descrição no modelo, preços, cores × tamanhos, fiscal de produto parecido, GTIN) e sobe as fotos de uma pasta (computador ou Drive) para o Drive e para o Bling
- Skill `criar-kit-bling` (`.agents/skills/criar-kit-bling/`) — cadastra kits no Bling a partir de um SKU com cores × tamanhos (padrão `<base>Kit21P`)
- Skill `ordem-de-corte` (`.agents/skills/ordem-de-corte/`) — ordem de corte e prioridade de costura: vendas/estoque do NFE DAH (2 Blings, kits desmembrados) × status das folhas na API de produção, sempre com folha + pedido do Bling (`scripts/situacao_producao.py`); só enviar a reordenação com pedido do usuário
- Skill `vincular-amazon-bling` (`.agents/skills/vincular-amazon-bling/`) — vincula no Bling as variações de um anúncio novo da Amazon (código = SKU, pai sem vínculo)
- Skill `criar-landing-page` (`.agents/skills/criar-landing-page/`) — landing pages do site como bloco de HTML para colar na Bagy (oferta, "monte seu kit"): lê produto/estoque pelo navegador (`scripts/ler_produto.js`), prepara e confere o bloco (`scripts/preparar_bloco.py`), testa no site e no carrinho de teste

## Arquivos de trabalho das skills
- `cadastros/<data>_<SKU>/` — entrada, descrição, plano e corpo enviado ao Bling de cada produto novo (`criar-produto`) e de cada kit (`criar-kit-bling`, pasta `<data>_<base>-kit<N>`). Até 11/11/2026 eram `produtos/` e `kits-bling/`; o log antigo cita esses nomes
- `combos/<data>_<nome>/` — fotos de entrada e de saída de cada kit montado (`criar-combos`); as fotos de referência de layout ficam em `.agents/skills/criar-combos/referencia/`

## Integrações (MCP)
Detalhes, quem precisa e como conectar em cada ferramenta: `integracoes.md`.
- **Emori** — análises e ações nos marketplaces (ML, Shopee, TikTok, Amazon)
- **Bling** (ERP) — produtos, variações, kits (composição), estoque, pedidos, NF-e. Não publica nos canais: isso é feito no Bling ou via Emori
- **NFE DAH** — ponte marketplaces ↔ Bling: vínculos produto↔loja e anúncios
- **API de produção (Admin Emori)** — onde está cada folha/peça (corte, costura, oficinas) e fila de corte; chave no `.env`, guia `guias/api-producao-emori.md`
- **Clent** — CRM do site (Bagy): segmentos de clientes, campanhas e modelos de WhatsApp, carrinho abandonado, Pix pendente, Laura (atendente IA)
