# Kit de Prospecção Local para Webdesign

Sistema leve, gratuito e 100% no navegador para prospectar empresas locais (venda de landing pages, sites institucionais e sites com sistemas sob medida) em **qualquer cidade do Brasil** — sem robôs de disparo em massa e sem risco desnecessário de banimento no WhatsApp.

> **Privacidade:** este repositório não contém nenhum dado real de clientes ou leads. O painel vem com 12 leads fictícios de demonstração; os dados que você importar ficam salvos **apenas no seu navegador (`localStorage`)**.

---

## O que vem no projeto

```text
prospeccao-webdesign/
├── index.html                   # Hub inicial (abre o Painel ou a Proposta)
├── painel/
│   └── index.html               # Painel de prospecção com fila diária, CRM, retomadas e importação CSV/XLSX/JSON
├── proposta/
│   ├── index.html               # Site da proposta comercial (design moderno, tema claro/escuro, PDF e WhatsApp)
│   └── config.js                # Configuração fixa da sua marca, cidade, WhatsApp e preços
├── planilha/
│   ├── modelo-leads.xlsx        # Planilha modelo pronta (Leads, 48 Nichos e Ofertas, Guia de Abordagem)
│   ├── modelo-leads.csv         # Modelo CSV para preenchimento ou importação direta
│   └── nichos-e-ofertas.md      # Tabela com 48 nichos locais e o que oferecer em cada um
└── scripts/
    └── converter_leads.py       # Script Python opcional para converter CSVs do Google Maps em JSON
```

---

## Como usar na sua cidade (em 5 minutos)

### 1. Abra o projeto
Você pode simplesmente abrir `index.html` no navegador, ou publicar gratuitamente no **GitHub Pages** (`Settings → Pages → Deploy from branch main`) para acessar de qualquer lugar e enviar o link da proposta aos clientes.

### 2. Personalize a Proposta Comercial
Edite [`proposta/config.js`](proposta/config.js) com o seu nome, cidade, UF, WhatsApp e preços (ou clique em **⚙ Personalizar** dentro da própria página `proposta/index.html`).

- **Link personalizado por cliente:** adicione `?cliente=Nome+da+Empresa` na URL da proposta para que o título e a mensagem de WhatsApp já saiam com o nome da empresa.
- **Exportar PDF:** clique em **⬇ Salvar PDF** na barra superior (o layout já está preparado para impressão limpa).

### 3. Configure o Painel de Prospecção
Abra `painel/index.html`, vá em **Configurações** e informe:
- Seu primeiro nome e assinatura
- Sua cidade, UF e fuso horário (usado nos links do Google Agenda e rotas do Google Maps)
- Link público da sua proposta (opcional — libera o botão **Enviar proposta** com 1 clique)

### 4. Extraia e importe os leads da sua cidade
1. Busque empresas da sua cidade no Google Maps por nicho (ex.: `oficina mecânica em [sua cidade]`, `clínica odontológica em [sua cidade]`).
2. Exporte a lista em CSV ou Excel usando ferramentas como *Instant Data Scraper*, *Outscraper*, *Apify* ou preencha a [`planilha/modelo-leads.xlsx`](planilha/modelo-leads.xlsx).
3. No painel, abra a aba **Importar leads** e arraste seu arquivo `.csv`, `.xlsx` ou `.json`.

O painel automaticamente:
- Normaliza telefones brasileiros para link de WhatsApp (`wa.me/55...`)
- Identifica se a empresa está **Sem site**, **Só rede social / link** ou **Tem site**
- Classifica em **A (Quente)**, **B (Morno)**, **C (Upgrade)** e **D (Frio)**
- Monta a fila diária inteligente (padrão: 15 novos leads/dia, focando 1 nicho por dia)

---

## Fluxo diário recomendado

1. **Retomadas primeiro:** o painel traz automaticamente quem não respondeu após 3 dias (1ª retomada) e 7 dias (última mensagem).
2. **Novos leads do dia:** clique em **Enviar no WhatsApp** — a conversa abre com o texto pronto e personalizado para o nicho e situação do site. Você só revisa e aperta enviar.
3. **Caiu na recepção:** use o botão **Caiu na recepção**, anote o nome do responsável e o painel prepara a mensagem de encaminhamento + lembrete. Sem retorno, o lead vai automaticamente para a aba **Visitas e reuniões**.
4. **Reuniões e visitas presenciais:** use **Marcar reunião** para gerar confirmação no WhatsApp e evento no Google Agenda, ou marque até 9 empresas em **Para visitar** para abrir a rota direto no Google Maps.

> **Importante:** não utilize robôs de disparo em massa no WhatsApp. Mantenha o ritmo humano (10 a 20 novos contatos por dia) e sempre respeite quem pedir para não receber novas mensagens.
