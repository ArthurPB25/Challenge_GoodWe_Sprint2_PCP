# ⚡ ChargeGrid Hub — Infraestrutura de Recarga Inteligente (Sprint 2)

> **Challenge GoodWe & FIAP — Curso de Ciência da Computação (2026)**
> Trabalho acadêmico integrado focado em inovação tecnológica e engenharia de software para a infraestrutura de recarga comercial de veículos elétricos.

⚠️ **NOTA IMPORTANTE:** Os códigos e módulos contidos neste repositório compõem uma **SIMULAÇÃO EM SOFTWARE (Prova de Conceito)**. O sistema emula o comportamento lógico, matemático e transacional de um tótem físico, servindo como validação de regras de negócio antes do acoplamento com o hardware real.

---

## 📈 Evolução Arquitetural: Sprint 1 vs. Sprint 2

* **Sprint 1 (Modelagem Teórica):** Diagnóstico acadêmico das limitações de fábrica do carregador residencial **GoodWe HCA G2** (como a falta de interface transacional e barramento OCPP nativo) e desenho conceitual da proposta de negócio.
* **Sprint 2 (Prova de Conceito & Simulação):** Desenvolvimento do núcleo lógico de **simulação interpretada** (`main.py`). O projeto sai do papel para construir um motor em Python que reproduz em ambiente simulado de console a jornada do motorista, a validação de restrições de tempo real através do relógio local e a automação de relatórios financeiros segmentados.

---

## 🧩 Status de Implementação dos Pilares Técnicos (Foco na Simulação)

Em conformidade com os objetivos específicos da Sprint, o ambiente simulado demonstra de forma prática as regras de negócio e os pilares de engenharia que o software já consegue atender e validar nesta fase:

### 1. Tarifação Dinâmica e Mecanismos de Pagamento (Totalmente Funcional na Simulação)
Este é o pilar mais maduro da presente entrega, onde a lógica matemática foi totalmente codificada e simulada:
* **Smart Pricing por Janela Temporal Simulada:** O algoritmo consome dados do relógio interno do computador em tempo real. Se a simulação for iniciada em horários de alta saturação da rede elétrica, o sistema aplica uma taxa de correção automática.
* **Emissão Segmentada de Interfaces (UX Simulada):** * **Interface do Cliente:** Geração automatizada do extrato de simulação com tempo corrido, kWh consumidos e a string do **Pix Dinâmico Copia e Cola** calculada metricamente pelo consumo simulado.
  * **Interface do Proprietário:** Relatório analítico de auditoria exibindo o preço de atacado simulado da concessionária, o faturamento bruto, as taxas retidas por gateways de pagamento (2%) e o **Lucro Líquido Real** consolidado da operação fictícia.

### 2. Gerenciamento Inteligente de Demanda (Demonstração Lógica Simulada)
* **Status atual:** Implementado a nível de software descritivo e gatilho temporal.
* **Como funciona na Simulação:** Ao identificar o horário de pico através do relógio do sistema, o software aciona um estado de alerta na tela da console. Esta lógica simula o gatilho (*trigger*) estruturado que, nas próximas sprints, enviará os pacotes de comando reais para limitar a corrente máxima de saída do carregador.

### 3. Interoperabilidade Industrial e Inteligência Artificial (Mapeados no Backlog)
* **Alinhamento de Escopo:** Para manter a integridade científica da Prova de Conceito, as integrações físicas de protocolos de hardware (**Modbus RS-485** para **OCPP 1.6J/2.0.1**) e o motor de linguagem natural (**ChargeGrid Assistant**) estão presentes de forma **simulada por meio de estruturas de dados preparatórias**.
* O script `main.py` gera dicionários de dados e logs em formato JSON que simulam o input limpo que alimentará o pipeline de IA e as requisições de rede reais nas próximas fases.

---

## 🛠️ Fluxo Lógico do Ambiente Simulado (`main.py`)

O pipeline síncrono executado pelo script replica o seguinte ecossistema comercial em modo de simulação:

```text
       [ Cliente chega ao Tótem Físico (Simulado via Console) ]
                                   │
                                   ▼
    [ Consulta Disponibilidade Modbus ] ──► Varredura simulada de Vagas (01 e 02)
                                   │
                                   ▼
 [ Algoritmo Smart Pricing aciona Relógio ] ──► Valida Hora Real do Sistema Operacional
                                   │
                                   ▼
    [ Processamento de Carga via Console ] ──► Renderização de Animação de Bateria (0-100%)
                                   │
                                   ▼
 ┌─────────────────────────────────┴─────────────────────────────────────────┐
 │                                                                           │
 ▼                                                                           ▼
[ Interface de Saída: Cliente Simulada ]    [ Interface de Saída: Dono/Cloud Simulada ]
- Extrato de Sessão Transparente            - Auditoria Completa de Ativos
- Energia Total Entregue (kWh)              - Detalhe de Tarifa (Padrão vs Pico)
- Valor Monetário Consolidado               - Custo de Atacado vs. Faturamento
- String Pix Dinâmico Gerada                - Lucro Líquido com Taxa de Gateway (2%)# ⚡ ChargeGrid Hub — Infraestrutura de Recarga Inteligente (Sprint 2)

> **Challenge GoodWe & FIAP — Curso de Ciência da Computação (2026)**
> Trabalho acadêmico integrado focado em inovação tecnológica e engenharia de software para a infraestrutura de recarga comercial de veículos elétricos.

⚠️ **NOTA IMPORTANTE:** Os códigos e módulos contidos neste repositório compõem uma **SIMULAÇÃO EM SOFTWARE (Prova de Conceito)**. O sistema emula o comportamento lógico, matemático e transacional de um tótem físico, servindo como validação de regras de negócio antes do acoplamento com o hardware real.

---

## 📈 Evolução Arquitetural: Sprint 1 vs. Sprint 2

* **Sprint 1 (Modelagem Teórica):** Diagnóstico acadêmico das limitações de fábrica do carregador residencial **GoodWe HCA G2** (como a falta de interface transacional e barramento OCPP nativo) e desenho conceitual da proposta de negócio.
* **Sprint 2 (Prova de Conceito & Simulação):** Desenvolvimento do núcleo lógico de **simulação interpretada** (`main.py`). O projeto sai do papel para construir um motor em Python que reproduz em ambiente simulado de console a jornada do motorista, a validação de restrições de tempo real através do relógio local e a automação de relatórios financeiros segmentados.

---

## 🧩 Status de Implementação dos Pilares Técnicos (Foco na Simulação)

Em conformidade com os objetivos específicos da Sprint, o ambiente simulado demonstra de forma prática as regras de negócio e os pilares de engenharia que o software já consegue atender e validar nesta fase:

### 1. Tarifação Dinâmica e Mecanismos de Pagamento (Totalmente Funcional na Simulação)
Este é o pilar mais maduro da presente entrega, onde a lógica matemática foi totalmente codificada e simulada:
* **Smart Pricing por Janela Temporal Simulada:** O algoritmo consome dados do relógio interno do computador em tempo real. Se a simulação for iniciada em horários de alta saturação da rede elétrica, o sistema aplica uma taxa de correção automática.
* **Emissão Segmentada de Interfaces (UX Simulada):** * **Interface do Cliente:** Geração automatizada do extrato de simulação com tempo corrido, kWh consumidos e a string do **Pix Dinâmico Copia e Cola** calculada metricamente pelo consumo simulado.
  * **Interface do Proprietário:** Relatório analítico de auditoria exibindo o preço de atacado simulado da concessionária, o faturamento bruto, as taxas retidas por gateways de pagamento (2%) e o **Lucro Líquido Real** consolidado da operação fictícia.

### 2. Gerenciamento Inteligente de Demanda (Demonstração Lógica Simulada)
* **Status atual:** Implementado a nível de software descritivo e gatilho temporal.
* **Como funciona na Simulação:** Ao identificar o horário de pico através do relógio do sistema, o software aciona um estado de alerta na tela da console. Esta lógica simula o gatilho (*trigger*) estruturado que, nas próximas sprints, enviará os pacotes de comando reais para limitar a corrente máxima de saída do carregador.

### 3. Interoperabilidade Industrial e Inteligência Artificial (Mapeados no Backlog)
* **Alinhamento de Escopo:** Para manter a integridade científica da Prova de Conceito, as integrações físicas de protocolos de hardware (**Modbus RS-485** para **OCPP 1.6J/2.0.1**) e o motor de linguagem natural (**ChargeGrid Assistant**) estão presentes de forma **simulada por meio de estruturas de dados preparatórias**.
* O script `main.py` gera dicionários de dados e logs em formato JSON que simulam o input limpo que alimentará o pipeline de IA e as requisições de rede reais nas próximas fases.

---

## 🛠️ Fluxo Lógico do Ambiente Simulado (`main.py`)

O pipeline síncrono executado pelo script replica o seguinte ecossistema comercial em modo de simulação:

```text
       [ Cliente chega ao Tótem Físico (Simulado via Console) ]
                                   │
                                   ▼
    [ Consulta Disponibilidade Modbus ] ──► Varredura simulada de Vagas (01 e 02)
                                   │
                                   ▼
 [ Algoritmo Smart Pricing aciona Relógio ] ──► Valida Hora Real do Sistema Operacional
                                   │
                                   ▼
    [ Processamento de Carga via Console ] ──► Renderização de Animação de Bateria (0-100%)
                                   │
                                   ▼
 ┌─────────────────────────────────┴─────────────────────────────────────────┐
 │                                                                           │
 ▼                                                                           ▼
[ Interface de Saída: Cliente Simulada ]    [ Interface de Saída: Dono/Cloud Simulada ]
- Extrato de Sessão Transparente            - Auditoria Completa de Ativos
- Energia Total Entregue (kWh)              - Detalhe de Tarifa (Padrão vs Pico)
- Valor Monetário Consolidado               - Custo de Atacado vs. Faturamento
- String Pix Dinâmico Gerada                - Lucro Líquido com Taxa de Gateway (2%)
