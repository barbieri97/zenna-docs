# Regras de agendamento

As regras de agendamento ajudam a manter a agenda organizada: evitam marcações em cima da hora, muito distantes, sessões coladas umas nas outras e definem o que acontece com cancelamentos de última hora.

::: info Começam desligadas
Sem regra cadastrada, a agenda funciona normalmente. Configure só o que fizer sentido para você.
:::

## Onde configurar

1. No menu lateral, clique em **Configurações**.
2. No cartão **Regras de agendamento**, clique em **Configurar**.

![Página Regras de agendamento](/img/pessoal/regras-agendamento.png)

## Os campos

| Campo | O que faz | Exemplo |
|---|---|---|
| **Antecedência mínima (horas)** | Não deixa agendar ou remarcar para daqui a menos de X horas. | 12 → nada de marcar para daqui a 2 horas |
| **Antecedência máxima (dias)** | Não deixa agendar para mais de X dias à frente. Numa série, vale para a primeira sessão. | 90 |
| **Intervalo entre sessões (min)** | Tempo mínimo entre duas sessões do mesmo profissional. No consultório pessoal, ligar o intervalo também impede sessões sobrepostas. | 10 |
| **Prazo de cancelamento (horas)** | Cancelamentos com menos de X horas de antecedência são "tardios". | 24 |
| **Cancelamento dentro do prazo** | O que fazer com o cancelamento tardio: **Cobrar como falta** ou **Não cobrar**. | Cobrar como falta |

Preencha e clique em **Salvar**.

## Como o cancelamento tardio é cobrado

Com **Cobrar como falta**, o cancelamento feito dentro do prazo conta como **falta**: o valor é o da [política de faltas](/contratos/politica-de-faltas) do contrato, e no pré-pago o crédito não volta. Contrato que não cobra falta (e não é pré-pago) não é afetado.

Ao cancelar uma sessão dentro do prazo, a janela **Cancelar sessão** mostra o aviso **Cancelamento dentro do prazo** e oferece **Cancelar e cobrar como falta** ou **Cancelar sem cobrar** (dispensar a cobrança). A dispensa fica registrada na [auditoria](/auditoria/).

## Quando a regra não é seguida

As regras valem para o que **entra** na agenda daqui em diante (sessão nova, ou horário e duração trocados). O que já estava agendado não é afetado.

Se alguém tentar agendar fora da regra, aparece a janela **Regra de agendamento**, explicando qual regra não foi seguida (ex.: **Antecedência mínima**, **Intervalo entre sessões**):

- Quem agenda para todos (no consultório pessoal, você; na clínica, proprietário, administrador e secretaria) pode clicar em **Agendar mesmo assim**. Isso fica na auditoria.
- O psicólogo da clínica recebe a recusa e precisa escolher outro horário.

## Na clínica: exceções

::: tip Na clínica
Na clínica, as regras são da clínica e ficam em **Configurações → Regras de agendamento** para o proprietário e o administrador. A seção **Exceções** permite regras diferentes **por profissional** (e por unidade, quando a clínica tem mais de uma):

1. Em **Exceções**, clique em **Adicionar**.
2. Escolha o **Profissional** (ou a unidade).
3. Preencha só os campos que mudam; os outros ficam "Como na regra geral".
4. Clique em **Salvar**.

Vale sempre o nível mais específico: profissional, depois unidade, depois a regra geral.
:::

![Regras de agendamento da clínica, com exceções](/img/clinica/regras-agendamento.png)

## Veja também

- [Política de faltas](/contratos/politica-de-faltas)
- [Editar, remarcar e apagar](/agenda/editar-remarcar-apagar)
- [Agenda da clínica](/clinica/agenda-da-clinica)
