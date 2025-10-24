"""
Módulo de Templates para Anúncios do Facebook
Fornece templates prontos e exemplos de copy
"""

from typing import List, Dict


class AdTemplates:
    """Templates e exemplos de copy para anúncios"""

    @staticmethod
    def get_headline_templates() -> List[str]:
        """
        Retorna templates de títulos (headlines)
        Máximo 40 caracteres
        """
        return [
            "{{produto_nome}} com {{preco}}",
            "Descubra {{produto_nome}}",
            "{{produto_nome}} - Oferta Especial",
            "Aproveite: {{produto_nome}}",
            "{{beneficio_1}} garantido",
            "Compre {{produto_nome}} Hoje",
            "{{produto_nome}} em Promoção",
            "Não perca: {{produto_nome}}",
            "{{produto_nome}} - Frete Grátis",
            "Novidade: {{produto_nome}}"
        ]

    @staticmethod
    def get_primary_text_templates() -> List[str]:
        """
        Retorna templates de texto principal
        Máximo 125 caracteres
        """
        return [
            "🎯 {{produto_nome}} com {{preco}}! {{beneficio_1}}. Aproveite enquanto durar o estoque!",
            "Está buscando {{produto_nome}}? Temos a solução perfeita para você. {{beneficio_1}}. Confira!",
            "✨ PROMOÇÃO: {{produto_nome}} por apenas {{preco}}. {{beneficio_1}}. Corre que é por tempo limitado!",
            "Você precisa conhecer {{produto_nome}}. {{beneficio_1}} e {{beneficio_2}}. Clique e saiba mais!",
            "🔥 OFERTA IMPERDÍVEL: {{produto_nome}} com desconto especial. {{beneficio_1}}. Não perca!",
            "{{beneficio_1}}? Sim! Com {{produto_nome}} você consegue. Apenas {{preco}}. Garanta já o seu!",
            "Milhares de pessoas já aproveitaram {{produto_nome}}. {{beneficio_1}}. Seja o próximo!",
            "{{produto_nome}} mudou a vida de muita gente. {{beneficio_1}}. Experimente você também!",
            "Solução completa em {{produto_nome}}. {{beneficio_1}} e muito mais. Confira agora!",
            "Exclusivo: {{produto_nome}} com {{preco}} especial. {{beneficio_1}}. Clique e aproveite!"
        ]

    @staticmethod
    def get_description_templates() -> List[str]:
        """
        Retorna templates de descrição
        Máximo 30 caracteres
        """
        return [
            "Aproveite a oferta",
            "Clique e saiba mais",
            "Oferta por tempo limitado",
            "Confira agora",
            "Desconto especial",
            "Frete grátis hoje",
            "Estoque limitado",
            "Compre já",
            "Ver detalhes",
            "Garanta o seu"
        ]

    @staticmethod
    def get_sample_campaign_data() -> Dict:
        """
        Retorna dados de exemplo de uma campanha completa
        """
        return {
            "campanha": {
                "nome": "Campanha Verão 2024",
                "objetivo": "CONVERSIONS",
                "orcamento_diario": 100.00,
                "duracao_dias": 30
            },
            "produtos": [
                {
                    "id": "prod_001",
                    "nome": "Tênis Esportivo Premium",
                    "preco": "R$ 199,90",
                    "beneficios": [
                        "Conforto extremo",
                        "Entrega rápida",
                        "Garantia de 1 ano"
                    ],
                    "url": "https://www.exemplo.com/tenis-esportivo-premium"
                },
                {
                    "id": "prod_002",
                    "nome": "Mochila Executiva",
                    "preco": "R$ 149,90",
                    "beneficios": [
                        "Compartimento para notebook",
                        "Impermeável",
                        "Design moderno"
                    ],
                    "url": "https://www.exemplo.com/mochila-executiva"
                }
            ],
            "variacoes": {
                "titulos": [
                    "Tênis Esportivo Premium com R$ 199,90",
                    "Conforto extremo para seus pés",
                    "Tênis Premium - Oferta Especial",
                    "Aproveite: Tênis Esportivo",
                    "Mochila Executiva em Promoção"
                ],
                "descricoes": [
                    "🎯 Tênis Esportivo Premium por R$ 199,90! Conforto extremo para treinos. Aproveite frete grátis!",
                    "Está buscando tênis de qualidade? Conforto extremo e design único. Entrega rápida. Confira!",
                    "✨ PROMOÇÃO: Tênis Esportivo por apenas R$ 199,90. Garantia de 1 ano. Corre!",
                    "🔥 Mochila Executiva com R$ 149,90! Compartimento para notebook. Design moderno!",
                    "Exclusivo: Mochila impermeável com desconto. Compartimento para notebook. Clique já!"
                ],
                "ctas": [
                    "SHOP_NOW",
                    "LEARN_MORE",
                    "SIGN_UP"
                ]
            },
            "publicos": [
                {
                    "nome": "Esportistas 25-45",
                    "descricao": "Pessoas interessadas em esportes e fitness, 25-45 anos"
                },
                {
                    "nome": "Profissionais Urbanos",
                    "descricao": "Profissionais urbanos que buscam praticidade e estilo"
                }
            ]
        }

    @staticmethod
    def get_empty_campaign_template() -> Dict:
        """
        Retorna template vazio para preenchimento
        """
        return {
            "campanha": {
                "nome": "",
                "objetivo": "CONVERSIONS",
                "orcamento_diario": 0.0
            },
            "produtos": [
                {
                    "id": "",
                    "nome": "",
                    "preco": "",
                    "beneficios": ["", "", ""],
                    "url": ""
                }
            ],
            "variacoes": {
                "titulos": ["", "", "", "", ""],
                "descricoes": ["", "", "", "", ""],
                "ctas": ["SHOP_NOW", "LEARN_MORE"]
            },
            "publicos": [
                {
                    "nome": "",
                    "descricao": ""
                }
            ]
        }

    @staticmethod
    def get_headline_examples_by_category() -> Dict[str, List[str]]:
        """
        Retorna exemplos de headlines por categoria
        """
        return {
            "urgencia": [
                "Últimas Unidades Disponíveis!",
                "Oferta Expira em 24h",
                "Aproveite Hoje Mesmo",
                "Só Hoje: Desconto Especial"
            ],
            "beneficio": [
                "Transforme Sua Rotina Hoje",
                "Solução Completa Para Você",
                "Qualidade Premium Garantida",
                "Resultados em 30 Dias"
            ],
            "preco": [
                "A Partir de R$ 99,90",
                "Menos de R$ 10 por Dia",
                "Desconto de até 50% OFF",
                "Preço Imbatível"
            ],
            "curiosidade": [
                "Você Precisa Ver Isso",
                "Descoberta Revolucionária",
                "O Segredo Revelado",
                "Novidade Exclusiva"
            ],
            "social_proof": [
                "5 Mil Clientes Satisfeitos",
                "Avaliação 4.9 Estrelas",
                "Marca Líder no Brasil",
                "Escolha de Especialistas"
            ]
        }

    @staticmethod
    def get_cta_recommendations() -> Dict[str, str]:
        """
        Retorna recomendações de uso para cada tipo de CTA
        """
        return {
            "SHOP_NOW": "Use para e-commerce e vendas diretas",
            "LEARN_MORE": "Use para conteúdo educacional ou produtos complexos",
            "SIGN_UP": "Use para cadastros, newsletters, webinars",
            "DOWNLOAD": "Use para apps, e-books, materiais gratuitos",
            "BOOK_NOW": "Use para serviços com agendamento (salões, consultas)",
            "CONTACT_US": "Use para serviços B2B ou personalizados",
            "GET_QUOTE": "Use para orçamentos e cotações",
            "SUBSCRIBE": "Use para assinaturas e serviços recorrentes",
            "APPLY_NOW": "Use para vagas de emprego ou programas",
            "GET_OFFER": "Use para promoções especiais",
            "CALL_NOW": "Use para serviços urgentes ou atendimento telefônico",
            "MESSAGE_PAGE": "Use para incentivar conversas via Messenger",
            "WATCH_MORE": "Use para vídeos e conteúdo visual",
            "NO_BUTTON": "Use quando o anúncio não precisa de ação direta"
        }
