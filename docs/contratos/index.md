# Contratos — visão geral

Um **contrato** é o acordo de cobrança entre você e um paciente: ele define quanto e como os atendimentos são cobrados. Toda sessão agendada fica ligada a um contrato.

![Lista de contratos](/img/pessoal/contratos.png)

::: info Todo paciente nasce com um contrato escolhido por você
O contrato é escolhido no próprio [cadastro do paciente](/pacientes/cadastrar), na etapa **Cobrança**. O Zenna não cria contratos sozinho, e **concluir uma sessão nunca gera cobrança automática**: você decide quando cobrar.
:::

::: details Tenho pacientes antigos com contrato "Plano Padrão"
Pacientes cadastrados em versões antigas do Zenna ganhavam um contrato chamado **Plano Padrão** (por sessão, R$ 0,00). Eles continuam existindo, com o mesmo nome, porque têm sessões ligadas. Hoje funcionam como qualquer contrato **Por sessão**: edite o valor da sessão ou crie um contrato novo para o paciente.
:::

## Os quatro tipos de contrato

O cadastro do paciente mostra os tipos com nomes curtos; as listas e a ficha usam o nome completo. São os mesmos quatro:

| No cadastro | Na lista e na ficha | Como cobra | Ideal para |
|---|---|---|---|
| **Por sessão** | [**Por Sessão**](/contratos/por-sessao) | Um valor por sessão realizada; você gera a cobrança juntando as sessões que quiser | Atendimento contínuo |
| **Mensal** | [**Mensalidade**](/contratos/mensalidade) | Valor fixo por mês | Valor mensal fechado |
| **Pacote ou avaliação** | [**Avaliação Fixa**](/contratos/avaliacao-fixa) | Valor total único por um conjunto de sessões | Avaliações e processos com começo, meio e fim |
| **Pré-pago** | [**Sessões Pré-pagas**](/contratos/sessoes-pre-pagas) | O paciente paga antes por um bloco de sessões | Pacotes pagos antecipadamente |

## Criar outro contrato para um paciente

Um paciente pode ter **vários contratos** — por exemplo, terapia mensal e uma avaliação em paralelo. Para criar mais um:

1. Abra a ficha do paciente e clique em **Novo Contrato** (no topo da ficha).
2. Escolha o **Tipo de contrato** e preencha os valores — os campos mudam conforme o tipo.
3. Ajuste, se quiser, o **Tipo de atendimento** (define a cor e a duração das sessões na agenda — veja [Tipos de sessão](/configuracoes/tipos-de-sessao)) e a **Data de início**.
4. Em **Opções avançadas**, dê um **Nome do contrato**, defina a [política de faltas](/contratos/politica-de-faltas) e escreva **Observações**.
5. Clique em **Criar Contrato**.

![Janela Novo Contrato na ficha do paciente](/img/pessoal/novo-contrato-modal.png)

Também dá para criar pelo menu **Contratos** → **Novo Contrato**, escolhendo o **Paciente** no formulário e clicando em **Salvar Contrato**.

Na hora de agendar, você escolhe qual contrato vale para aquela sessão.

::: tip Na clínica
- O contrato tem o campo **Quem recebe as cobranças** (a clínica ou o profissional). Veja [Quem recebe as cobranças](/clinica/recebedor-e-pix).
- O contrato pertence ao profissional que atende o paciente. Quando a secretaria ou um administrador que não atende cria o contrato, ele fica com o profissional responsável pelo paciente.
- O psicólogo vê só os contratos dos próprios pacientes.
:::

## Guias desta seção

- [Por Sessão](/contratos/por-sessao) · [Mensalidade](/contratos/mensalidade) · [Avaliação Fixa (pacote)](/contratos/avaliacao-fixa) · [Sessões Pré-pagas](/contratos/sessoes-pre-pagas)
- [Política de faltas](/contratos/politica-de-faltas)
- [Editar e encerrar](/contratos/editar-e-encerrar)
