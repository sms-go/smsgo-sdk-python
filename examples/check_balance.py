"""Consulta o saldo, o catálogo de tipos de SMS e a config de recarga automática.

    SMSGO_KEY=suachave python examples/check_balance.py
"""

import os

from smsgo import SMSGo

smsgo = SMSGo(api_key=os.environ["SMSGO_KEY"])

balance = smsgo.get_balance()
print(f"Saldo: {balance.balance:.0f} {balance.currency}")  # ex.: 1500 credits
print(f"Conta: {balance.company.get('name')}")

print("\nTipos de SMS disponíveis (use o id em sms_type_id):")
for t in smsgo.get_sms_types():
    price = t.sale if t.sale is not None else t.price
    # price é referência legada em BRL; a cobrança é 1 crédito por segmento.
    print(f"  [{t.id}] {t.name} — referência R$ {price:.4f}")

cfg = smsgo.get_auto_recharge()
print(f"\nRecarga automática: {'ligada' if cfg.enabled else 'desligada'} "
      f"(limiar {cfg.threshold:.0f} créditos, {cfg.plan_quantity} créditos/recarga)")
