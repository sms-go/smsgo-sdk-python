# Changelog

Todas as mudanças relevantes deste pacote são documentadas aqui.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/)
e o versionamento segue [SemVer](https://semver.org/lang/pt-BR/).

## [0.6.0] - 2026-12-17

### Adicionado

- `Plan.currency` e `PurchaseResult.currency` (opcional): moeda da conta, `brl`
  ou `usd`. Pacotes e compra são cobrados na moeda da conta, e contas em inglês
  (en-US) compram em dólar.

### Alterado

- Python mínimo passa a ser **3.9** (`requires-python = ">=3.9"`). O 3.8 saiu de
  suporte em out/2024 e não existe mais nos runners do CI; quem está no 3.8
  continua instalando as versões já publicadas.

### Documentação

- Saldo, limiar de recarga automática e limiar de alerta são em **créditos** (1 crédito =
  1 segmento de SMS), não em reais. `SmsTypeItem.price`/`sale` são referência legada em
  reais, não o valor cobrado.

### Compatibilidade

- Fora o Python mínimo, sem quebra: só campos opcionais novos. A versão pula de 0.4.2
  para 0.6.0 para ficar alinhada nos quatro SDKs (Node, Python, Go e PHP).

## [0.4.2] - 2026-12-11

### Corrigido

- Toda requisição agora envia `User-Agent: smsgo-python/<versão>`. Antes ia o
  padrão do urllib (`Python-urllib/3.x`), que proteções de borda como o Browser
  Integrity Check da Cloudflare respondem com 403 (erro 1010) antes de a
  chamada chegar à API.

## [0.4.1] - 2026-11-26

### Documentação

- README: a conta nova recebe **10 SMS grátis** (a oferta mudou; o texto ainda
  dizia "R$ 10 grátis").

## [0.3.0] - 2026-07-01

### Adicionado

- **Paridade total com o SDK Node.js** (`@orynlabs/smsgo`): mesmos métodos,
  mapeamentos de campo, autenticação e superfície de erro.
- SMS: `get_numbers(id, *, status=, page=)` e `get_sms_types()`.
- Conta: `get_balance()`, `get_auto_recharge()`, `set_auto_recharge(...)`,
  `get_webhook()`, `set_webhook(...)`.
- Modo de autenticação: propriedade `mode` (`'live'`/`'test'`/`None`) e
  `resolve_mode()`. Chaves `test_…` selecionam sandbox de forma transparente.
- Namespaces como atributos, compartilhando auth/refresh/erros do cliente:
  `smsgo.contacts.*`, `smsgo.lists.*`, `smsgo.billing.*` (incl. `purchase`
  off-session — **não idempotente**).
- Helper de módulo `verify_webhook_signature(raw_body, signature_header,
  secret)` — HMAC-SHA256 do corpo bruto, comparação em tempo constante
  (`hmac.compare_digest`). Retorna `False` para assinatura ausente/vazia/`None`.
- Dataclasses tipadas para todas as respostas: `Balance`, `SmsTypeItem`,
  `AutoRechargeConfig`, `WebhookConfig`, `Plan`, `Card`, `InvoiceItem`,
  `SendDetail`/`SendSummary`/`SendNumberDetail`/`SendNumberItem`,
  `SendListItem`, `PurchaseResult`, `ContactDetail`, `ListResult`, e o wrapper
  `Paginated`/`PaginationMeta`.
- `SMSGoError.errors` (lista de `FieldError`) preenchido em `validation_error`
  (422); `httpCodeName` agora inclui `503 → payment_unavailable`.
- Exemplos: `check_balance.py`, `buy_credits.py`, `configure_webhook.py`,
  `receive_dlr_webhook.py`.

## [0.1.0] - 2026-06-27

### Adicionado

- Cliente `SMSGo` com autenticação de 2 passos transparente (SMSGo-key → token
  Bearer de 48h, com cache e refresh automático no 401).
- Métodos `send`, `send_bulk`, `list` e `get`.
- `SMSGoError` tipado por `code` estável (`validation_error`,
  `insufficient_balance`, `rate_limited`, etc.).
- Zero dependências de runtime (usa apenas a stdlib `urllib`). Pacote tipado
  (`py.typed`), compatível com Python 3.8+.
