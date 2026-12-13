# Contrato Por Sessão

O tipo mais simples: cada sessão realizada tem um valor. No cadastro do paciente ele aparece como **Por sessão**.

## Como configurar

Escolha o tipo **Por sessão** no [cadastro do paciente](/pacientes/cadastrar) (ou em **Novo Contrato**) e defina o **Valor por sessão (R$)**. Se quiser cobrar faltas, configure também a [política de faltas](/contratos/politica-de-faltas) em **Opções avançadas**.

## Como a cobrança funciona

Concluir a sessão **não** gera cobrança. As sessões realizadas ficam acumuladas, esperando você cobrar. Quando quiser (depois de cada sessão, toda semana ou no fim do mês):

1. Abra a ficha do paciente, aba **Débitos**.
2. Clique em **Gerar Débito**.
3. Escolha o **Contrato**. O Zenna lista as **sessões realizadas ainda não cobradas** em **Sessões a incluir no débito** — marque as que entram. Faltas com política de cobrança já vêm incluídas ("Falta — incluída automaticamente").
4. Confira o **Valor (R$)** calculado (valor por sessão × sessões escolhidas + faltas) e o vencimento.
5. Confirme.

![Gerar Débito com as sessões marcadas](/img/pessoal/gerar-debito-preenchido.png)

Veja o passo a passo completo em [Criar uma cobrança](/financas/nova-cobranca).

::: tip Dica
Quem paga sessão a sessão: gere a cobrança logo depois de concluir cada sessão. Quem prefere pagar tudo junto: gere uma vez por mês, marcando todas as sessões do mês.
:::

::: warning "Nenhuma sessão para cobrar"
Se aparecer "Não há sessões concluídas sem cobrança neste contrato", é porque nenhuma sessão foi marcada como **Realizada** ainda, ou todas já estão em alguma cobrança.
:::

## Veja também

- [Criar uma cobrança](/financas/nova-cobranca)
- [Política de faltas](/contratos/politica-de-faltas)
- [Concluir uma sessão](/agenda/concluir-sessao)
