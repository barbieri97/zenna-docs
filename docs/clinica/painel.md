# Painel de indicadores

Na clínica, o **Dashboard** é o painel de indicadores: pacientes, atendimentos, ocupação, desempenho e financeiro, num período à sua escolha.

![Painel da clínica visto pelo proprietário](/img/clinica/proprietario/dashboard.png)

## Usar o painel

1. No menu lateral, clique em **Dashboard**.
2. Escolha o período em **De** e **Até** (até 93 dias; o padrão é o mês atual).
3. Se quiser, filtre por **Unidade** e por **Profissional**.

## Os blocos

| Bloco | O que mostra |
|---|---|
| **Atendimentos** | **Total**, **Realizados**, **Agendados** (inclui as próximas sessões das séries), **Faltas** (inclui cancelamentos tardios), **Cancelados** e a **Taxa de falta** (faltas ÷ realizados + faltas). |
| **Pacientes** | **Ativos** hoje, **Novos** e **Inativados** no período. |
| **Ocupação por profissional** e **por sala** | Horas ocupadas ÷ horas disponíveis (horário cadastrado menos bloqueios). Sem horário cadastrado, aparece "Sem horário cadastrado". |
| **Desempenho por profissional** e **por unidade** | Atendimentos, taxa de falta, ocupação e financeiro de cada um. |
| **Financeiro** | **Faturado**, **Recebido**, **A receber** e **Inadimplência**, pelo vencimento das cobranças. |

::: info Plano gratuito
No plano gratuito aparecem só **Pacientes** e **Atendimentos**. Ocupação, desempenho e financeiro estão no plano **Clínica** ("Disponível no plano Clínica").
:::

## O que cada papel vê

| Papel | Vê |
|---|---|
| Proprietário e administrador | Tudo |
| Secretaria | Pacientes, atendimentos, ocupação e desempenho — **sem o financeiro** |
| Psicólogo | Só os **próprios** números, inclusive o financeiro dos próprios atendimentos ("Os números são só dos seus atendimentos e pacientes.") — nunca os de colegas nem a ocupação das salas |

<div style="display:flex;gap:12px;flex-wrap:wrap">
  <figure style="flex:1;min-width:280px;margin:0"><img src="/img/clinica/secretaria/dashboard.png" alt="Painel visto pela secretaria"><figcaption>Painel visto pela secretaria</figcaption></figure>
  <figure style="flex:1;min-width:280px;margin:0"><img src="/img/clinica/psicologo/dashboard.png" alt="Painel visto pelo psicólogo"><figcaption>Painel visto pelo psicólogo</figcaption></figure>
</div>

Nenhum indicador é dividido por paciente nem mostra dado clínico.

## Veja também

- [Relatórios financeiros](/clinica/relatorios)
- [Profissionais: horários](/clinica/profissionais)
