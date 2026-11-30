# Fluxo Clent: oferta com cupom 15 dias após a entrega

Decidido em 30/11/2026 (daniel). Status: **modelo aprovado (modelo_id 294); fluxo nº 5 criado desligado em 30/11 17h10.** Pelo MCP não gravaram a reentrada (ficou 0), o prefixo, a janela da oferta e a imagem do cabeçalho: ajustar no painel antes de ligar.

## Ordem
1. Criar o modelo na Meta (número oficial **…4246**, `instancia_id` 9000002) e esperar ficar APPROVED.
2. Criar o fluxo (salvo desligado). O Clent só aceita o passo de WhatsApp com um modelo já aprovado nesse número.
3. Conferir a prévia e ligar.

## Modelo `mcp_oferta_pos_entrega_cupom`
- Categoria MARKETING, cabeçalho IMAGE (exemplo: `https://cdn.dooca.store/117607/products/28-ttdon.jpg`; a Meta só aceita JPEG/PNG, e a URL com recorte da Bagy entrega WebP), rodapé "Maranne"; o botão de descadastro entra automaticamente.
- Texto:

```
Oi, {{1}}! Esperamos que você esteja amando {{2}} 💛

Separamos uma sugestão que combina com a sua compra: *{{3}}* por {{4}}.

E tem um presente só seu: *10% OFF* com o cupom *{{5}}*, válido até {{6}}.

Veja as cores e tamanhos: {{7}}

Qualquer dúvida, é só responder aqui.
```

(A Meta não aceita texto que termina numa variável.)

- Variáveis do fluxo, na ordem: `nome`, `item_comprado`, `oferta_nome`, `oferta_preco`, `cupom`, `validade_cupom`, `oferta_link`. Imagem do cabeçalho: `oferta_imagem`.

## Fluxo "Oferta com cupom 15 dias após a entrega"
- Gatilho: `entregue`. Só pedidos do site (Bagy): o Clent não recebe os pedidos dos marketplaces.
- Número 9000002 (…4246), marketing, sair ao comprar, horário 9h–20h, grupo de controle 10%, reentrada a cada 30 dias.
- Passos:
  1. esperar 15 dias
  2. condição `nao_comprou` (não comprou de novo desde a entrega)
  3. oferta automática (janela de 60 dias, todas as categorias)
  4. cupom de 10%, código sorteado por cliente (prefixo VOLTA), validade de 15 dias
  5. WhatsApp com o modelo acima
- Em aberto: compra mínima do cupom (sem mínimo por enquanto); lembrete 2 dias antes de o cupom vencer (pede um segundo modelo); categorias da oferta (todas, ou tirar pijamas/kits?).
