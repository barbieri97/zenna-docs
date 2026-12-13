# Cadastrar paciente

O cadastro é feito em **4 etapas**: quem é o paciente, como ele vai pagar, os valores e a revisão. No fim, o Zenna grava o paciente **e** o contrato de cobrança juntos.

## Vídeo: cadastro completo

<video controls muted playsinline preload="metadata" src="/video/pessoal-cadastrar-paciente.webm"></video>

## Passo a passo

1. No menu lateral, clique em **Pacientes**.
2. Clique no botão **Novo Paciente**.

### Etapa 1 — Paciente ("Quem é")

3. Preencha os dados:
   - **Nome** — o único campo obrigatório
   - **Email** e **Telefone** — usados para lembretes e cobranças
   - **Nascimento** — o Zenna calcula a idade automaticamente
   - **CPF**
   - **Anotações** — observações clínicas iniciais (só aparece para quem tem acesso ao prontuário)
4. Se quiser, adicione [responsáveis](/pacientes/responsaveis) na seção **Responsáveis** → **Adicionar**.
5. Clique em **Próximo**.

![Etapa 1 do cadastro, com os dados do paciente preenchidos](/img/pessoal/novo-paciente-1-preenchido.png)

### Etapa 2 — Cobrança ("Como você vai cobrar")

6. Escolha **um** dos quatro tipos de contrato. Nenhum vem marcado: a escolha é sua.

| Tipo | Quando usar |
|---|---|
| **Por sessão** | Você cobra cada sessão realizada e gera a cobrança quando quiser, juntando várias sessões. |
| **Mensal** | Um valor fixo por mês, independente de quantas sessões. |
| **Pacote ou avaliação** | Um valor fechado para um conjunto de sessões, como uma avaliação. |
| **Pré-pago** | O paciente paga antes por um número de sessões. |

7. Clique em **Próximo**.

![Etapa 2: os quatro tipos de cobrança](/img/pessoal/novo-paciente-2-cobranca.png)

Na dúvida sobre qual escolher, veja [Contratos — visão geral](/contratos/).

### Etapa 3 — Detalhes ("Valores do plano")

8. Preencha os valores. Os campos mudam conforme o tipo escolhido — por exemplo, **Valor por sessão (R$)** no contrato por sessão, ou **Valor da mensalidade (R$)** no mensal.
9. Se quiser, ajuste o **Tipo de atendimento** e a **Data de início**.
10. Em **Opções avançadas** você pode dar um **Nome do contrato** (ex.: "Terapia semanal"), definir **O que cobrar em caso de falta?** e escrever **Observações**.
11. Clique em **Próximo**.

![Etapa 3: valores do contrato](/img/pessoal/novo-paciente-3-detalhes.png)

### Etapa 4 — Revisão ("Confira e cadastre")

12. Confira o resumo do paciente e da cobrança. Para corrigir algo, clique em **Voltar**.
13. Clique em **Cadastrar paciente**.

![Etapa 4: revisão antes de cadastrar](/img/pessoal/novo-paciente-4-revisao.png)

Pronto! O paciente aparece na lista e já tem um contrato ativo, pronto para [agendar consultas](/agenda/nova-consulta).

::: tip Atendimento social ou gratuito
Pode criar o contrato com valor **R$ 0,00**, se esse for o combinado. O importante é que o valor é sempre escolhido por você: o Zenna não cria contrato sozinho.
:::

::: warning Limite de pacientes do plano
Cada plano tem um número máximo de pacientes ativos (o plano Free do consultório permite 5). Ao atingir o limite, o botão **Novo Paciente** fica desativado com o aviso "Limite de pacientes atingido. Faça upgrade do plano." — veja como em [Mudar de plano](/assinatura/mudar-de-plano).
:::

## Na clínica: o que muda

::: tip Na clínica
- Na etapa 1 aparece o campo **Profissional responsável** (para proprietário, administrador e secretaria). Escolha quem vai atender o paciente: o contrato nasce desse profissional.
  - Quem atende pode deixar a si mesmo como responsável.
  - A **secretaria** e quem **não atende** precisam escolher alguém.
  - O **psicólogo** não vê esse campo: ele só cadastra pacientes para si.
- O campo **Anotações** não aparece para a secretaria nem para quem não atende (é conteúdo clínico).
- Na etapa 3 aparece **Quem recebe as cobranças**: a clínica (padrão) ou o profissional responsável. Só proprietário e administrador mudam; os outros veem "(definido pela administração)". Veja [Quem recebe as cobranças](/clinica/recebedor-e-pix).
- O limite de pacientes do plano gratuito da clínica é de **5 pacientes ativos por profissional**.
:::

![Cadastro feito pela secretaria, com o campo Profissional responsável](/img/clinica/novo-paciente-1.png)

## Veja também

- [Responsáveis](/pacientes/responsaveis)
- [Contratos — visão geral](/contratos/)
- [Agendar uma consulta](/agenda/nova-consulta)
