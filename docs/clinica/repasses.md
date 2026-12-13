# Repasses aos profissionais

Os **repasses** calculam quanto a clínica deve a cada profissional (ou quanto o profissional deve à clínica) a cada mês. O Zenna calcula, fecha o mês e registra o pagamento; a **transferência do dinheiro acontece fora** do Zenna (PIX, transferência…).

::: info Quem pode e em qual plano
**Proprietário** e **administrador**, no plano pago **Clínica**. Cada profissional vê o próprio extrato em **Meus repasses**.
:::

## Vídeo: fechar o mês e registrar o repasse

<video controls muted playsinline preload="metadata" src="/video/clinica-fechar-repasse.webm"></video>

## Visão geral do processo

1. **Cadastrar as regras** de cada profissional (uma vez).
2. Acompanhar a **prévia** durante o mês.
3. **Fechar o mês** depois que ele termina.
4. **Registrar o repasse** quando pagar.

## 1. Cadastrar as regras de repasse

1. No menu lateral, vá em **Profissionais** e abra o profissional.
2. Abra a aba **Repasse** e clique em **Nova regra**.
3. Escolha o **Tipo de regra**:
   - **Percentual** — ex.: 60% de cada sessão;
   - **Valor fixo por sessão** — ex.: R$ 90,00 por sessão;
   - **Aluguel de sala** — valor por sessão realizada com sala, que o profissional deve à clínica.
4. Em **Vale para**, escolha **Padrão do profissional** (comece por ela) ou uma exceção: **Exceção por tipo de atendimento** ou **Exceção por contrato**. No aluguel, **Todas as salas** ou **Uma unidade**.
5. Na regra padrão, escolha a **Base de cálculo**: **Sobre o recebido** (padrão — só entra o que o paciente pagou) ou **Sobre o realizado** (entra toda sessão realizada, paga ou não).
6. Informe o valor e **A partir de** (o mês em que a regra começa).
7. Clique em **Salvar**.

![Janela Nova regra de repasse](/img/clinica/regra-repasse-modal.png)

::: tip Ordem das regras
A exceção por contrato vence a do tipo, que vence a padrão. Sem nenhuma regra, o profissional não aparece nos repasses.
:::

## 2. Acompanhar a prévia

1. Em **Finanças**, abra a aba **Repasses**.
2. Escolha o **Mês**. Cada profissional aparece com o saldo e a situação: **Aberto**, **Fechado**, **Acertado**, **Sem regra** ou **Mês anterior aberto**.
3. Clique em **Extrato** para ver os itens: cada sessão com o **Bruto**, o **Repasse**, a **Comissão devida** ou o **Aluguel de sala**.

![Aba Repasses](/img/clinica/financas-repasses.png)

![Extrato de um profissional](/img/clinica/repasse-extrato.png)

**Saldo positivo**: a clínica deve ao profissional. **Negativo**: o profissional deve à clínica (quando ele recebe direto do paciente).

### Ajuste manual

Para um bônus, desconto ou correção, no extrato de um mês aberto clique em **Ajuste manual**, escolha **A favor do profissional** ou **A favor da clínica**, informe o **Valor** e o **Motivo**, e clique em **Lançar**.

## 3. Fechar o mês

Só depois de o mês terminar, e na ordem (o anterior precisa estar fechado):

1. No extrato do profissional, clique em **Fechar mês** — ou, na lista, em **Fechar todos** para fechar de todos de uma vez.
2. Confira o saldo na janela **Fechar o mês** e confirme.

![Confirmação de fechamento do mês](/img/clinica/repasse-fechar-mes-confirmar.png)

O fechamento guarda um **retrato** do mês, que não muda depois. Se algo mudar mais tarde (um pagamento cancelado, por exemplo), a diferença entra como **ajuste** no primeiro mês aberto.

![Mês fechado](/img/clinica/repasse-mes-fechado.png)

## 4. Registrar o repasse

Depois de transferir o dinheiro ao profissional (ou receber dele):

1. No extrato do mês fechado, clique em **Registrar repasse**.
2. Informe o **Valor** (até o que falta acertar), a **Data**, a **Forma** e, se quiser, uma **Observação** e o **Comprovante** (PDF, PNG ou JPEG, até 10 MB).
3. Clique em **Registrar**.

![Janela Registrar repasse](/img/clinica/repasse-registrar.png)

O repasse gera automaticamente um lançamento no [fluxo de caixa](/financas/fluxo-de-caixa) da clínica (etiqueta **Repasse**). Quando todo o saldo é acertado, a situação vira **Acertado**.

![Repasse registrado](/img/clinica/repasse-registrado.png)

## Reabrir um mês

Errou algo num mês fechado? Só o **último mês fechado** pode ser reaberto, e só se não tiver repasse registrado (cancele antes, em **Repasses registrados** → **Cancelar**).

1. No extrato, clique em **Reabrir**.
2. Informe o **Motivo** (obrigatório) e confirme.

O fechamento antigo fica guardado em **Versões reabertas**, e o mês volta a ser uma prévia.

## O extrato do profissional

Cada profissional vê o próprio extrato em **Finanças → Meus repasses**: as regras vigentes (**Suas regras de repasse**), os itens de cada mês e os repasses registrados, com os comprovantes.

![Meus repasses, visto pelo psicólogo](/img/clinica/psicologo-meus-repasses.png)

## Veja também

- [Quem recebe as cobranças](/clinica/recebedor-e-pix)
- [Relatórios financeiros](/clinica/relatorios)
- [Desligar um profissional](/clinica/desligamento)
