# contact/views.py
from django.shortcuts import render

def index(request):
    contexto = {}
    if request.method == 'POST':
        try:
            # Captura de dados com tratamento de vírgula
            v_vista = float(request.POST.get('valor_a_vista', '0').replace(',', '.'))
            v_total = float(request.POST.get('valor_total', '0').replace(',', '.'))
            n_parcelas = int(request.POST.get('parcelas', '1'))
            selic = float(request.POST.get('selic', '0').replace(',', '.')) / 100
            p_cdi = float(request.POST.get('cdi', '0').replace(',', '.')) / 100

            # Taxas
            taxa_mensal = (1 + ((selic - 0.001) * p_cdi))**(1/12) - 1
            
            tabela_dados = []
            saldo_investido = v_vista
            valor_parcela = v_total / n_parcelas
            lucro_total_rendimento = 0
            
            for i in range(1, n_parcelas + 1):
                rendimento_mes = saldo_investido * taxa_mensal
                lucro_total_rendimento += rendimento_mes
                novo_saldo = saldo_investido + rendimento_mes - valor_parcela
                
                # Se o saldo ficar negativo, paramos a exibição ou travamos em 0
                if saldo_investido < 0:
                    break
                
                tabela_dados.append({
                    'mes': i,
                    'valor_inicial': f"{max(saldo_investido, 0):.2f}",
                    'rendimento': f"{rendimento_mes:.2f}",
                    'valor_parcela': f"{valor_parcela:.2f}",
                    'saldo_final': f"{max(novo_saldo, 0):.2f}"
                })
                
                saldo_investido = novo_saldo

            # Lógica de Decisão
            desconto_a_vista = v_total - v_vista
            # É melhor parcelar se o que você ganhou de juros for MAIOR que o desconto que você perdeu
            melhor_parcelar = lucro_total_rendimento > desconto_a_vista

            contexto = {
                'tabela': tabela_dados,
                'lucro_final': f"{lucro_total_rendimento:.2f}",
                'desconto_perdido': f"{desconto_a_vista:.2f}",
                'melhor_parcelar': melhor_parcelar,
                'v_vista': v_vista
            }
            
        except (ValueError, ZeroDivisionError):
            contexto['erro'] = "Dados inválidos. Verifique os números digitados."

    return render(request, 'contact/index.html', contexto)