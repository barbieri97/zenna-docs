# Profissionais do paciente e prontuário

Na clínica, o paciente é **da clínica**, e o acesso ao prontuário vem do **vínculo** entre o paciente e o profissional. A aba **Profissionais**, na ficha do paciente, mostra quem atende e permite vincular, transferir e liberar o prontuário.

![Aba Profissionais na ficha do paciente](/img/clinica/paciente-profissionais.png)

## Conceitos em 1 minuto

- **Responsável principal** — o profissional que atende o paciente. Toda ficha tem um.
- **Compartilhado** — outro profissional que atende o paciente junto (ex.: terapia individual + atendimento familiar). **As anotações de cada um ficam separadas.**
- **Prontuário liberado** — permissão para um profissional **ler** todo o histórico clínico do paciente, sem editar. É sempre um ato separado: trocar o profissional **não** libera o histórico sozinho.

## Quem pode

| Ação | Quem |
|---|---|
| Vincular, transferir, encerrar vínculo | Proprietário, administrador e secretaria |
| Liberar prontuário | Proprietário, administrador, ou um profissional vinculado ao paciente |
| Revogar liberação | Proprietário e administrador |

O psicólogo vê a aba (quem atende, o histórico, as próprias liberações), mas não muda os vínculos.

![Aba Profissionais vista pelo psicólogo](/img/clinica/psicologo-paciente-profissionais.png)

## Vincular mais um profissional

1. Abra a ficha do paciente, aba **Profissionais**.
2. Clique em **Vincular profissional**.
3. Escolha o **Profissional** e clique em **Vincular**.

O profissional passa a atender o paciente junto com o responsável. Para tirar alguém, use **Encerrar vínculo** (o responsável principal só sai por transferência).

## Transferir o paciente para outro profissional

1. Na aba **Profissionais**, clique em **Transferir**.
2. Escolha o **Novo responsável**.
3. Se o atual vai continuar atendendo junto, marque **Manter o responsável atual como compartilhado**.
4. Confirme.

![Janela Transferir paciente](/img/clinica/transferir-paciente-modal.png)

::: warning O que a transferência não faz
- O novo responsável **não vê o histórico** sem a liberação do prontuário (abaixo).
- O responsável anterior **perde o acesso clínico** ao paciente (a menos que fique como compartilhado), inclusive ao que ele mesmo escreveu. O prontuário fica com a clínica.
- **Sessões futuras e contratos continuam com o profissional atual.** Para levar tudo junto quando alguém sai da clínica, use o [desligamento](/clinica/desligamento).
:::

O **Histórico** da aba mostra todos os vínculos, com início e fim.

## Liberar o prontuário

1. Na aba **Profissionais**, clique em **Liberar prontuário**.
2. Escolha o **Profissional** que vai ler o histórico.
3. Clique em **Liberar**.

![Janela Liberar prontuário](/img/clinica/liberar-prontuario-modal.png)

O profissional passa a ler **todo o histórico clínico** do paciente (sessões e documentos de outros profissionais), só para leitura. Na ficha, ele vê a seção **Sessões de outros profissionais (só leitura)** e os documentos com a etiqueta **Só leitura**.

A lista **Prontuário liberado** mostra quem tem a liberação, desde quando e por quem. Para cancelar, clique em **Revogar**. Liberar e revogar ficam registrados na [auditoria](/auditoria/).

::: info Quem não atende não ganha leitura
Um administrador ou proprietário que **não atende** pode liberar o prontuário para um profissional, mas isso não dá acesso a ele próprio.
:::

## Veja também

- [Desligar um profissional](/clinica/desligamento)
- [Pacientes — visão geral](/pacientes/)
- [Quem administra e também atende](/clinica/papeis/quem-atende)
