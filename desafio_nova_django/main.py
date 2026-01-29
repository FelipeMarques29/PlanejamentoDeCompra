# # 1. ENTRADAS DE DADOS DO PRODUTO
# valor_a_vista = float(input('Valor à vista (com desconto): R$ '))
# valor_total_parcelado = float(input('Valor total parcelado: R$ '))
# parcelas = int(input('Número de parcelas: '))

# # 2. ENTRADAS DE DADOS DO INVESTIMENTO (SELIC E CDI)
# selic_meta = float(input('Informe a Selic atual (ex: 15%): ').replace('%', '')) / 100
# porcentagem_cdi = float(input('Informe a % do CDB (ex: 120%): ').replace('%', '')) / 100

# # Cálculo do CDI (Selic - 0.10%) e da Taxa do CDB Anual
# cdi = selic_meta - 0.001
# taxa_cdb_ano = cdi * porcentagem_cdi

# # Conversão para Taxa Mensal (Juros Compostos)
# taxa_mensal = (1 + taxa_cdb_ano)**(1/12) - 1

# # 3. LÓGICA DE INVESTIMENTO (Modelo Cartão: Compra hoje, paga em 30 dias)
# valor_parcela = valor_total_parcelado / parcelas
# saldo_investido = valor_a_vista
# lucro_bruto = 0

# for m in range(1, parcelas + 1):
#     rendimento_mes = saldo_investido * taxa_mensal
#     lucro_bruto += rendimento_mes
#     saldo_investido = (saldo_investido + rendimento_mes) - valor_parcela

# # 4. CÁLCULO DO IMPOSTO DE RENDA (Tabela Regressiva baseada nos meses)
# # Dias aproximados (meses * 30)
# dias = parcelas * 30

# if dias <= 180:
#     aliquota_ir = 0.225  # 22.5%
# elif dias <= 360:
#     aliquota_ir = 0.20   # 20%
# elif dias <= 720:
#     aliquota_ir = 0.175  # 17.5%
# else:
#     aliquota_ir = 0.15   # 15%

# imposto_pago = lucro_bruto * aliquota_ir
# saldo_final_liquido = saldo_investido - imposto_pago

# # 5. RESULTADO FINAL
# print("-" * 40)
# print(f"Taxa do seu CDB: {taxa_cdb_ano:.2%} ao ano ({taxa_mensal:.2%} ao mês)")
# print(f"Lucro Bruto no período: R$ {lucro_bruto:.2f}")
# print(f"Imposto de Renda ({aliquota_ir:.1%}): R$ {imposto_pago:.2f}")
# print("-" * 40)

# if saldo_final_liquido > 0:
#     print(f"Veredito: PARCELE!")
#     print(f"Ao final, você terá pago tudo e ainda sobrará R$ {saldo_final_liquido:.2f}")
# else:
#     print(f"Veredito: PAGUE À VISTA!")
#     print(f"O desconto à vista é melhor que o rendimento líquido de R$ {lucro_bruto - imposto_pago:.2f}")