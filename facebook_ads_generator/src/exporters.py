"""
Módulo de Exportação de Anúncios
Exporta anúncios em formatos CSV, JSON e HTML
"""

import csv
import json
from typing import List, Dict, Any
from datetime import datetime
import os


class AdExporter:
    """Exportador de anúncios para múltiplos formatos"""

    def __init__(self, ads: List[Dict[str, Any]], output_dir: str = "output"):
        self.ads = ads
        self.output_dir = output_dir
        self._ensure_output_dir()

    def _ensure_output_dir(self):
        """Garante que o diretório de output existe"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def export_to_csv(self, filename: str = None) -> str:
        """
        Exporta anúncios para CSV compatível com Facebook Ads Manager

        Returns:
            str: Caminho do arquivo gerado
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"facebook_ads_{timestamp}.csv"

        filepath = os.path.join(self.output_dir, filename)

        # Campos necessários para Facebook Ads Manager
        fieldnames = [
            'Campaign Name',
            'Ad Set Name',
            'Ad Name',
            'Primary Text',
            'Headline',
            'Description',
            'Website URL',
            'Call To Action',
            'Image Hash'
        ]

        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()

            for ad in self.ads:
                writer.writerow({
                    'Campaign Name': ad.get('campaign_name', ''),
                    'Ad Set Name': ad.get('ad_set_name', ''),
                    'Ad Name': ad.get('ad_name', ''),
                    'Primary Text': ad.get('primary_text', ''),
                    'Headline': ad.get('headline', ''),
                    'Description': ad.get('description', ''),
                    'Website URL': ad.get('website_url', ''),
                    'Call To Action': ad.get('call_to_action', 'LEARN_MORE'),
                    'Image Hash': ''  # Será preenchido no Facebook Ads Manager
                })

        return filepath

    def export_to_json(self, filename: str = None) -> str:
        """
        Exporta anúncios para JSON (útil para APIs)

        Returns:
            str: Caminho do arquivo gerado
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"facebook_ads_{timestamp}.json"

        filepath = os.path.join(self.output_dir, filename)

        # Preparar dados para API do Facebook
        api_data = {
            "metadata": {
                "generated_at": datetime.now().isoformat(),
                "total_ads": len(self.ads),
                "version": "1.0"
            },
            "ads": []
        }

        for ad in self.ads:
            api_ad = {
                "name": ad.get('ad_name', ''),
                "adset_name": ad.get('ad_set_name', ''),
                "campaign_name": ad.get('campaign_name', ''),
                "creative": {
                    "title": ad.get('headline', ''),
                    "body": ad.get('primary_text', ''),
                    "link_url": ad.get('website_url', ''),
                    "call_to_action": {
                        "type": ad.get('call_to_action', 'LEARN_MORE')
                    },
                    "link_description": ad.get('description', '')
                },
                "targeting": {
                    "audience_name": ad.get('publico_nome', ''),
                    "audience_description": ad.get('publico_descricao', '')
                },
                "metadata": {
                    "ad_id": ad.get('ad_id', ''),
                    "produto_id": ad.get('produto_id', ''),
                    "created_at": ad.get('created_at', '')
                }
            }
            api_data["ads"].append(api_ad)

        with open(filepath, 'w', encoding='utf-8') as jsonfile:
            json.dump(api_data, jsonfile, indent=2, ensure_ascii=False)

        return filepath

    def export_to_html(self, filename: str = None, statistics: Dict = None) -> str:
        """
        Exporta anúncios para HTML (relatório visual)

        Returns:
            str: Caminho do arquivo gerado
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"facebook_ads_report_{timestamp}.html"

        filepath = os.path.join(self.output_dir, filename)

        html_content = self._generate_html_report(statistics)

        with open(filepath, 'w', encoding='utf-8') as htmlfile:
            htmlfile.write(html_content)

        return filepath

    def export_to_markdown(self, filename: str = None, statistics: Dict = None) -> str:
        """
        Exporta anúncios para Markdown (relatório legível)

        Returns:
            str: Caminho do arquivo gerado
        """
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"facebook_ads_report_{timestamp}.md"

        filepath = os.path.join(self.output_dir, filename)

        md_content = self._generate_markdown_report(statistics)

        with open(filepath, 'w', encoding='utf-8') as mdfile:
            mdfile.write(md_content)

        return filepath

    def export_all(self, base_filename: str = None, statistics: Dict = None) -> Dict[str, str]:
        """
        Exporta para todos os formatos

        Returns:
            Dict[str, str]: Dicionário com paths de todos os arquivos gerados
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base = base_filename or f"facebook_ads_{timestamp}"

        return {
            'csv': self.export_to_csv(f"{base}.csv"),
            'json': self.export_to_json(f"{base}.json"),
            'html': self.export_to_html(f"{base}_report.html", statistics),
            'markdown': self.export_to_markdown(f"{base}_report.md", statistics)
        }

    def _generate_html_report(self, statistics: Dict = None) -> str:
        """Gera conteúdo HTML do relatório"""
        stats = statistics or {}

        html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Relatório de Anúncios Facebook Ads</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #1877f2 0%, #0d5dbb 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .stat-value {{
            font-size: 32px;
            font-weight: bold;
            color: #1877f2;
        }}
        .stat-label {{
            color: #666;
            margin-top: 5px;
        }}
        .ad-card {{
            background: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            border-left: 4px solid #1877f2;
        }}
        .ad-header {{
            display: flex;
            justify-content: space-between;
            margin-bottom: 15px;
        }}
        .ad-id {{
            background: #e7f3ff;
            padding: 5px 10px;
            border-radius: 4px;
            font-weight: bold;
            color: #1877f2;
        }}
        .ad-audience {{
            background: #f0f0f0;
            padding: 5px 10px;
            border-radius: 4px;
            color: #666;
        }}
        .ad-headline {{
            font-size: 20px;
            font-weight: bold;
            margin-bottom: 10px;
            color: #1c1e21;
        }}
        .ad-text {{
            color: #4b4f56;
            margin-bottom: 15px;
            line-height: 1.5;
        }}
        .ad-meta {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 10px;
            font-size: 14px;
            color: #65676b;
        }}
        .ad-meta-item {{
            background: #f7f8fa;
            padding: 8px;
            border-radius: 4px;
        }}
        .cta-button {{
            display: inline-block;
            background: #1877f2;
            color: white;
            padding: 10px 20px;
            border-radius: 6px;
            text-decoration: none;
            margin-top: 10px;
        }}
        .breakdown {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        .breakdown h3 {{
            color: #1c1e21;
            margin-bottom: 15px;
        }}
        .breakdown-item {{
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #e4e6eb;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📊 Relatório de Anúncios Facebook Ads</h1>
        <p>Gerado em: {datetime.now().strftime("%d/%m/%Y às %H:%M")}</p>
    </div>

    <div class="stats">
        <div class="stat-card">
            <div class="stat-value">{stats.get('total_ads', len(self.ads))}</div>
            <div class="stat-label">Total de Anúncios</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{stats.get('unique_headlines', 0)}</div>
            <div class="stat-label">Títulos Únicos</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{len(stats.get('by_audience', {}))}</div>
            <div class="stat-label">Públicos</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{len(stats.get('by_product', {}))}</div>
            <div class="stat-label">Produtos</div>
        </div>
    </div>
"""

        # Breakdown por público
        if stats.get('by_audience'):
            html += """
    <div class="breakdown">
        <h3>📈 Anúncios por Público</h3>
"""
            for audience, count in stats['by_audience'].items():
                html += f"""
        <div class="breakdown-item">
            <span>{audience}</span>
            <strong>{count} anúncios</strong>
        </div>
"""
            html += "    </div>\n"

        # Breakdown por produto
        if stats.get('by_product'):
            html += """
    <div class="breakdown">
        <h3>🛍️ Anúncios por Produto</h3>
"""
            for product, count in stats['by_product'].items():
                html += f"""
        <div class="breakdown-item">
            <span>{product}</span>
            <strong>{count} anúncios</strong>
        </div>
"""
            html += "    </div>\n"

        # Lista de anúncios
        html += """
    <h2 style="margin-top: 40px;">📱 Todos os Anúncios</h2>
"""

        for ad in self.ads:
            html += f"""
    <div class="ad-card">
        <div class="ad-header">
            <span class="ad-id">{ad.get('ad_id', 'N/A')}</span>
            <span class="ad-audience">{ad.get('publico_nome', 'Público Geral')}</span>
        </div>
        <div class="ad-headline">{ad.get('headline', 'Sem título')}</div>
        <div class="ad-text">{ad.get('primary_text', 'Sem texto')}</div>
        <div class="ad-meta">
            <div class="ad-meta-item">
                <strong>Campanha:</strong><br>{ad.get('campaign_name', 'N/A')}
            </div>
            <div class="ad-meta-item">
                <strong>Produto:</strong><br>{ad.get('produto_nome', 'N/A')}
            </div>
            <div class="ad-meta-item">
                <strong>CTA:</strong><br>{ad.get('call_to_action', 'N/A')}
            </div>
        </div>
        <a href="{ad.get('website_url', '#')}" class="cta-button" target="_blank">
            {self._format_cta(ad.get('call_to_action', 'LEARN_MORE'))}
        </a>
    </div>
"""

        html += """
</body>
</html>
"""
        return html

    def _generate_markdown_report(self, statistics: Dict = None) -> str:
        """Gera conteúdo Markdown do relatório"""
        stats = statistics or {}

        md = f"""# 📊 Relatório de Anúncios Facebook Ads

**Gerado em:** {datetime.now().strftime("%d/%m/%Y às %H:%M")}

---

## 📈 Estatísticas Gerais

| Métrica | Valor |
|---------|-------|
| **Total de Anúncios** | {stats.get('total_ads', len(self.ads))} |
| **Títulos Únicos** | {stats.get('unique_headlines', 0)} |
| **Textos Únicos** | {stats.get('unique_primary_texts', 0)} |
| **Públicos Diferentes** | {len(stats.get('by_audience', {}))} |
| **Produtos Diferentes** | {len(stats.get('by_product', {}))} |

---

"""

        # Breakdown por público
        if stats.get('by_audience'):
            md += "## 🎯 Anúncios por Público\n\n"
            md += "| Público | Quantidade |\n"
            md += "|---------|------------|\n"
            for audience, count in stats['by_audience'].items():
                md += f"| {audience} | {count} |\n"
            md += "\n---\n\n"

        # Breakdown por produto
        if stats.get('by_product'):
            md += "## 🛍️ Anúncios por Produto\n\n"
            md += "| Produto | Quantidade |\n"
            md += "|---------|------------|\n"
            for product, count in stats['by_product'].items():
                md += f"| {product} | {count} |\n"
            md += "\n---\n\n"

        # Breakdown por CTA
        if stats.get('by_cta'):
            md += "## 🔘 Anúncios por Call-to-Action\n\n"
            md += "| CTA | Quantidade |\n"
            md += "|-----|------------|\n"
            for cta, count in stats['by_cta'].items():
                md += f"| {cta} | {count} |\n"
            md += "\n---\n\n"

        # Lista completa de anúncios
        md += "## 📱 Todos os Anúncios\n\n"

        for i, ad in enumerate(self.ads, 1):
            md += f"""### Anúncio {i}: {ad.get('ad_id', 'N/A')}

**Campanha:** {ad.get('campaign_name', 'N/A')}
**Conjunto de Anúncios:** {ad.get('ad_set_name', 'N/A')}
**Público:** {ad.get('publico_nome', 'N/A')}
**Produto:** {ad.get('produto_nome', 'N/A')}

#### 📝 Criativos

**Título:** {ad.get('headline', 'Sem título')}

**Texto Principal:**
{ad.get('primary_text', 'Sem texto')}

**Descrição:** {ad.get('description', 'N/A')}

**Call-to-Action:** {ad.get('call_to_action', 'N/A')}

**URL:** {ad.get('website_url', 'N/A')}

---

"""

        return md

    def _format_cta(self, cta: str) -> str:
        """Formata CTA para exibição"""
        cta_map = {
            'SHOP_NOW': 'Compre Agora',
            'LEARN_MORE': 'Saiba Mais',
            'SIGN_UP': 'Cadastre-se',
            'DOWNLOAD': 'Baixar',
            'BOOK_NOW': 'Agendar',
            'CONTACT_US': 'Fale Conosco',
            'GET_QUOTE': 'Pedir Orçamento',
            'SUBSCRIBE': 'Assinar',
            'APPLY_NOW': 'Candidatar-se',
            'GET_OFFER': 'Ver Oferta'
        }
        return cta_map.get(cta, cta.replace('_', ' ').title())
