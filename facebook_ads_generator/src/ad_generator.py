"""
Módulo de Geração Matricial de Anúncios
Gera todas as combinações possíveis de anúncios baseado nas variações fornecidas
"""

import itertools
from typing import Dict, List, Any
from datetime import datetime
import hashlib


class AdGenerator:
    """Gerador de anúncios em massa usando combinação matricial"""

    def __init__(self, campaign_data: Dict[str, Any]):
        self.campaign_data = campaign_data
        self.generated_ads = []

    def generate_all_combinations(self) -> List[Dict[str, Any]]:
        """
        Gera todas as combinações possíveis de anúncios

        Returns:
            List[Dict]: Lista de anúncios gerados
        """
        produtos = self.campaign_data.get('produtos', [])
        publicos = self.campaign_data.get('publicos', [])
        variacoes = self.campaign_data.get('variacoes', {})

        titulos = variacoes.get('titulos', [])
        descricoes = variacoes.get('descricoes', [])
        ctas = variacoes.get('ctas', [])

        # Gerar todas as combinações
        combinations = itertools.product(
            produtos,
            publicos,
            titulos,
            descricoes,
            ctas
        )

        contador = 1
        self.generated_ads = []

        for produto, publico, titulo, descricao, cta in combinations:
            ad = self._create_ad(
                ad_id=contador,
                produto=produto,
                publico=publico,
                titulo=titulo,
                descricao=descricao,
                cta=cta
            )
            self.generated_ads.append(ad)
            contador += 1

        return self.generated_ads

    def _create_ad(self,
                   ad_id: int,
                   produto: Dict[str, Any],
                   publico: Dict[str, Any],
                   titulo: str,
                   descricao: str,
                   cta: str) -> Dict[str, Any]:
        """
        Cria um anúncio individual com todas as informações necessárias

        Returns:
            Dict: Dados completos do anúncio
        """
        campanha = self.campaign_data.get('campanha', {})

        # Substituir variáveis dinâmicas
        titulo_processado = self._replace_variables(titulo, produto, publico)
        descricao_processada = self._replace_variables(descricao, produto, publico)

        # Gerar nome único do anúncio
        ad_name = self._generate_ad_name(campanha, publico, produto, ad_id)

        # Gerar URL com UTMs
        url_with_utms = self._generate_url_with_utms(
            base_url=produto.get('url', ''),
            campaign_name=campanha.get('nome', 'campaign'),
            ad_id=ad_id
        )

        # Criar estrutura do anúncio
        ad = {
            'ad_id': f"AD_{ad_id:04d}",
            'ad_name': ad_name,
            'campaign_name': campanha.get('nome', 'Sem Nome'),
            'ad_set_name': publico.get('nome', 'Público Geral'),
            'objective': campanha.get('objetivo', 'CONVERSIONS'),

            # Criativos
            'headline': titulo_processado,
            'primary_text': descricao_processada,
            'description': self._generate_link_description(produto),
            'call_to_action': cta,

            # URLs
            'website_url': url_with_utms,
            'display_link': produto.get('url', '').replace('https://', '').replace('http://', '').split('/')[0],

            # Metadados
            'produto_id': produto.get('id', 'unknown'),
            'produto_nome': produto.get('nome', 'Produto'),
            'publico_nome': publico.get('nome', 'Público'),
            'publico_descricao': publico.get('descricao', ''),

            # Dados originais
            'produto': produto,
            'publico': publico,

            # Timestamp
            'created_at': datetime.now().isoformat()
        }

        return ad

    def _replace_variables(self, text: str, produto: Dict[str, Any], publico: Dict[str, Any]) -> str:
        """
        Substitui variáveis dinâmicas no texto

        Variáveis suportadas:
        - {{produto_nome}} - Nome do produto
        - {{preco}} - Preço do produto
        - {{beneficio_1}}, {{beneficio_2}}, etc - Benefícios
        - {{publico}} - Nome do público-alvo
        """
        result = text

        # Substituir nome do produto
        result = result.replace('{{produto_nome}}', produto.get('nome', 'Produto'))

        # Substituir preço
        result = result.replace('{{preco}}', str(produto.get('preco', '')))

        # Substituir benefícios
        beneficios = produto.get('beneficios', [])
        for i, beneficio in enumerate(beneficios, 1):
            result = result.replace(f'{{{{beneficio_{i}}}}}', beneficio)

        # Substituir público
        result = result.replace('{{publico}}', publico.get('nome', 'você'))

        return result

    def _generate_ad_name(self, campanha: Dict, publico: Dict, produto: Dict, ad_id: int) -> str:
        """
        Gera nome único para o anúncio

        Formato: {Campanha}_{Público}_{Produto}_{ID}
        """
        campaign_name = campanha.get('nome', 'Campaign')
        audience_name = publico.get('nome', 'Audience')
        product_name = produto.get('nome', 'Product')

        # Limpar nomes (remover caracteres especiais)
        campaign_clean = self._clean_name(campaign_name)
        audience_clean = self._clean_name(audience_name)
        product_clean = self._clean_name(product_name)

        return f"{campaign_clean}_{audience_clean}_{product_clean}_{ad_id:04d}"

    def _clean_name(self, name: str) -> str:
        """Remove caracteres especiais e espaços de um nome"""
        import re
        # Remover caracteres especiais, manter apenas letras, números e underscore
        cleaned = re.sub(r'[^a-zA-Z0-9_\s]', '', name)
        # Substituir espaços por underscore
        cleaned = re.sub(r'\s+', '_', cleaned)
        # Limitar tamanho
        return cleaned[:30]

    def _generate_url_with_utms(self, base_url: str, campaign_name: str, ad_id: int) -> str:
        """
        Gera URL com parâmetros UTM para tracking

        Parâmetros UTM:
        - utm_source=facebook
        - utm_medium=paid
        - utm_campaign={nome_campanha}
        - utm_content={ad_id}
        """
        if not base_url:
            return ''

        from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

        # Parse da URL
        parsed = urlparse(base_url)
        query_params = parse_qs(parsed.query)

        # Adicionar UTMs
        query_params['utm_source'] = ['facebook']
        query_params['utm_medium'] = ['paid']
        query_params['utm_campaign'] = [self._clean_name(campaign_name)]
        query_params['utm_content'] = [f'AD_{ad_id:04d}']

        # Reconstruir query string
        new_query = urlencode(query_params, doseq=True)

        # Reconstruir URL
        new_parsed = parsed._replace(query=new_query)
        return urlunparse(new_parsed)

    def _generate_link_description(self, produto: Dict[str, Any]) -> str:
        """
        Gera descrição curta do link (max 30 caracteres)
        """
        nome = produto.get('nome', 'Saiba mais')

        # Tentar criar descrição atrativa
        if 'preco' in produto:
            desc = f"{nome} - {produto['preco']}"
        else:
            desc = nome

        # Limitar a 30 caracteres
        if len(desc) > 30:
            desc = desc[:27] + '...'

        return desc

    def get_statistics(self) -> Dict[str, Any]:
        """
        Retorna estatísticas sobre os anúncios gerados
        """
        if not self.generated_ads:
            return {}

        # Contar por público
        audiences = {}
        for ad in self.generated_ads:
            pub = ad['publico_nome']
            audiences[pub] = audiences.get(pub, 0) + 1

        # Contar por produto
        products = {}
        for ad in self.generated_ads:
            prod = ad['produto_nome']
            products[prod] = products.get(prod, 0) + 1

        # Contar por CTA
        ctas = {}
        for ad in self.generated_ads:
            cta = ad['call_to_action']
            ctas[cta] = ctas.get(cta, 0) + 1

        return {
            'total_ads': len(self.generated_ads),
            'by_audience': audiences,
            'by_product': products,
            'by_cta': ctas,
            'unique_headlines': len(set(ad['headline'] for ad in self.generated_ads)),
            'unique_primary_texts': len(set(ad['primary_text'] for ad in self.generated_ads))
        }

    def get_preview_ads(self, count: int = 3) -> List[Dict[str, Any]]:
        """
        Retorna alguns anúncios de preview
        """
        return self.generated_ads[:count] if self.generated_ads else []
