# Trilha da secretaria

<span class="papel">Secretaria</span>

A **secretaria** cuida da recepção: cadastra pacientes, agenda para todos os profissionais, cuida das cobranças e dos pagamentos. Por segurança, **nunca** vê o prontuário (anotações clínicas, evolução, notas das sessões e documentos clínicos).

## O que você vê no menu

**Dashboard · Pacientes · Agenda · Finanças · Contratos · Privacidade · Profissionais · Configurações**

![Painel visto pela secretaria](/img/clinica/secretaria/dashboard.png)

## Pode e não pode

| ✅ Pode | ⛔ Não pode |
|---|---|
| Cadastrar e editar pacientes de todos os profissionais | Ver anotações clínicas, evolução, notas e documentos clínicos |
| Agendar, remarcar e cancelar para qualquer profissional | Usar o assistente de IA |
| Marcar sessão como realizada ou falta (sem notas) | Ver fluxo de caixa, relatórios e repasses |
| Gerar cobranças, registrar pagamentos, enviar PIX e PDF | Mudar quem recebe as cobranças |
| Vincular profissionais e transferir pacientes | Membros, salas, dados da clínica |
| Gerenciar a lista de espera | Editar horários dos profissionais (só consulta) |
| Enviar documentos administrativos (recibos, comprovantes) | |

## Rotina da recepção

### Paciente novo

1. **Pacientes** → **Novo Paciente**.
2. Na etapa 1, escolha o **Profissional responsável** — é obrigatório para você.
3. Escolha como o paciente vai pagar e os valores.
4. **Cadastrar paciente**.

→ [Cadastrar paciente](/pacientes/cadastrar)

![Cadastro feito pela secretaria](/img/clinica/novo-paciente-1.png)

### Agendar

<video controls muted playsinline preload="metadata" src="/video/clinica-agendar-secretaria.webm"></video>

1. **Agenda** → use a visão **Por profissional** para ver quem está livre.
2. Clique no horário livre na coluna do profissional (ou em **Nova Consulta**).
3. Escolha paciente, contrato, profissional e sala → **Agendar**.

→ [Agenda da clínica](/clinica/agenda-da-clinica)

![Agenda por profissional](/img/clinica/secretaria-agenda-por-profissional.png)

### No dia

| Situação | O que fazer |
|---|---|
| Paciente chegou e foi atendido | Marcar **Realizada** (o profissional escreve as notas) |
| Paciente faltou | Marcar **Falta**, com motivo se quiser |
| Paciente desmarcou | **Cancelada**, com o motivo — e veja se alguém da [lista de espera](/clinica/lista-de-espera) pode ocupar o horário |
| Profissional de férias | Consultar as ausências em **Profissionais** |

### Cobranças

- [Criar uma cobrança](/financas/nova-cobranca) — filtre por **Profissional** na lista.
- [Registrar pagamento](/financas/registrar-pagamento)
- [Receber com PIX](/financas/pix) · [Enviar e baixar](/financas/enviar-e-baixar)

## O que você vê na ficha do paciente

Cadastro, responsáveis, consultas (sem notas), débitos, contratos, documentos administrativos e a aba **Profissionais**.

![Ficha do paciente vista pela secretaria](/img/clinica/secretaria-paciente-info.png)

![Consultas vistas pela secretaria](/img/clinica/secretaria-paciente-consultas.png)

## Configurações

Em **Configurações** você edita o seu perfil. Os tipos de sessão são da clínica (só leitura para você).

![Configurações vistas pela secretaria](/img/clinica/secretaria/configuracoes.png)
