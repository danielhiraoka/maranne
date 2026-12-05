# Sistema 360 — Modelo Virtual + Virtual Try-On + Vídeo para Tráfego Pago

**Data:** 2026-12-04 · **Solicitante:** `daniel` · **Fontes:** diagnóstico de hardware local + pesquisa técnica + segunda opinião via Claude Code CLI (`v2.1.337`)

---

## 1. Contexto e Objetivo

- **Negócio:** Maranne (confecção de roupas femininas e pijamas; vendas no site Bagy e marketplaces; foco desta frente em criativos para tráfego pago — Meta, TikTok, Reels).
- **Objetivo 360:** partir da modelo virtual já existente no **Google Flow** → vestir peças reais da Maranne (**Virtual Try-On**) → gerar vídeos curtos com a mesma modelo mantendo consistência de rosto, caimento e estampa da roupa → adicionar voz em PT-BR local (via **MimikaStudio** + **Qwen3-TTS 1.7B MLX** instalado em 04/12/2026) e edição final.
- **Referência de qualidade desejada:** nível **Kling 3.0**.
- **Stack pesquisada inicialmente:** `ComfyUI` + `ComfyUI-Manager` + `FASHN VTON v1.5` + `Phantom-Wan / Wan 2.2`.

---

## 2. Hardware Real do Mac (coletado em 2026-12-04)

| Componente | Especificação Real |
|---|---|
| **Máquina** | MacBook Pro (`Mac16,8` — `MX2H3LL/A`) |
| **Chip / CPU** | Apple M4 Pro — 12 núcleos (8 Performance + 4 Efficiency) |
| **GPU** | 16 núcleos Apple Silicon (Metal 4 / MPS — sem CUDA) |
| **Memória Unificada (RAM)** | 24 GB (~65% livre em idle; ~16–18 GB aproveitáveis na prática pela GPU) |
| **Armazenamento SSD interno** | 460 GiB totais, **30 GiB disponíveis livres** (sem disco externo conectado) |

---

## 3. Viabilidade Local da Stack Pesquisada neste Mac

| Componente | Roda no Mac? | Diagnóstico Técnico |
|---|---|---|
| **ComfyUI + ComfyUI-Manager** | ✅ Sim | Roda em MPS (~5–8 GB com Python/PyTorch). Excelente como **painel/orquestrador** usando nós de API externa. |
| **FASHN VTON v1.5** (open-source) | ✅ Sim (para testes) | ~1B parâmetros (~2 GB de pesos). Cabe nos 24 GB e roda em MPS (segundos a ~1 min por imagem). Pontos de atenção: pré-processadores ONNX/DWPose (CPU/CoreML no Mac) e ocasionais incompatibilidades de `fp16` no MPS. |
| **Wan 2.2 TI2V 5B** | ⚠️ Roda, mas não compensa | Cabe na memória, porém gera muito devagar em MPS (dezenas de minutos por clipe de 5s em 720p) e entrega qualidade bem abaixo do Kling 3.0. |
| **Wan 2.2 14B / Phantom-Wan 14B / Wan 2.2 Animate** | ❌ Inviável na prática | Ver os 4 gargalos abaixo. |

### Os 4 gargalos para vídeo open-source 14B neste Mac
1. **Disco (30 GiB livres):** o Wan 2.2 14B usa arquitetura dupla (high/low noise) que soma ~28 GB em `fp8` + ~7 GB do codificador de texto (`UMT5-XXL`); mesmo quantizado em `GGUF Q4` ocupa ~25 GB. Com 30 GiB livres, não sobra espaço para ComfyUI, vídeos gerados e swap do macOS.
2. **RAM Unificada (24 GB):** os 24 GB são compartilhados entre macOS, ComfyUI e GPU (~16–18 GB úteis). O formato `fp8` não tem suporte direto em MPS, forçando o uso de `GGUF` (mais lento e com leve perda de qualidade).
3. **Velocidade em MPS:** a GPU do M4 Pro é ~6–10× mais lenta que uma RTX 4090 em difusão de vídeo e não conta com aceleradores CUDA como `FlashAttention` / `SageAttention`. Um clipe de 5s em 480p (mesmo com LoRA de 4 passos) tende a levar de **15–30 min a 1h+**, com risco de travamento/swap — inviável para tráfego pago onde se testam 10–30 variações por criativo aprovado.
4. **Ecossistema CUDA:** nós essenciais (`WanVideoWrapper`) e pré-processadores do `Animate` (pose, rosto, SAM2) são projetados para CUDA e costumam falhar no macOS.

> **Conclusão de hardware:** o Mac funciona muito bem para **orquestrar o fluxo (ComfyUI via APIs)**, **testar try-on de imagem** e **gerar voz PT-BR local no MimikaStudio**. Para vídeo, o processamento deve rodar fora (API ou GPU NVIDIA alugada).

---

## 4. Qualidade Esperada: Wan 2.2 / Phantom-Wan vs. Kling 3.0

| Critério | Wan 2.2 14B I2V / Phantom (open-source) | Kling 3.0 (e Veo 3.1 no mesmo patamar) |
|---|---|---|
| **Fidelidade da estampa** | Estampas miúdas (poá, xadrez, florzinha, detalhes) tendem a "derreter" em movimento. No **Phantom** é pior porque ele recria a peça a partir de referências soltas. | Melhor, desde que parta de uma **foto principal aprovada**. Ainda pode distorcer em giros rápidos, dobras fortes ou mãos cobrindo o tecido. |
| **Rosto da modelo** | Bom em I2V curto; oscila mais em clipes longos ou quando o rosto fica pequeno no quadro. | Muito bom em I2V e com ficha de referência da personagem. |
| **Movimento natural** | Bom no 14B (720p nativo), com mais artefatos em mãos, pés e caimento. | Claramente superior em física de tecido, passos, mãos e expressões. |
| **Custo por tentativa** | Centavos em GPU alugada, mas taxa de aproveitamento menor e alto custo de horas técnicas (setup/manutenção). | ~US$ 0,50–1,50 por clipe de 5s (~US$ 2–4 por criativo aprovado considerando ~1 aproveitado a cada 3 tentativas). |

### Riscos específicos para moda e pijamas
- **O gargalo não é o vídeo, é a foto principal:** nenhum modelo de vídeo faz try-on confiável diretamente. A fidelidade da roupa precisa ser garantida **antes**, na imagem estática.
- **Estampas pequenas/repetitivas:** pior caso de distorção em vídeo IA.
- **Conjuntos de 2 peças (blusa + calça/short):** costumam exigir **duas passadas de try-on** (parte de cima e parte de baixo separadas).
- **Tecidos brilhantes (cetim/seda):** o brilho pode alterar tonalidade percebida sob movimento e iluminação sintética.
- **Impacto comercial:** divergência entre a peça mostrada no anúncio e a peça real entregue aumenta devoluções e reclamações no pós-venda.

---

## 5. Arquitetura 360 Recomendada (Híbrida)

```text
[1] Ficha fixa da modelo   →  [2] Try-on (imagem)         →  [3] Conferência humana  →  [4] Foto → Vídeo (9:16, 5s)   →  [5] Voz + Edição
    6–10 fotos base do            FASHN API (~US$ 0,05–0,10)     cor, estampa, gola,        Kling 3.0 (API / fal.ai)         MimikaStudio (Qwen3 PT-BR
    Google Flow (frente,          vs. Nano Banana Pro            comprimento vs. peça       + Veo 3.1 (Google Flow)          local, sem custo/áudio)
    3/4, perfil, corpo)           + retoques Flux Kontext        real antes de animar                                        + CapCut / legenda / CTA
```

### Detalhamento das 5 etapas
1. **Ficha da modelo (Google Flow):** gerar e fixar de **6 a 10 imagens canônicas** da modelo (rosto frente, 3/4, perfil, corpo inteiro, fundo neutro) para usar sempre como referência.
2. **Try-on em imagem (comparar 2 caminhos):**
   - **FASHN API** (versão comercial, costuma ser mais recente que a v1.5 aberta e mais fiel em textura/estampa; ~US$ 0,05–0,10/imagem).
   - **Nano Banana Pro** (acessível no ecossistema Google; melhor para compor cenário e múltiplas referências, mas às vezes reinterpreta estampas pequenas).
   - **Flux Kontext / Qwen-Image-Edit:** usar apenas para correções pontuais na foto já vestida (gola, barra, tom de cor).
   - **Insumo crítico:** foto real da peça bem iluminada e com a estampa nítida.
3. **Conferência humana obrigatória:** antes de gastar geração de vídeo, conferir a foto principal contra a peça física (cor, estampa, decote/gola, comprimento). Nada vai para vídeo sem aprovação.
4. **Foto → Vídeo (9:16, 5 segundos):**
   - Usar **Kling 3.0** (via API oficial ou `fal.ai`) como motor principal e **Veo 3.1 no Google Flow** como alternativa dentro da assinatura já existente.
   - Preferir movimentos simples e naturais (meia-volta, 2 passos, ajeitar cabelo, sentar na cama para pijamas); evitar giros de 360° completos ou mãos mexendo diretamente na estampa.
   - **Papel do ComfyUI no Mac:** pode ser instalado como orquestrador visual usando nós de API para disparar FASHN/Flux/Kling/Veo sem pesar na RAM/SSD locais.
5. **Voz PT-BR e finalização:**
   - **MimikaStudio (`v2026.04.1`) + Qwen3-TTS 1.7B MLX** já instalado localmente em `/Applications/MimikaStudio.app` (modelos `1.7B-Base` para clonagem de voz PT-BR e `1.7B-CustomVoice`) para narrações/UGC sem custo por geração.
   - Edição final com ganchos, legendas e oferta no CapCut.

### Quando considerar GPU NVIDIA alugada (RunPod / Vast — RTX 4090 / 5090 / L40S, ~US$ 0,40–2,50/h)?
- **Caso 1:** usar **Wan 2.2 Animate** especificamente para transferir o movimento exato de um vídeo viral/referência (dancinha ou gesto) para a modelo virtual.
- **Caso 2:** escala alta (centenas de criativos aprovados por mês) em que o custo da API ultrapasse o custo de aluguel + tempo técnico de manutenção.

---

## 6. Conta Rápida e Plano de Piloto (10 SKUs)

### Estimativa financeira inicial (via API)
- Considerando ~1 clipe aproveitável a cada 3 tentativas no Kling 3.0: **~US$ 2–4 por criativo aprovado**.
- **100 criativos/mês:** ~US$ 200–400/mês, sem manutenção de infraestrutura nem gasto de tempo configurando CUDA/ComfyUI pesado.

### Piloto controlado (próximo passo sugerido)
Selecionar **10 SKUs da Maranne**:
- **5 peças lisas** (ex.: regatas, blusas básicas, conjuntos lisos)
- **5 peças com estampa difícil / conjuntos** (ex.: poá, estampa miúda, conjunto 2 peças, tecido acetinado)

Medir para cada grupo:
1. Taxa de aprovação na **foto principal** (`FASHN API` vs. `Nano Banana Pro`)
2. Taxa de aprovação no **vídeo** (`Kling 3.0` vs. `Veo 3.1` no Flow)
3. **Custo real (US$)** e **tempo operacional** por criativo aprovado

### Checklist de pesquisa em aberto
- [ ] Conferir planos/preços atuais e limites da **FASHN API**, **Kling 3.0** (`fal.ai` / API direta) e cota disponível do **Veo 3.1** no Google Flow.
- [ ] Testar o fluxo de **2 passadas** em conjuntos de 2 peças (blusa + short/calça).
- [ ] Definir se vale usar um **SSD externo** caso queira experimentar ComfyUI local + FASHN VTON v1.5 sem comprometer os 30–48 GiB livres atuais do Mac.
- [ ] Separar 6–10 imagens base da modelo do Google Flow + 1 áudio limpo em PT-BR (1–3 min no tom de anúncio; trecho de 5–15s para Qwen3) para o teste cego de voz.
- [ ] **Teste cego de voz em PT-BR:** gerar os mesmos 3 trechos (gancho 3s, preço, CTA) no **Qwen3-TTS 1.7B local**, **ElevenLabs v3** e **MiniMax Speech-02 HD / Fish Audio**, escolher às cegas com a equipe e testar A/B no Meta Ads (retenção 3s, ThruPlay, CTR e CPA).

---

## 7. Análise de Clonagem de Voz: Qwen3-TTS Local × APIs Pagas (via Claude CLI)

### 7.1 Qualidade em PT-BR para tráfego pago
O **Qwen3-TTS 1.7B local** (~9s de áudio em ~10,8s no M4 Pro — gargalo não é velocidade, é qualidade) serve bem para **rascunho e narração calma**, mas **perde para as APIs comerciais justamente nos primeiros 3 segundos (gancho de venda, energia e sotaque 100% brasileiro)**.

| Opção | PT-BR com energia de venda | Mesma voz entre criativos | Clona voz | Observação prática |
|---|---|---|---|---|
| **ElevenLabs v3** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Sim | Referência em expressividade e PT-BR (aceita tags como `[excited]`, `[laughs]`). Gerar 3–5 takes do gancho. |
| **ElevenLabs Multilingual v2** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Sim | Mais estável/previsível; ótima para o corpo do anúncio. |
| **MiniMax Speech-02 HD** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Sim | Principal concorrente da ElevenLabs em naturalidade, com custo bem menor. |
| **Fish Audio** | ⭐⭐⭐½ | ⭐⭐⭐⭐ | Sim | Custo baixíssimo, bom PT-BR, um pouco menos "vendedor". |
| **Qwen3-TTS 1.7B local (clone)** | ⭐⭐½–⭐⭐⭐ | ⭐⭐⭐ | Sim | Peca em energia comercial e consistência. |
| **Cartesia Sonic** | ⭐⭐⭐ | ⭐⭐⭐⭐ | Sim | Focada em latência real-time; sem vantagem para anúncios. |
| **OpenAI TTS** | ⭐⭐ | ⭐⭐⭐⭐⭐ | **Não** | Sotaque estrangeiro em PT e não clona voz própria. |
| **Áudio nativo Kling 3.0 / Veo 3.1** | ⭐⭐⭐ | ⭐ | Não (na prática) | Lip-sync nativo bom para UGC descartável, mas a voz muda a cada vídeo e erra preços exatos. |

**Limitações típicas do Qwen3-TTS 1.7B em PT-BR:**
- **Sotaque:** português tem menos dados no treino base que inglês/chinês; ocasionalmente escapa entonação estrangeira ou puxa para **PT-PT** (nasais e "s" chiado).
- **Sem controle de estilo na clonagem:** o modelo `Base` (que clona) copia apenas o tom do áudio de referência — não aceita `instruct` ("fale mais animada"), recurso restrito ao `CustomVoice` (que não clona).
- **Números, siglas e termos de moda:** erra com mais frequência em `"R$ 109,90"`, `"GG"`, `"kit"`, `"look"`, `"Black Friday"`.
- **Instabilidade entre takes:** repetições ocasionais, respirações estranhas ou final cortado.

### 7.2 Custo-benefício mensal (50 a 150 criativos curtos/mês)
Considerando ~15 caracteres/seg em PT-BR (30s ≈ 450 caracteres) e 3 tentativas por criativo:
- **50 criativos × 15s:** ~38 min gerados (~35 mil caracteres) → **ElevenLabs Creator** (~US$ 22/mês, ~100k chars), **MiniMax** (~US$ 5–20), **Fish Audio** (< US$ 5–11).
- **150 criativos × 30s:** ~225 min gerados (~200 mil caracteres) → **ElevenLabs Pro** (~US$ 99/mês, 500k chars).
- **Conclusão:** para tráfego pago com verba de mídia, a API paga compensa amplamente — se uma voz inferior derrubar a retenção de 3s, o aumento no CPA custa muito mais que a assinatura.

### 7.3 Decisão local tomada no Mac (04/12) e papel do MimikaStudio
- **Removido:** `Qwen3-TTS-12Hz-1.7B-CustomVoice` (não clona, só tem vozes prontas em inglês/chinês/japonês/coreano), liberando espaço no SSD (`48 GiB` livres após remoção).
- **Mantido para testes/rascunho:** apenas `Qwen3-TTS-12Hz-1.7B-Base` (~4,3 GB). Se não vencer nenhum teste cego em 30 dias e não for usado para rascunho/privacidade, avaliar remoção.
- **Quando o MimikaStudio local vale a pena:**
  1. **Rascunho de roteiro/ritmo** (medir duração e testar 10 variações de gancho antes de gastar créditos na API de voz e no Kling/Veo).
  2. **Privacidade** (se uma sócia não quiser enviar a própria voz para nuvem externa).
  3. **Conteúdo orgânico / site / tutoriais** (sem verba de mídia).
  4. **Plano B** caso uma API mude preço ou fique indisponível.

### 7.4 Processo recomendado para a voz no sistema 360
1. **Definir 1 voz oficial da marca:** sócia/dona (com autorização por escrito — voz é dado pessoal pela LGPD), locutora contratada (com cessão para IA) ou voz criada do zero (*Voice Design* da ElevenLabs). Usar sempre essa voz via TTS, nunca o áudio nativo aleatório do gerador de vídeo.
2. **Gravar referência já no tom de anúncio:** 1 a 3 minutos limpos, sem música, lendo roteiros de venda com energia.
3. **Regras de escrita do roteiro para TTS:** preços por extenso (`"cento e nove e noventa"`), tamanhos soletrados (`"pê, eme, gê"`), `"Maranne"` escrito foneticamente, frases curtas com vírgulas e reticências para pausas.
4. **Fluxo de produção:** roteiro → rascunho de ritmo no Qwen local → geração final na **ElevenLabs v3** ou **MiniMax** (3–5 takes do gancho + 1–2 do corpo) → vídeo em **narração por cima das cenas do produto** (padrão mais seguro para pijama) ou **lip-sync** em cima do áudio pronto quando a modelo falar para a câmera.
5. **Documentar configuração e compliance:** registrar ID da voz, ajustes (estabilidade/similaridade/estilo) e dicionário de pronúncia na wiki; aplicar rótulo de conteúdo gerado por IA quando realista (TikTok/Meta) e **não usar modelo virtual dando "depoimento de cliente"** (risco CDC/CONAR).
