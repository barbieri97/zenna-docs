# Quem recebe as cobranças (e o PIX)

Na clínica, cada contrato diz **quem recebe** o dinheiro das cobranças: a **clínica** (o padrão) ou o **profissional** responsável. Isso define qual chave PIX sai na cobrança e como o [repasse](/clinica/repasses) é calculado.

## As duas opções

| Quem recebe | Chave PIX usada | Repasse |
|---|---|---|
| **A clínica** (padrão) | Dados bancários da clínica | A clínica deve ao profissional a parte dele |
| **O profissional responsável** | Dados bancários que o profissional cadastrou **naquela clínica** | O profissional deve à clínica a comissão dela |

## Definir o recebedor de um contrato

*(Só proprietário e administrador.)*

1. No cadastro do paciente (etapa de detalhes) ou ao criar/editar um contrato, procure o campo **Quem recebe as cobranças**.
2. Escolha **A clínica** ou **O profissional responsável**.
3. Salve.

![Contrato com o campo Quem recebe as cobranças](/img/clinica/paciente-contrato.png)

Para a secretaria e o psicólogo, o campo aparece só para leitura, com "(definido pela administração)". Os contratos que eles criam saem com a clínica como recebedora.

::: info A cobrança guarda o recebedor do momento
Quando uma cobrança é gerada, ela grava quem era o recebedor naquele momento. Mudar o contrato depois **não muda** as cobranças já geradas. Cobrança avulsa (sem contrato) é sempre da clínica.
:::

Na lista de cobranças, as que vão para o profissional aparecem com a etiqueta **Recebe: profissional**.

## Cadastrar as chaves PIX

- **Da clínica** — proprietário ou administrador, em **Clínica → Dados bancários da clínica**. Veja [Dados da clínica](/clinica/dados-da-clinica#dados-bancarios-da-clinica).
- **Do profissional** — cada profissional, estando no ambiente da clínica, em **Configurações → Meus dados bancários nesta clínica**. Dá para usar **Copiar do consultório pessoal**; a cópia fica independente.

![Configurações do psicólogo na clínica, com os dados bancários](/img/clinica/psicologo-configuracoes.png)

::: warning A chave do consultório pessoal nunca é usada na clínica
Se o profissional é o recebedor e não cadastrou os dados bancários na clínica, a cobrança sai **sem PIX**, e o Zenna diz o motivo.
:::

## Veja também

- [Receber com PIX](/financas/pix)
- [Repasses](/clinica/repasses)
- [Relatórios financeiros](/clinica/relatorios)
