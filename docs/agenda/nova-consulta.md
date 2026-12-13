# Agendar uma consulta

## Vídeo: agendar uma consulta

<video controls muted playsinline preload="metadata" src="/video/pessoal-agendar-consulta.webm"></video>

## Passo a passo

1. No menu lateral, clique em **Agenda**.
2. Clique em um horário livre no calendário (a data e a hora já vêm preenchidas) — ou clique em **Nova Consulta**, no topo.
3. Preencha o formulário, nesta ordem:
   - **Paciente** — escolha quem será atendido.
   - **Contrato** — o Zenna carrega os contratos ativos do paciente. É o contrato que define como essa sessão será cobrada.
   - **Data** e **Horário**
   - **Recorrência** — deixe "Sem recorrência" para sessão única, ou veja [Sessões recorrentes](/agenda/recorrencia).
   - **Custo da Sessão (R$)** — opcional; use para registrar gastos seus com o atendimento (materiais, supervisão). Esse valor entra como **despesa** no seu fluxo de caixa quando a sessão é realizada.
4. Clique em **Agendar**.

![Janela Nova Consulta preenchida](/img/pessoal/nova-consulta-preenchida.png)

Você também pode agendar direto da ficha do paciente, pelo botão **Nova Sessão**.

::: warning "Nenhum contrato com sessões disponíveis"
Se essa mensagem aparecer ao escolher o paciente, é porque nenhum contrato dele permite agendar agora. Motivos comuns:
- O contrato foi encerrado — crie um novo na ficha do paciente (**Novo Contrato**).
- Um contrato de [Pacote ou avaliação](/contratos/avaliacao-fixa) já atingiu o número de sessões.
- Um contrato [Pré-pago](/contratos/sessoes-pre-pagas) está sem saldo — gere a cobrança do bloco de sessões ou verifique o saldo.
:::

![Aviso de paciente sem contrato com sessões disponíveis](/img/pessoal/nova-consulta-sem-contrato.png)

## Se o Zenna pedir confirmação

Se você configurou [regras de agendamento](/configuracoes/regras-de-agendamento) (antecedência, intervalo entre sessões), o Zenna avisa quando o horário escolhido não segue a regra. Como dono do consultório, você pode clicar em **Agendar mesmo assim**; isso fica registrado na [auditoria](/auditoria/).

::: tip Na clínica
O formulário ganha os campos **Profissional** e **Sala**, e o Zenna não deixa marcar duas sessões no mesmo horário para o mesmo profissional ou a mesma sala. Veja [Agenda da clínica](/clinica/agenda-da-clinica).
:::

## Veja também

- [Sessões recorrentes](/agenda/recorrencia)
- [Contratos — visão geral](/contratos/)
- [Concluir uma sessão](/agenda/concluir-sessao)
