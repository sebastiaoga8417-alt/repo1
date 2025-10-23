"""
Módulo de Validação de Dados para Facebook Ads
Valida estrutura, limites de caracteres e requisitos do Facebook
"""

import re
from typing import Dict, List, Tuple, Any
from urllib.parse import urlparse


class FacebookAdsValidator:
    """Validador de dados para Facebook Ads"""

    # Limites do Facebook Ads
    MAX_HEADLINE_LENGTH = 40
    MAX_PRIMARY_TEXT_LENGTH = 125
    MAX_DESCRIPTION_LENGTH = 30

    # CTAs válidos do Facebook
    VALID_CTAS = [
        'SHOP_NOW', 'LEARN_MORE', 'SIGN_UP', 'DOWNLOAD', 'BOOK_NOW',
        'CONTACT_US', 'GET_QUOTE', 'SUBSCRIBE', 'APPLY_NOW', 'GET_OFFER',
        'SEE_MENU', 'CALL_NOW', 'MESSAGE_PAGE', 'WATCH_MORE', 'PLAY_GAME',
        'LISTEN_NOW', 'GET_DIRECTIONS', 'REQUEST_TIME', 'SEND_MESSAGE',
        'NO_BUTTON'
    ]

    def __init__(self):
        self.errors = []
        self.warnings = []

    def validate_all(self, data: Dict[str, Any]) -> Tuple[bool, List[str], List[str]]:
        """
        Valida todos os dados de entrada

        Returns:
            Tuple[bool, List[str], List[str]]: (é_válido, erros, avisos)
        """
        self.errors = []
        self.warnings = []

        # Validar estrutura básica
        self._validate_structure(data)

        # Validar campanha
        if 'campanha' in data:
            self._validate_campaign(data['campanha'])

        # Validar produtos
        if 'produtos' in data:
            self._validate_products(data['produtos'])

        # Validar variações
        if 'variacoes' in data:
            self._validate_variations(data['variacoes'])

        # Validar públicos
        if 'publicos' in data:
            self._validate_audiences(data['publicos'])

        is_valid = len(self.errors) == 0
        return is_valid, self.errors, self.warnings

    def _validate_structure(self, data: Dict[str, Any]):
        """Valida estrutura básica dos dados"""
        required_fields = ['campanha', 'produtos', 'variacoes', 'publicos']

        for field in required_fields:
            if field not in data:
                self.errors.append(f"Campo obrigatório ausente: '{field}'")

    def _validate_campaign(self, campaign: Dict[str, Any]):
        """Valida dados da campanha"""
        if 'nome' not in campaign:
            self.errors.append("Nome da campanha é obrigatório")

        if 'objetivo' not in campaign:
            self.errors.append("Objetivo da campanha é obrigatório")
        elif campaign['objetivo'] not in ['CONVERSIONS', 'TRAFFIC', 'AWARENESS', 'ENGAGEMENT', 'APP_INSTALLS', 'VIDEO_VIEWS', 'LEAD_GENERATION', 'MESSAGES']:
            self.warnings.append(f"Objetivo '{campaign['objetivo']}' pode não ser válido no Facebook")

    def _validate_products(self, products: List[Dict[str, Any]]):
        """Valida lista de produtos"""
        if not products:
            self.errors.append("Pelo menos um produto é necessário")
            return

        for i, product in enumerate(products):
            if 'nome' not in product:
                self.errors.append(f"Produto {i+1}: Nome é obrigatório")

            if 'url' in product:
                if not self._is_valid_url(product['url']):
                    self.errors.append(f"Produto {i+1}: URL inválida - {product.get('url', 'N/A')}")

    def _validate_variations(self, variations: Dict[str, List[str]]):
        """Valida variações criativas"""
        # Validar títulos
        if 'titulos' not in variations or not variations['titulos']:
            self.errors.append("Pelo menos 2 variações de títulos são necessárias")
        elif len(variations['titulos']) < 2:
            self.warnings.append("Recomendado ter pelo menos 2 variações de títulos")

        for i, titulo in enumerate(variations.get('titulos', [])):
            if len(titulo) > self.MAX_HEADLINE_LENGTH:
                self.errors.append(
                    f"Título {i+1} excede {self.MAX_HEADLINE_LENGTH} caracteres: "
                    f"'{titulo}' ({len(titulo)} caracteres)"
                )

        # Validar descrições
        if 'descricoes' not in variations or not variations['descricoes']:
            self.errors.append("Pelo menos 2 variações de descrições são necessárias")
        elif len(variations['descricoes']) < 2:
            self.warnings.append("Recomendado ter pelo menos 2 variações de descrições")

        for i, desc in enumerate(variations.get('descricoes', [])):
            if len(desc) > self.MAX_PRIMARY_TEXT_LENGTH:
                self.errors.append(
                    f"Descrição {i+1} excede {self.MAX_PRIMARY_TEXT_LENGTH} caracteres: "
                    f"({len(desc)} caracteres)"
                )

        # Validar CTAs
        if 'ctas' not in variations or not variations['ctas']:
            self.errors.append("Pelo menos 1 CTA é necessário")

        for i, cta in enumerate(variations.get('ctas', [])):
            if cta not in self.VALID_CTAS:
                self.warnings.append(
                    f"CTA '{cta}' pode não ser válido. CTAs válidos: {', '.join(self.VALID_CTAS[:5])}..."
                )

    def _validate_audiences(self, audiences: List[Dict[str, Any]]):
        """Valida públicos-alvo"""
        if not audiences:
            self.errors.append("Pelo menos um público-alvo é necessário")
            return

        for i, audience in enumerate(audiences):
            if 'nome' not in audience:
                self.errors.append(f"Público {i+1}: Nome é obrigatório")

    def _is_valid_url(self, url: str) -> bool:
        """Verifica se URL é válida"""
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc]) and result.scheme in ['http', 'https']
        except:
            return False

    def validate_text_length(self, text: str, max_length: int, field_name: str) -> bool:
        """Valida comprimento de texto"""
        if len(text) > max_length:
            self.errors.append(
                f"{field_name} excede {max_length} caracteres: "
                f"'{text[:50]}...' ({len(text)} caracteres)"
            )
            return False
        return True

    def get_total_combinations(self, data: Dict[str, Any]) -> int:
        """Calcula total de combinações possíveis"""
        produtos = len(data.get('produtos', []))
        publicos = len(data.get('publicos', []))
        variacoes = data.get('variacoes', {})

        titulos = len(variacoes.get('titulos', []))
        descricoes = len(variacoes.get('descricoes', []))
        ctas = len(variacoes.get('ctas', []))

        total = produtos * publicos * titulos * descricoes * ctas

        if total > 500:
            self.warnings.append(
                f"Total de {total} anúncios será gerado. "
                "Considere reduzir variações para melhor gerenciamento."
            )

        return total
