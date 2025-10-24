# 🚀 Facebook Ads Generator - Sistema de Geração em Massa de Anúncios

Sistema automatizado para gerar centenas de anúncios personalizados para Facebook Ads de forma escalável e eficiente.

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Características](#características)
- [Instalação](#instalação)
- [Uso Rápido](#uso-rápido)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Guia Completo](#guia-completo)
- [Exemplos](#exemplos)
- [FAQ](#faq)

---

## 🎯 Visão Geral

O **Facebook Ads Generator** é uma ferramenta CLI interativa que permite criar múltiplos anúncios para Facebook Ads através de **combinação matricial** de variações criativas.

### Como Funciona

```
5 Títulos × 5 Descrições × 3 CTAs × 2 Públicos = 150 Anúncios Únicos
```

O sistema:
1. Coleta dados da campanha (produtos, públicos, variações)
2. Valida todas as informações
3. Gera todas as combinações possíveis
4. Exporta em formatos compatíveis com Facebook Ads Manager

---

## ✨ Características

### 📊 Geração Automatizada
- ⚡ Cria centenas de anúncios em segundos
- 🔄 Combinação matricial de todas as variações
- 🎯 Personalização com variáveis dinâmicas
- ✅ Validação automática de limites do Facebook

### 💾 Múltiplos Formatos de Exportação
- **CSV** - Importação direta no Facebook Ads Manager
- **JSON** - Integração com Facebook Marketing API
- **HTML** - Relatório visual interativo
- **Markdown** - Documentação legível

### 🎨 Personalização Avançada
- Variáveis dinâmicas: `{{produto_nome}}`, `{{preco}}`, `{{beneficio_1}}`
- Templates prontos de copy
- UTM parameters automáticos
- Nomes únicos para cada anúncio

### ✅ Validação Completa
- Limite de 40 caracteres para títulos
- Limite de 125 caracteres para texto principal
- Limite de 30 caracteres para descrição
- Validação de URLs
- Verificação de CTAs válidos

---

## 🔧 Instalação

### Requisitos
- Python 3.7 ou superior
- Nenhuma dependência externa (usa apenas biblioteca padrão)

### Passos

```bash
# 1. Clone ou baixe o repositório
cd facebook_ads_generator

# 2. Torne o script executável (Linux/Mac)
chmod +x main.py

# 3. Execute o programa
python3 main.py
```

---

## 🚀 Uso Rápido

### Quick Start (30 segundos)

```bash
# Execute o programa
python3 main.py

# No menu, escolha:
# 1 - Usar dados de exemplo
# 4 - Gerar anúncios
# 5 - Exportar (escolha opção 1 para todos os formatos)
```

Pronto! Os arquivos serão gerados na pasta `output/`.

---

## 📁 Estrutura do Projeto

```
facebook_ads_generator/
│
├── src/
│   ├── __init__.py
│   ├── data_validator.py      # Validação de dados
│   ├── ad_generator.py         # Geração matricial
│   ├── templates.py            # Templates e exemplos
│   └── exporters.py            # Exportação CSV/JSON/HTML
│
├── examples/
│   └── campanha_exemplo.json   # Dados de exemplo
│
├── output/                     # Arquivos gerados (criado automaticamente)
│
├── main.py                     # Script principal CLI
└── README.md                   # Esta documentação
```

---

## 📖 Guia Completo

### 1. Preparar Dados da Campanha

#### Opção A: Usar Template JSON

```bash
# 1. Gere um template vazio
python3 main.py
# Escolha opção 6 - Salvar template

# 2. Edite o arquivo template.json com seus dados

# 3. Carregue o arquivo
# Escolha opção 2 - Carregar de JSON
```

#### Opção B: Modo Interativo

```bash
# Execute e escolha opção 3 - Inserir manualmente
# O sistema guiará você passo a passo
```

### 2. Estrutura de Dados

```json
{
  "campanha": {
    "nome": "Nome da Campanha",
    "objetivo": "CONVERSIONS",
    "orcamento_diario": 100.0
  },
  "produtos": [
    {
      "id": "prod_001",
      "nome": "Produto Exemplo",
      "preco": "R$ 99,90",
      "beneficios": [
        "Benefício 1",
        "Benefício 2",
        "Benefício 3"
      ],
      "url": "https://www.exemplo.com/produto"
    }
  ],
  "variacoes": {
    "titulos": [
      "Título 1 (max 40 chars)",
      "Título 2",
      "Título 3"
    ],
    "descricoes": [
      "Descrição 1 (max 125 chars)",
      "Descrição 2",
      "Descrição 3"
    ],
    "ctas": [
      "SHOP_NOW",
      "LEARN_MORE",
      "SIGN_UP"
    ]
  },
  "publicos": [
    {
      "nome": "Público A",
      "descricao": "Descrição do público A"
    },
    {
      "nome": "Público B",
      "descricao": "Descrição do público B"
    }
  ]
}
```

### 3. Variáveis Dinâmicas

Use estas variáveis em títulos e descrições:

| Variável | Substituído Por | Exemplo |
|----------|----------------|---------|
| `{{produto_nome}}` | Nome do produto | "Tênis Esportivo" |
| `{{preco}}` | Preço do produto | "R$ 199,90" |
| `{{beneficio_1}}` | Primeiro benefício | "Entrega rápida" |
| `{{beneficio_2}}` | Segundo benefício | "Garantia estendida" |
| `{{publico}}` | Nome do público | "você" ou nome específico |

**Exemplo:**
```
Entrada: "{{produto_nome}} com {{preco}}"
Saída: "Tênis Esportivo com R$ 199,90"
```

### 4. CTAs Válidos

CTAs suportados pelo Facebook:

- `SHOP_NOW` - Compre Agora
- `LEARN_MORE` - Saiba Mais
- `SIGN_UP` - Cadastre-se
- `DOWNLOAD` - Baixar
- `BOOK_NOW` - Agendar
- `CONTACT_US` - Fale Conosco
- `GET_QUOTE` - Pedir Orçamento
- `SUBSCRIBE` - Assinar
- `APPLY_NOW` - Candidatar-se
- `GET_OFFER` - Ver Oferta
- `CALL_NOW` - Ligar Agora
- `MESSAGE_PAGE` - Enviar Mensagem

### 5. Importar no Facebook Ads Manager

#### Passo a Passo:

1. Exporte os anúncios em formato CSV
2. Acesse o Facebook Ads Manager
3. Vá em **Ferramentas** → **Importação em Massa**
4. Selecione **Upload CSV**
5. Faça upload do arquivo gerado
6. Adicione as imagens/vídeos
7. Revise e publique

**Campos do CSV:**
- Campaign Name
- Ad Set Name
- Ad Name
- Primary Text
- Headline
- Description
- Website URL
- Call To Action
- Image Hash (preencher no Facebook)

---

## 💡 Exemplos

### Exemplo 1: E-commerce de Moda

```json
{
  "campanha": {
    "nome": "Verão 2024",
    "objetivo": "CONVERSIONS"
  },
  "produtos": [
    {
      "id": "vestido_001",
      "nome": "Vestido Floral",
      "preco": "R$ 129,90",
      "beneficios": ["100% algodão", "Frete grátis", "Troca fácil"],
      "url": "https://loja.com/vestido-floral"
    }
  ],
  "variacoes": {
    "titulos": [
      "{{produto_nome}} - {{preco}}",
      "Verão com estilo",
      "Promoção {{produto_nome}}"
    ],
    "descricoes": [
      "🌸 {{produto_nome}} por {{preco}}! {{beneficio_1}}. Compre já!",
      "Renove seu guarda-roupa! {{produto_nome}} com {{beneficio_2}}."
    ],
    "ctas": ["SHOP_NOW", "LEARN_MORE"]
  },
  "publicos": [
    {
      "nome": "Mulheres 25-45",
      "descricao": "Interessadas em moda feminina"
    }
  ]
}
```

**Resultado:** 12 anúncios únicos (1 produto × 3 títulos × 2 descrições × 2 CTAs × 1 público)

### Exemplo 2: SaaS/Software

```json
{
  "campanha": {
    "nome": "Trial Gratuito Q1",
    "objetivo": "LEAD_GENERATION"
  },
  "produtos": [
    {
      "id": "software_crm",
      "nome": "CRM Pro",
      "preco": "Grátis por 30 dias",
      "beneficios": [
        "Sem cartão de crédito",
        "Suporte 24/7",
        "Setup em 5 minutos"
      ],
      "url": "https://app.com/trial"
    }
  ],
  "variacoes": {
    "titulos": [
      "Teste {{produto_nome}} grátis",
      "{{beneficio_1}} - {{produto_nome}}",
      "CRM que você precisa"
    ],
    "descricoes": [
      "🚀 Experimente {{produto_nome}}! {{beneficio_1}}. {{beneficio_2}}. Comece hoje!",
      "Gestão simplificada com {{produto_nome}}. {{beneficio_3}}. Teste grátis!"
    ],
    "ctas": ["SIGN_UP", "LEARN_MORE"]
  },
  "publicos": [
    {
      "nome": "Empreendedores",
      "descricao": "Donos de pequenas empresas"
    },
    {
      "nome": "Vendedores",
      "descricao": "Profissionais de vendas B2B"
    }
  ]
}
```

**Resultado:** 24 anúncios únicos

---

## 🎓 Boas Práticas

### ✅ Recomendações

1. **Títulos:**
   - Máximo 40 caracteres
   - Comece com benefício ou problema
   - Use números quando possível
   - Teste diferentes ângulos

2. **Descrições:**
   - Máximo 125 caracteres
   - Use emojis estrategicamente (1-2 por texto)
   - Inclua senso de urgência
   - Destaque benefícios principais

3. **Variações:**
   - Mínimo 5 títulos
   - Mínimo 5 descrições
   - 2-3 CTAs diferentes
   - Teste múltiplos públicos

4. **Estruturação:**
   - Mantenha consistência de tom
   - Agrupe públicos similares
   - Use UTMs para tracking

### ❌ Evite

- Textos muito longos (serão cortados)
- URLs sem protocolo (https://)
- Caracteres especiais em excesso
- Mais de 500 anúncios por vez (dificulta gerenciamento)

---

## 📊 Relatórios Gerados

### CSV (Facebook Ads Manager)
```csv
Campaign Name,Ad Set Name,Ad Name,Primary Text,Headline,...
Verão 2024,Mulheres 25-45,Verao_2024_Mulheres_Vestido_0001,...
```

### JSON (API)
```json
{
  "metadata": {
    "generated_at": "2024-01-15T10:30:00",
    "total_ads": 150
  },
  "ads": [...]
}
```

### HTML (Relatório Visual)
- Dashboard com estatísticas
- Cards visuais de cada anúncio
- Breakdown por público/produto
- Gráficos e métricas

### Markdown (Documentação)
- Lista completa de anúncios
- Tabelas organizadas
- Fácil compartilhamento

---

## 🐛 Troubleshooting

### Problema: "Título muito longo"
**Solução:** Reduza para 40 caracteres ou menos

### Problema: "URL inválida"
**Solução:** Certifique-se de incluir `https://`

### Problema: "Muitos anúncios gerados"
**Solução:** Reduza variações ou adicione filtros

### Problema: "Erro ao importar CSV no Facebook"
**Solução:**
1. Verifique encoding (UTF-8)
2. Adicione Image Hash manualmente no Facebook
3. Revise campos obrigatórios

---

## 🔄 Roadmap Futuro

- [ ] Integração direta com Facebook Marketing API
- [ ] Interface web (GUI)
- [ ] Suporte a múltiplas imagens por anúncio
- [ ] Templates de copy por setor
- [ ] Análise de performance (se integrado)
- [ ] Suporte a Carousel e Collection Ads
- [ ] Gerador de imagens com IA

---

## 📝 Licença

Este projeto é de código aberto. Sinta-se livre para usar e modificar.

---

## 🤝 Contribuindo

Contribuições são bem-vindas!

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

---

## 📧 Suporte

Para dúvidas ou problemas:
- Abra uma issue no GitHub
- Consulte a documentação do Facebook Ads Manager
- Revise os exemplos fornecidos

---

## 🎉 Começe Agora!

```bash
cd facebook_ads_generator
python3 main.py
```

**Dica:** Use a opção 1 (dados de exemplo) para testar o sistema rapidamente!

---

**Feito com ❤️ para profissionais de marketing digital**

*Geração em massa de anúncios nunca foi tão fácil!*
