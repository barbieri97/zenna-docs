import { defineConfig } from 'vitepress'

export default defineConfig({
  lang: 'pt-BR',
  title: 'Zenna',
  description: 'Central de Ajuda do Zenna — Gestão Clínica para psicólogos e clínicas',
  base: '/', // domínio próprio; se publicar em github.io/<repo>, troque para '/<repo>/'
  cleanUrls: true,
  lastUpdated: true,

  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    [
      'link',
      {
        rel: 'stylesheet',
        href: 'https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@400;500;600&display=swap',
      },
    ],
  ],

  themeConfig: {
    siteTitle: 'Zenna',

    nav: [
      { text: 'Início', link: '/' },
      { text: 'Primeiros passos', link: '/primeiros-passos/' },
      {
        text: 'Consultório pessoal',
        link: '/pessoal/',
        activeMatch: '^/(pessoal|pacientes|agenda|contratos|financas|documentos|dashboard|assinatura|configuracoes|auditoria|privacidade)/',
      },
      { text: 'Clínica', link: '/clinica/', activeMatch: '^/clinica/' },
    ],

    sidebar: [
      {
        text: 'Primeiros passos',
        collapsed: false,
        items: [
          { text: 'Comece por aqui', link: '/primeiros-passos/' },
          { text: 'Criar sua conta', link: '/primeiros-passos/criar-conta' },
          { text: 'Entrar e sair', link: '/primeiros-passos/entrar-e-sair' },
          { text: 'Recuperar senha', link: '/primeiros-passos/recuperar-senha' },
          { text: 'Conhecendo o Zenna', link: '/primeiros-passos/conhecendo-o-zenna' },
          { text: 'Qual é o meu papel?', link: '/primeiros-passos/qual-e-o-meu-papel' },
          { text: 'Trocar de consultório ou clínica', link: '/primeiros-passos/trocar-de-workspace' },
          { text: 'Aceitar um convite', link: '/primeiros-passos/aceitar-convite' },
        ],
      },
      {
        text: 'Consultório pessoal',
        collapsed: false,
        items: [{ text: 'Trilha completa', link: '/pessoal/' }],
      },
      {
        text: 'Clínica',
        collapsed: false,
        items: [
          { text: 'Visão geral', link: '/clinica/' },
          {
            text: 'Trilhas por papel',
            collapsed: false,
            items: [
              { text: 'Proprietário', link: '/clinica/papeis/proprietario' },
              { text: 'Administrador', link: '/clinica/papeis/administrador' },
              { text: 'Secretaria', link: '/clinica/papeis/secretaria' },
              { text: 'Psicólogo', link: '/clinica/papeis/psicologo' },
              { text: 'Quem administra e também atende', link: '/clinica/papeis/quem-atende' },
              { text: 'Responsável técnico', link: '/clinica/papeis/responsavel-tecnico' },
            ],
          },
          {
            text: 'Montar a clínica',
            collapsed: true,
            items: [
              { text: 'Criar uma clínica', link: '/clinica/criar-clinica' },
              { text: 'Dados da clínica', link: '/clinica/dados-da-clinica' },
              { text: 'Membros e convites', link: '/clinica/membros-e-convites' },
              { text: 'Profissionais', link: '/clinica/profissionais' },
              { text: 'Salas, unidades e fechamentos', link: '/clinica/salas-e-unidades' },
            ],
          },
          {
            text: 'Rotina',
            collapsed: true,
            items: [
              { text: 'Agenda da clínica', link: '/clinica/agenda-da-clinica' },
              { text: 'Lista de espera', link: '/clinica/lista-de-espera' },
              { text: 'Profissionais do paciente e prontuário', link: '/clinica/vinculo-e-prontuario' },
              { text: 'Painel de indicadores', link: '/clinica/painel' },
            ],
          },
          {
            text: 'Dinheiro',
            collapsed: true,
            items: [
              { text: 'Quem recebe as cobranças', link: '/clinica/recebedor-e-pix' },
              { text: 'Relatórios financeiros', link: '/clinica/relatorios' },
              { text: 'Repasses', link: '/clinica/repasses' },
              { text: 'Plano, créditos e IA', link: '/clinica/plano-e-creditos' },
            ],
          },
          {
            text: 'Equipe e encerramento',
            collapsed: true,
            items: [
              { text: 'Desligar um profissional', link: '/clinica/desligamento' },
              { text: 'Encerrar a clínica', link: '/clinica/encerrar-clinica' },
            ],
          },
        ],
      },
      {
        text: 'Guias (consultório e clínica)',
        collapsed: false,
        items: [
          {
            text: 'Dashboard',
            collapsed: true,
            items: [{ text: 'Visão geral', link: '/dashboard/' }],
          },
          {
            text: 'Pacientes',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/pacientes/' },
              { text: 'Cadastrar paciente', link: '/pacientes/cadastrar' },
              { text: 'Responsáveis', link: '/pacientes/responsaveis' },
              { text: 'Buscar e filtrar', link: '/pacientes/buscar-e-filtrar' },
              { text: 'Editar e desativar', link: '/pacientes/editar-e-desativar' },
              { text: 'Lembretes de sessão', link: '/pacientes/lembretes-de-sessao' },
            ],
          },
          {
            text: 'Agenda',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/agenda/' },
              { text: 'Agendar uma consulta', link: '/agenda/nova-consulta' },
              { text: 'Sessões recorrentes', link: '/agenda/recorrencia' },
              { text: 'Editar, remarcar e apagar', link: '/agenda/editar-remarcar-apagar' },
              { text: 'Concluir uma sessão', link: '/agenda/concluir-sessao' },
              { text: 'Confirmação de presença', link: '/agenda/confirmacao-de-presenca' },
            ],
          },
          {
            text: 'Contratos',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/contratos/' },
              { text: 'Por Sessão', link: '/contratos/por-sessao' },
              { text: 'Mensalidade', link: '/contratos/mensalidade' },
              { text: 'Avaliação Fixa (pacote)', link: '/contratos/avaliacao-fixa' },
              { text: 'Sessões Pré-pagas', link: '/contratos/sessoes-pre-pagas' },
              { text: 'Política de faltas', link: '/contratos/politica-de-faltas' },
              { text: 'Editar e encerrar', link: '/contratos/editar-e-encerrar' },
            ],
          },
          {
            text: 'Finanças',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/financas/' },
              { text: 'Criar uma cobrança', link: '/financas/nova-cobranca' },
              { text: 'Registrar pagamento', link: '/financas/registrar-pagamento' },
              { text: 'Receber com PIX', link: '/financas/pix' },
              { text: 'Enviar e baixar cobranças', link: '/financas/enviar-e-baixar' },
              { text: 'Fluxo de caixa', link: '/financas/fluxo-de-caixa' },
            ],
          },
          {
            text: 'Documentos',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/documentos/' },
              { text: 'Enviar um arquivo', link: '/documentos/enviar-arquivo' },
              { text: 'Criar um documento', link: '/documentos/criar-documento' },
              { text: 'Usando o editor', link: '/documentos/editor' },
              { text: 'Assistente de IA', link: '/documentos/assistente-ia' },
              { text: 'Modelos de documento', link: '/documentos/modelos' },
            ],
          },
          {
            text: 'Assinatura',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/assinatura/' },
              { text: 'Mudar de plano', link: '/assinatura/mudar-de-plano' },
              { text: 'Créditos extras', link: '/assinatura/creditos-extras' },
            ],
          },
          {
            text: 'Configurações',
            collapsed: true,
            items: [
              { text: 'Perfil', link: '/configuracoes/perfil' },
              { text: 'Dados bancários', link: '/configuracoes/dados-bancarios' },
              { text: 'Tipos de sessão', link: '/configuracoes/tipos-de-sessao' },
              { text: 'Regras de agendamento', link: '/configuracoes/regras-de-agendamento' },
            ],
          },
          {
            text: 'Auditoria',
            collapsed: true,
            items: [{ text: 'Trilha de auditoria', link: '/auditoria/' }],
          },
          {
            text: 'Privacidade e LGPD',
            collapsed: true,
            items: [
              { text: 'Visão geral', link: '/privacidade/' },
              { text: 'Pedidos de titulares', link: '/privacidade/pedidos-de-titulares' },
              { text: 'Exportar dados', link: '/privacidade/exportar-dados' },
              { text: 'Anonimizar paciente', link: '/privacidade/anonimizar-paciente' },
            ],
          },
        ],
      },
    ],

    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: 'Buscar',
            buttonAriaLabel: 'Buscar na Central de Ajuda',
          },
          modal: {
            displayDetails: 'Mostrar detalhes',
            resetButtonTitle: 'Limpar busca',
            backButtonTitle: 'Voltar',
            noResultsText: 'Nenhum resultado para',
            footer: {
              selectText: 'para selecionar',
              navigateText: 'para navegar',
              closeText: 'para fechar',
            },
          },
        },
      },
    },

    outline: { label: 'Nesta página' },
    docFooter: { prev: 'Anterior', next: 'Próximo' },
    darkModeSwitchLabel: 'Tema',
    lightModeSwitchTitle: 'Mudar para o tema claro',
    darkModeSwitchTitle: 'Mudar para o tema escuro',
    sidebarMenuLabel: 'Menu',
    returnToTopLabel: 'Voltar ao topo',
    lastUpdated: { text: 'Atualizado em' },

    footer: {
      message: 'Zenna — Gestão Clínica',
    },
  },
})
