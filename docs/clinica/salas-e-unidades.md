# Salas, unidades e fechamentos

A página **Salas** organiza a estrutura física da clínica: o **horário de funcionamento**, as **salas** e os **fechamentos** (feriados, recessos, manutenção). A agenda usa essas informações para conferir se um horário está livre.

::: info Quem pode
**Proprietário** e **administrador**.
:::

![Página Salas](/img/clinica/proprietario/salas.png)

## Horário de funcionamento

1. No menu lateral, clique em **Salas**.
2. Em **Horário de funcionamento**, use **Adicionar faixa** em cada dia da semana.
3. Clique em **Salvar horários**.

Sem nenhum horário, a agenda não restringe por funcionamento.

## Cadastrar uma sala

1. Em **Salas**, clique em **Nova sala**.
2. Preencha:
   - **Nome** — ex.: "Sala 1";
   - **Capacidade** — quantas pessoas cabem;
   - **Recursos** — etiquetas livres (ex.: "divã", "brinquedos");
   - **Sala ativa** — deixe ligado.
3. Clique em **Salvar**.

![Janela Nova sala](/img/clinica/nova-sala-modal.png)

Para editar, clique no ícone de lápis ao lado da sala. Uma sala não é apagada: desligue **Sala ativa** para tirá-la de uso (ela aparece como **Inativa** e não aceita sessões).

## Bloquear uma sala (manutenção)

Ao lado de cada sala há o botão **Bloqueios**. Na janela que abre, use **Registrar período**, escolha o **Tipo** (Manutenção, Indisponibilidade ou Outro), o **Início**, o **Fim** e o **Motivo**, e clique em **Registrar**. A agenda recusa sessões nessa sala durante o período.

## Fechamentos da clínica (feriados, recessos)

No cartão **Fechamentos**, registre os períodos em que a clínica inteira não funciona: **Registrar período** → tipo, início, fim e motivo → **Registrar**.

::: tip Bloqueios não apagam sessões
Sessões já marcadas num período bloqueado continuam na agenda, para você remanejar.
:::

## Mais de uma unidade

Toda clínica tem uma **unidade padrão**, com o endereço da clínica. Enquanto houver só ela, a tela não fala em "unidade". Para abrir outro endereço:

1. Clique em **Adicionar outra unidade**.
2. Preencha **Nome** e endereço (CEP, rua, número…), e deixe **Unidade ativa** ligado.
3. Clique em **Salvar**.

Com várias unidades, cada sala pertence a uma unidade, cada unidade tem o próprio horário de funcionamento e fechamentos, e a agenda, os relatórios e o painel ganham o filtro **Unidade**. A unidade padrão não pode ser desativada.

## Veja também

- [Profissionais: horários e ausências](/clinica/profissionais)
- [Agenda da clínica](/clinica/agenda-da-clinica)
