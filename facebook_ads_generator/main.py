#!/usr/bin/env python3
"""
Sistema de Geração em Massa de Anúncios para Facebook Ads
Script principal CLI interativo
"""

import sys
import os
import json
from pathlib import Path

# Adicionar diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_validator import FacebookAdsValidator
from ad_generator import AdGenerator
from exporters import AdExporter
from templates import AdTemplates


class FacebookAdsGeneratorCLI:
    """CLI interativa para geração de anúncios"""

    def __init__(self):
        self.validator = FacebookAdsValidator()
        self.templates = AdTemplates()
        self.campaign_data = None
        self.generated_ads = []

    def run(self):
        """Executa o fluxo principal"""
        self.print_header()

        while True:
            self.print_menu()
            choice = input("\nEscolha uma opção: ").strip()

            if choice == '1':
                self.use_sample_data()
            elif choice == '2':
                self.load_from_json()
            elif choice == '3':
                self.interactive_input()
            elif choice == '4':
                if self.campaign_data:
                    self.generate_ads()
                else:
                    print("\n❌ Primeiro carregue ou crie dados da campanha (opções 1, 2 ou 3)")
            elif choice == '5':
                if self.generated_ads:
                    self.export_ads()
                else:
                    print("\n❌ Primeiro gere os anúncios (opção 4)")
            elif choice == '6':
                self.save_template()
            elif choice == '7':
                print("\n👋 Obrigado por usar o Facebook Ads Generator!\n")
                break
            else:
                print("\n❌ Opção inválida. Tente novamente.")

    def print_header(self):
        """Imprime cabeçalho do programa"""
        print("\n" + "="*70)
        print("🚀 SISTEMA DE GERAÇÃO EM MASSA DE ANÚNCIOS FACEBOOK ADS")
        print("="*70)
        print("\nGere centenas de anúncios personalizados automaticamente!")
        print("Exportação em CSV, JSON e HTML compatível com Facebook Ads Manager\n")

    def print_menu(self):
        """Imprime menu principal"""
        print("\n" + "-"*70)
        print("📋 MENU PRINCIPAL")
        print("-"*70)
        print("1. 📦 Usar dados de exemplo (quick start)")
        print("2. 📁 Carregar dados de arquivo JSON")
        print("3. ✏️  Inserir dados manualmente (interativo)")
        print("4. ⚙️  Gerar anúncios em massa")
        print("5. 💾 Exportar anúncios (CSV, JSON, HTML)")
        print("6. 📄 Salvar template vazio para preenchimento")
        print("7. 🚪 Sair")
        print("-"*70)

    def use_sample_data(self):
        """Usa dados de exemplo"""
        print("\n📦 Carregando dados de exemplo...")
        self.campaign_data = self.templates.get_sample_campaign_data()

        print("\n✅ Dados de exemplo carregados com sucesso!")
        self.print_campaign_summary()

        # Validar dados
        self.validate_data()

    def load_from_json(self):
        """Carrega dados de arquivo JSON"""
        print("\n📁 Carregar dados de arquivo JSON")

        # Listar arquivos JSON disponíveis
        json_files = list(Path('.').glob('**/*.json'))
        if json_files:
            print("\nArquivos JSON encontrados:")
            for i, file in enumerate(json_files, 1):
                print(f"{i}. {file}")

        filepath = input("\nDigite o caminho do arquivo JSON: ").strip()

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.campaign_data = json.load(f)

            print("\n✅ Dados carregados com sucesso!")
            self.print_campaign_summary()

            # Validar dados
            self.validate_data()

        except FileNotFoundError:
            print(f"\n❌ Arquivo não encontrado: {filepath}")
        except json.JSONDecodeError as e:
            print(f"\n❌ Erro ao ler JSON: {e}")
        except Exception as e:
            print(f"\n❌ Erro ao carregar arquivo: {e}")

    def interactive_input(self):
        """Modo interativo de entrada de dados"""
        print("\n✏️  MODO INTERATIVO - Criação de Campanha")
        print("\nVamos criar sua campanha passo a passo.\n")

        # Inicializar estrutura
        self.campaign_data = {
            "campanha": {},
            "produtos": [],
            "variacoes": {
                "titulos": [],
                "descricoes": [],
                "ctas": []
            },
            "publicos": []
        }

        # Etapa 1: Informações da campanha
        print("📊 ETAPA 1: Informações da Campanha")
        print("-" * 50)
        self.campaign_data['campanha']['nome'] = input("Nome da campanha: ").strip()
        self.campaign_data['campanha']['objetivo'] = self.select_objective()

        try:
            budget = input("Orçamento diário (R$) [opcional]: ").strip()
            if budget:
                self.campaign_data['campanha']['orcamento_diario'] = float(budget)
        except:
            pass

        # Etapa 2: Produtos
        print("\n🛍️  ETAPA 2: Produtos/Serviços")
        print("-" * 50)
        self.add_products_interactive()

        # Etapa 3: Variações criativas
        print("\n🎨 ETAPA 3: Variações Criativas")
        print("-" * 50)
        self.add_variations_interactive()

        # Etapa 4: Públicos
        print("\n🎯 ETAPA 4: Públicos-Alvo")
        print("-" * 50)
        self.add_audiences_interactive()

        print("\n✅ Configuração completa!")
        self.print_campaign_summary()

        # Validar dados
        self.validate_data()

    def select_objective(self):
        """Seleção de objetivo da campanha"""
        objectives = [
            'CONVERSIONS',
            'TRAFFIC',
            'AWARENESS',
            'ENGAGEMENT',
            'LEAD_GENERATION',
            'APP_INSTALLS',
            'VIDEO_VIEWS'
        ]

        print("\nObjetivos disponíveis:")
        for i, obj in enumerate(objectives, 1):
            print(f"{i}. {obj}")

        while True:
            try:
                choice = int(input("\nEscolha o objetivo (número): ").strip())
                if 1 <= choice <= len(objectives):
                    return objectives[choice - 1]
            except:
                pass
            print("❌ Opção inválida.")

    def add_products_interactive(self):
        """Adiciona produtos interativamente"""
        while True:
            produto = {}

            produto['id'] = input("\nID do produto (ex: prod_001): ").strip()
            produto['nome'] = input("Nome do produto: ").strip()
            produto['preco'] = input("Preço (ex: R$ 99,90): ").strip()
            produto['url'] = input("URL do produto: ").strip()

            # Benefícios
            print("\nDigite os benefícios (3-5 recomendado). Digite 'fim' para parar.")
            beneficios = []
            i = 1
            while True:
                ben = input(f"Benefício {i}: ").strip()
                if ben.lower() == 'fim':
                    break
                if ben:
                    beneficios.append(ben)
                    i += 1

            produto['beneficios'] = beneficios
            self.campaign_data['produtos'].append(produto)

            continuar = input("\nAdicionar outro produto? (s/n): ").strip().lower()
            if continuar != 's':
                break

    def add_variations_interactive(self):
        """Adiciona variações criativas interativamente"""
        # Títulos
        print("\n📝 Títulos (Headlines) - Máximo 40 caracteres")
        print("Digite pelo menos 2 variações. Digite 'fim' para parar.")
        titulos = []
        i = 1
        while True:
            titulo = input(f"Título {i} (40 chars): ").strip()
            if titulo.lower() == 'fim' and len(titulos) >= 2:
                break
            if titulo and titulo.lower() != 'fim':
                if len(titulo) <= 40:
                    titulos.append(titulo)
                    i += 1
                else:
                    print(f"❌ Título muito longo ({len(titulo)} chars). Máximo 40.")

        self.campaign_data['variacoes']['titulos'] = titulos

        # Descrições
        print("\n📝 Textos Principais - Máximo 125 caracteres")
        print("Digite pelo menos 2 variações. Digite 'fim' para parar.")
        descricoes = []
        i = 1
        while True:
            desc = input(f"Texto {i} (125 chars): ").strip()
            if desc.lower() == 'fim' and len(descricoes) >= 2:
                break
            if desc and desc.lower() != 'fim':
                if len(desc) <= 125:
                    descricoes.append(desc)
                    i += 1
                else:
                    print(f"❌ Texto muito longo ({len(desc)} chars). Máximo 125.")

        self.campaign_data['variacoes']['descricoes'] = descricoes

        # CTAs
        print("\n🔘 Call-to-Actions")
        print("CTAs populares: SHOP_NOW, LEARN_MORE, SIGN_UP, DOWNLOAD")
        ctas = []
        i = 1
        while True:
            cta = input(f"CTA {i} (ex: SHOP_NOW): ").strip().upper()
            if cta.lower() == 'FIM' and len(ctas) >= 1:
                break
            if cta and cta != 'FIM':
                ctas.append(cta)
                i += 1

        self.campaign_data['variacoes']['ctas'] = ctas

    def add_audiences_interactive(self):
        """Adiciona públicos interativamente"""
        while True:
            publico = {}

            publico['nome'] = input("\nNome do público (ex: Homens 25-45): ").strip()
            publico['descricao'] = input("Descrição do público: ").strip()

            self.campaign_data['publicos'].append(publico)

            continuar = input("\nAdicionar outro público? (s/n): ").strip().lower()
            if continuar != 's':
                break

    def validate_data(self):
        """Valida os dados carregados"""
        print("\n🔍 Validando dados...")

        is_valid, errors, warnings = self.validator.validate_all(self.campaign_data)

        if warnings:
            print("\n⚠️  AVISOS:")
            for warning in warnings:
                print(f"  • {warning}")

        if errors:
            print("\n❌ ERROS ENCONTRADOS:")
            for error in errors:
                print(f"  • {error}")
            print("\n❌ Corrija os erros antes de continuar.")
            return False
        else:
            print("\n✅ Dados validados com sucesso!")

            # Calcular total de combinações
            total = self.validator.get_total_combinations(self.campaign_data)
            print(f"\n📊 Serão gerados {total} anúncios únicos")

            return True

    def print_campaign_summary(self):
        """Imprime resumo da campanha"""
        if not self.campaign_data:
            return

        print("\n" + "="*70)
        print("📊 RESUMO DA CAMPANHA")
        print("="*70)

        campanha = self.campaign_data.get('campanha', {})
        print(f"\n📋 Nome: {campanha.get('nome', 'N/A')}")
        print(f"🎯 Objetivo: {campanha.get('objetivo', 'N/A')}")

        produtos = self.campaign_data.get('produtos', [])
        print(f"\n🛍️  Produtos: {len(produtos)}")
        for p in produtos:
            print(f"   • {p.get('nome', 'N/A')} - {p.get('preco', 'N/A')}")

        variacoes = self.campaign_data.get('variacoes', {})
        print(f"\n🎨 Variações:")
        print(f"   • Títulos: {len(variacoes.get('titulos', []))}")
        print(f"   • Descrições: {len(variacoes.get('descricoes', []))}")
        print(f"   • CTAs: {len(variacoes.get('ctas', []))}")

        publicos = self.campaign_data.get('publicos', [])
        print(f"\n🎯 Públicos: {len(publicos)}")
        for p in publicos:
            print(f"   • {p.get('nome', 'N/A')}")

        print("="*70)

    def generate_ads(self):
        """Gera todos os anúncios"""
        print("\n⚙️  GERANDO ANÚNCIOS EM MASSA...")
        print("-" * 70)

        # Criar gerador
        generator = AdGenerator(self.campaign_data)

        # Gerar anúncios
        self.generated_ads = generator.generate_all_combinations()

        print(f"\n✅ {len(self.generated_ads)} anúncios gerados com sucesso!")

        # Mostrar preview
        print("\n👀 PREVIEW - Primeiros 3 Anúncios:")
        print("-" * 70)

        preview_ads = generator.get_preview_ads(3)
        for i, ad in enumerate(preview_ads, 1):
            self.print_ad_preview(ad, i)

        # Estatísticas
        stats = generator.get_statistics()
        print("\n📊 ESTATÍSTICAS:")
        print("-" * 70)
        print(f"Total de anúncios: {stats['total_ads']}")
        print(f"Títulos únicos: {stats['unique_headlines']}")
        print(f"Textos únicos: {stats['unique_primary_texts']}")

        print("\nPor público:")
        for audience, count in stats['by_audience'].items():
            print(f"  • {audience}: {count} anúncios")

        print("\nPor produto:")
        for product, count in stats['by_product'].items():
            print(f"  • {product}: {count} anúncios")

    def print_ad_preview(self, ad, number):
        """Imprime preview de um anúncio"""
        print(f"\n📱 Anúncio #{number} - {ad['ad_id']}")
        print(f"   Campanha: {ad['campaign_name']}")
        print(f"   Público: {ad['ad_set_name']}")
        print(f"\n   📝 {ad['headline']}")
        print(f"   {ad['primary_text']}")
        print(f"\n   🔘 [{ad['call_to_action']}]")
        print(f"   🔗 {ad['website_url'][:60]}...")

    def export_ads(self):
        """Exporta anúncios para arquivos"""
        print("\n💾 EXPORTAR ANÚNCIOS")
        print("-" * 70)
        print("1. Exportar todos os formatos (CSV + JSON + HTML + Markdown)")
        print("2. Exportar apenas CSV (para Facebook Ads Manager)")
        print("3. Exportar apenas JSON (para API)")
        print("4. Exportar apenas relatório HTML")
        print("5. Exportar apenas relatório Markdown")
        print("6. Voltar")

        choice = input("\nEscolha uma opção: ").strip()

        # Criar exporter
        output_dir = os.path.join(os.path.dirname(__file__), 'output')
        exporter = AdExporter(self.generated_ads, output_dir)

        # Obter estatísticas
        generator = AdGenerator(self.campaign_data)
        generator.generated_ads = self.generated_ads
        stats = generator.get_statistics()

        try:
            if choice == '1':
                files = exporter.export_all(statistics=stats)
                print("\n✅ Arquivos exportados com sucesso:")
                for format_type, filepath in files.items():
                    print(f"   • {format_type.upper()}: {filepath}")

            elif choice == '2':
                filepath = exporter.export_to_csv()
                print(f"\n✅ CSV exportado: {filepath}")

            elif choice == '3':
                filepath = exporter.export_to_json()
                print(f"\n✅ JSON exportado: {filepath}")

            elif choice == '4':
                filepath = exporter.export_to_html(statistics=stats)
                print(f"\n✅ Relatório HTML exportado: {filepath}")

            elif choice == '5':
                filepath = exporter.export_to_markdown(statistics=stats)
                print(f"\n✅ Relatório Markdown exportado: {filepath}")

            elif choice == '6':
                return

            else:
                print("\n❌ Opção inválida")

        except Exception as e:
            print(f"\n❌ Erro ao exportar: {e}")

    def save_template(self):
        """Salva template vazio para preenchimento"""
        print("\n📄 SALVAR TEMPLATE VAZIO")

        filename = input("Nome do arquivo (default: template.json): ").strip()
        if not filename:
            filename = "template.json"

        if not filename.endswith('.json'):
            filename += '.json'

        template = self.templates.get_empty_campaign_template()

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(template, f, indent=2, ensure_ascii=False)

            print(f"\n✅ Template salvo em: {filename}")
            print("   Preencha o template e carregue via opção 2 do menu.")

        except Exception as e:
            print(f"\n❌ Erro ao salvar template: {e}")


def main():
    """Função principal"""
    try:
        cli = FacebookAdsGeneratorCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrompido pelo usuário. Até logo!\n")
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
