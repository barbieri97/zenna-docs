# Agenda da clínica

Na clínica, a **Agenda** mostra as sessões de toda a equipe, com profissional e sala, e não deixa marcar duas sessões ao mesmo tempo para a mesma pessoa ou a mesma sala. Tudo o que vale para a agenda do consultório (visões, status, recorrência) continua valendo — veja [Agenda — visão geral](/agenda/).

![Agenda da clínica](/img/clinica/agenda-clinica.png)

## Quem vê o quê

| Papel | Vê | Agenda para |
|---|---|---|
| Proprietário, administrador e secretaria | A agenda de todos | Qualquer profissional ativo que atende e esteja vinculado ao paciente |
| Psicólogo | Só a própria agenda | Só para si |

## Filtros e visões

No topo da agenda:

- **Minha agenda** / **Agenda da clínica** — para quem também atende, alterna entre as próprias sessões e as de todos.
- **Calendário**, **Por profissional**, **Por sala** — o calendário tradicional, ou o dia em **colunas**, uma por profissional ou por sala. As colunas facilitam ver quem está livre.
- **Profissional**, **Unidade**, **Sala** — filtram as sessões.

![Agenda em colunas, por profissional](/img/clinica/agenda-por-profissional.png)

![Agenda em colunas, por sala](/img/clinica/agenda-por-sala.png)

As áreas hachuradas são horários bloqueados (ausências e fechamentos).

## Agendar uma sessão na clínica

<video controls muted playsinline preload="metadata" src="/video/clinica-agendar-secretaria.webm"></video>

1. Clique num horário livre (no calendário ou na coluna do profissional) ou em **Nova Consulta**.
2. Escolha o **Paciente** e o **Contrato**.
3. Escolha o **Profissional** (quem agenda para todos) e, se quiser, a **Sala** (ou "Sem sala").
4. Confira **Data**, **Horário** e **Recorrência**.
5. Clique em **Agendar**.

![Janela Nova Consulta na clínica](/img/clinica/secretaria-nova-consulta-preenchida.png)

## Quando o Zenna avisa de um conflito

| Aviso | Por quê | O que fazer |
|---|---|---|
| **Horário ocupado** (Profissional ocupado / Sala ocupada) | O profissional ou a sala já tem sessão nesse horário (inclusive de séries recorrentes). | Escolha outro horário, profissional ou sala. |
| **Horário bloqueado** | Cai numa ausência do profissional, num fechamento da clínica ou numa manutenção da sala, ou a sala/unidade está desativada. | Escolha outro horário ou outra sala. |
| **Fora do horário de atendimento** | Fora do horário cadastrado do profissional ou do funcionamento da unidade. | Pode agendar como encaixe, clicando em **Agendar mesmo assim**. |
| **Regra de agendamento** | Antecedência ou intervalo das [regras de agendamento](/configuracoes/regras-de-agendamento). | Quem agenda para todos pode confirmar; o psicólogo precisa escolher outro horário. |

Se duas pessoas tentarem marcar o mesmo horário ao mesmo tempo, uma consegue e a outra recebe o aviso.

::: info Séries sem fim
Para séries recorrentes sem data de término, o Zenna confere conflitos nas próximas **26 semanas**.
:::

## Remarcar

Abra a sessão e clique em **Editar sessão** (ou arraste no calendário). Trocar horário, sala ou profissional passa pelas mesmas conferências. Numa série, trocar a sala ou o profissional vale também para as próximas sessões já confirmadas.

## Cancelar com motivo

Na clínica, cancelar sempre pede um motivo:

1. Abra a sessão e clique no status **Cancelada**.
2. Na janela **Cancelar sessão**, escreva o **Motivo** (obrigatório) — ex.: "paciente pediu para desmarcar".
3. Confirme.

A sessão continua na agenda como cancelada e não pode mais ser reagendada, concluída nem marcada como falta. No pré-pago, o crédito volta.

Se o cancelamento for **dentro do prazo** da [regra de cancelamento](/configuracoes/regras-de-agendamento), a janela avisa que ele conta como falta. Quem agenda para todos pode escolher **Cancelar sem cobrar** (fica na auditoria) ou **Cancelar e cobrar como falta**.

::: tip Horário liberado
Depois de um cancelamento, se houver pacientes compatíveis na [lista de espera](/clinica/lista-de-espera), aparece a janela **Horário liberado** com a sugestão de quem pode ficar com o horário.
:::

## Registrar falta com motivo

Clique no status **Falta**. Na janela **Registrar falta**, o **Motivo** é opcional (ex.: "não avisou"). O Zenna guarda quem registrou e quando.

## Histórico da sessão

Toda alteração e cancelamento de uma sessão fica registrado e pode ser consultado na [auditoria](/auditoria/).

## Veja também

- [Lista de espera](/clinica/lista-de-espera)
- [Profissionais: horários e ausências](/clinica/profissionais)
- [Salas, unidades e fechamentos](/clinica/salas-e-unidades)
- [Regras de agendamento](/configuracoes/regras-de-agendamento)
