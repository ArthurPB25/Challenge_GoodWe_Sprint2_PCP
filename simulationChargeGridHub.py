import time
import json
import random
from datetime import datetime, time as d_time 


def rodar_totem_chargegrid():
    #CAPTURA DO HORÁRIO REAL DO COMPUTADOR
    agora = datetime.now()
    horario_atual = agora.strftime("%H:%M:%S")
    data_atual = agora.strftime("%d/%m/2026")

    hora_objeto = agora.time()
    limite_manha = d_time(10, 0)  # 10:00 da manhã
    limite_tarde = d_time(17, 30)  # 17:30 da tarde

    # Parâmetros de Custo e Venda Padrão
    custo_base_energia_kwh = 0.80  # O quanto o dono paga para a distribuidora
    preco_venda_padrao_kwh = 1.20  # VALOR PADRÃO de venda comercial do kWh

    
    # Se a hora atual for ANTES das 10:00 OU DEPOIS das 17:30 -> Horário de Pico
    if hora_objeto < limite_manha or hora_objeto > limite_tarde:
        horario_pico = True
        preco_venda_kwh_final = preco_venda_padrao_kwh * 1.50  # Acréscimo de +50% no pico
    else:
        horario_pico = False
        preco_venda_kwh_final = preco_venda_padrao_kwh  # Mantém o valor padrão

    print("=" * 65)
    print("⚡       BEM-VINDO AO TÓTEM COMERCIAL CHARGEGRID HUB       ⚡")
    print("   Infraestrutura de Recarga Inteligente para o HCA G2   ")
    print("=" * 65)
    print(f"🕒 Relógio do Tótem: {data_atual} às {horario_atual}")
    print(
        f"📊 Status Atual da Rede: {'⚠️ HORÁRIO DE PICO (Tarifa Reduzida de Carga)' if horario_pico else '✅ HORÁRIO FORA DE PICO (Tarifa Padrão)'}")
    print("=" * 65)

    # O cliente escolhe o carregador
    print("\n[DISPONIBILIDADE DO ELETROPOSTO COMERCIAL]")
    print("➡️ Carregador [01] - DISPONÍVEL (Vaga A1)")
    print("➡️ Carregador [02] - DISPONÍVEL (Vaga A2)")

    while True:
        vaga_escolhida = input("\n👉 Digite o número do carregador que deseja utilizar (01 ou 02): ").strip()
        if vaga_escolhida in ["01", "02"]:
            break
        print("❌ Opção inválida. Escolha um carregador ativo no Tótem.")

    print(f"\n[SISTEMA]: Carregador {vaga_escolhida} selecionado com sucesso.")
    print("🔌 Por favor, conecte o cabo no seu veículo elétrico...")
    time.sleep(1.5)
    print("✅ Conector acoplado. Identificando parâmetros elétricos via Modbus...")
    time.sleep(1.0)

   #Animação da bateria carregando
    print("\n" + "=" * 40)
    print(f"🔋 INICIANDO RECARGA NO CARREGADOR {vaga_escolhida}")
    print("=" * 40)

    for porcentagem in range(0, 101, 10):
        blocos = porcentagem // 10
        barra = "❚" * blocos + " " * (10 - blocos)
        print(f"\r⚡ Processando Recarga: [{barra}] {porcentagem}%", end="", flush=True)
        time.sleep(0.4)  # Velocidade da animação para o vídeo

    print("\n\n✅ [SISTEMA]: Recarga concluída com sucesso!")
    print("📥 Gerando comprovantes digitais... Por favor, aguarde.")
    time.sleep(1.5)

    # Geração dos dados da sessão (Simulados de forma coerente)
    tempo_carregamento_minutos = random.randint(35, 55)
    kwh_consumidos = round(random.uniform(15.0, 22.5), 2)
    valor_total_cliente = round(kwh_consumidos * preco_venda_kwh_final, 2)

    # ==============================================================================
    # COMPROVANTE DO CLIENTE (Nota Informativa de Uso)
    # ==============================================================================
    print("\n" + "—" * 25 + " RECEBIMENTO DO CLIENTE " + "—" * 26)
    print(f" CHARGEGRID HUB - EXTRATO DE SESSÃO DE RECARGA")
    print(f" Data: {data_atual}    |   Horário de Término: {horario_atual}")
    print(f" Equipamento Utilizado: GoodWe HCA G2 - Posto {vaga_escolhida}")
    print(f" Tempo Total de Conexão: {tempo_carregamento_minutos} minutos")
    print(f" Energia Total Entregue: {kwh_consumidos} kWh")
    print(f" VALOR TOTAL A PAGAR: R$ {valor_total_cliente:.2f}")

    pix_copia_cola = f"00020101021126580014br.gov.bcb.pix0136chargegrid-hub6304{int(valor_total_cliente * 100):04d}"
    print(f" Link Pix para Pagamento no Ecrã:\n ➡️ {pix_copia_cola}")
    print("—" * 75)

    time.sleep(2.0)

    # ==============================================================================
    # RELATÓRIO DO DONO DO ESTABELECIMENTO (Visão Comercial)
    # ==============================================================================
    custo_energia_dono = round(kwh_consumidos * custo_base_energia_kwh, 2)
    faturamento_bruto_energia = valor_total_cliente
    lucro_na_venda_energia = round(faturamento_bruto_energia - custo_energia_dono, 2)

    # Ganhos extras sob taxas de transação do gateway (2%)
    taxa_transacao_gateway = round(valor_total_cliente * 0.02, 2)
    lucro_total_comercial = round(lucro_na_venda_energia + taxa_transacao_gateway, 2)

    print("\n" + "★" * 23 + " RELATÓRIO OPERACIONAL (DONO) " + "★" * 22)
    print(" CHARGEGRID CLOUD MANAGEMENT - AUDITORIA DE ATIVOS")
    print(f" Status do Carregador {vaga_escolhida}: Finalizado / Pronto para Próximo Uso")
    print(f" Horário de Registro da Transação: {horario_atual}")
    print(
        f" Situação do Smart Pricing: {'⚠️ APLICADO (Horário de Pico)' if horario_pico else '✅ NORMAL (Fora de Pico)'}")
    print(f" 💵 Preço Padrão Comercial estabelecido: R$ {preco_venda_padrao_kwh:.2f} / kWh")
    print(f" 📈 Preço Final Efetivo Aplicado:        R$ {preco_venda_kwh_final:.2f} / kWh")
    print(f" Consumo Registrado no Hardware (Modbus): {kwh_consumidos} kWh")
    print(f" 🖥️ Custo de Atacado da Energia (Concessionária): R$ {custo_energia_dono:.2f}")
    print(f" 📈 Faturamento Bruto Recebido: R$ {faturamento_bruto_energia:.2f}")
    print("-" * 75)
    print(f" 💰 Lucro Direto sobre a Energia Comercializada: R$ {lucro_na_venda_energia:.2f}")
    print(f" 💳 Receita Adicional do Gateway (Taxa de Uso de API): R$ {taxa_transacao_gateway:.2f}")
    print(f" 🚀 LUCRO LÍQUIDO CONSOLIDADO DA SESSÃO: R$ {lucro_total_comercial:.2f}")
    print("★" * 75)


if __name__ == "__main__":
    rodar_totem_chargegrid()
