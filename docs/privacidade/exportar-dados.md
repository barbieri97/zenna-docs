# Exportar dados

Uma exportação gera um arquivo para baixar com os dados guardados no Zenna. Ela serve para atender um pedido de cópia ou portabilidade do paciente, ou para você guardar uma cópia de tudo.

## Exportar os dados de um paciente

O arquivo é um **ZIP** com um resumo fácil de ler (`paciente.html`), todos os registros (`paciente.json`: cadastro, responsáveis, contratos, sessões com as notas, cobranças, pagamentos…) e os arquivos dos documentos.

1. Abra a ficha do paciente e vá à aba **Configurações**.
2. No cartão **Privacidade e LGPD**, clique em **Exportar** (em "Exportar dados do paciente").
3. Aparece "Exportação na fila". Em instantes o arquivo fica pronto.
4. Para baixar, vá ao menu **Privacidade** → aba **Exportações** e clique em **Baixar** quando a situação for **Pronta**.

![Cartão Privacidade e LGPD na ficha do paciente](/img/clinica/paciente-privacidade.png)

## Exportar todos os dados

No menu **Privacidade** → aba **Exportações**, clique em **Exportar todos os dados**. O arquivo traz uma planilha (CSV) por tipo de registro e os arquivos dos documentos.

![Aba Exportações](/img/pessoal/privacidade-exportacoes.png)

::: warning Dados sensíveis de saúde
Os arquivos ficam disponíveis por **7 dias** e depois são apagados. Cada download fica registrado na [trilha de auditoria](/auditoria/). Guarde o arquivo baixado em local seguro.
:::

## Quem pode exportar

| | Paciente | Todos os dados |
|---|---|---|
| Consultório pessoal | Você | Você |
| Proprietário da clínica | ✅ | ✅ |
| Responsável técnico | ✅ | — |
| Profissional que atende o paciente | ✅ | — |
| Administrador e secretaria | — | — |

Na aba **Exportações**, o proprietário e o responsável técnico veem todas as exportações; os demais, só as que pediram.

![Privacidade vista pelo psicólogo](/img/clinica/psicologo-privacidade.png)

## Veja também

- [Pedidos de titulares](/privacidade/pedidos-de-titulares)
- [Anonimizar paciente](/privacidade/anonimizar-paciente)
