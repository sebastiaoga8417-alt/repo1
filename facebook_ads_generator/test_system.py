#!/usr/bin/env python3
"""
Script de teste automatizado para o sistema de geração de anúncios
"""

import sys
import os
import json

# Adicionar diretório src ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data_validator import FacebookAdsValidator
from ad_generator import AdGenerator
from exporters import AdExporter
from templates import AdTemplates


def test_validation():
    """Testa módulo de validação"""
    print("\n" + "="*70)
    print("TESTE 1: Validação de Dados")
    print("="*70)

    validator = FacebookAdsValidator()
    templates = AdTemplates()

    # Carregar dados de exemplo
    sample_data = templates.get_sample_campaign_data()

    # Validar
    is_valid, errors, warnings = validator.validate_all(sample_data)

    print(f"\n✅ Validação: {'PASSOU' if is_valid else 'FALHOU'}")
    print(f"   Erros: {len(errors)}")
    print(f"   Avisos: {len(warnings)}")

    if errors:
        print("\nErros encontrados:")
        for error in errors:
            print(f"  ❌ {error}")

    if warnings:
        print("\nAvisos encontrados:")
        for warning in warnings:
            print(f"  ⚠️  {warning}")

    # Calcular combinações
    total = validator.get_total_combinations(sample_data)
    print(f"\n📊 Total de combinações: {total}")

    return is_valid


def test_generation():
    """Testa geração de anúncios"""
    print("\n" + "="*70)
    print("TESTE 2: Geração de Anúncios")
    print("="*70)

    templates = AdTemplates()
    sample_data = templates.get_sample_campaign_data()

    # Criar gerador
    generator = AdGenerator(sample_data)

    # Gerar anúncios
    ads = generator.generate_all_combinations()

    print(f"\n✅ Anúncios gerados: {len(ads)}")

    # Verificar primeiro anúncio
    if ads:
        first_ad = ads[0]
        print("\nPrimeiro anúncio gerado:")
        print(f"  ID: {first_ad['ad_id']}")
        print(f"  Nome: {first_ad['ad_name']}")
        print(f"  Título: {first_ad['headline']}")
        print(f"  Texto: {first_ad['primary_text'][:80]}...")
        print(f"  CTA: {first_ad['call_to_action']}")
        print(f"  URL: {first_ad['website_url'][:60]}...")

    # Estatísticas
    stats = generator.get_statistics()
    print("\n📊 Estatísticas:")
    print(f"  Total: {stats['total_ads']}")
    print(f"  Títulos únicos: {stats['unique_headlines']}")
    print(f"  Textos únicos: {stats['unique_primary_texts']}")

    return len(ads) > 0, ads


def test_export(ads):
    """Testa exportação"""
    print("\n" + "="*70)
    print("TESTE 3: Exportação de Arquivos")
    print("="*70)

    output_dir = os.path.join(os.path.dirname(__file__), 'output')
    exporter = AdExporter(ads, output_dir)

    # Criar dados de estatísticas
    templates = AdTemplates()
    sample_data = templates.get_sample_campaign_data()
    generator = AdGenerator(sample_data)
    generator.generated_ads = ads
    stats = generator.get_statistics()

    # Exportar todos os formatos
    try:
        files = exporter.export_all(base_filename="test_ads", statistics=stats)

        print("\n✅ Arquivos exportados com sucesso:")
        for format_type, filepath in files.items():
            file_exists = os.path.exists(filepath)
            file_size = os.path.getsize(filepath) if file_exists else 0
            status = "✅" if file_exists else "❌"
            print(f"  {status} {format_type.upper()}: {filepath} ({file_size} bytes)")

        return all(os.path.exists(f) for f in files.values())

    except Exception as e:
        print(f"\n❌ Erro ao exportar: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_example_json():
    """Testa arquivo de exemplo JSON"""
    print("\n" + "="*70)
    print("TESTE 4: Validação do Arquivo de Exemplo")
    print("="*70)

    example_file = os.path.join(
        os.path.dirname(__file__),
        'examples',
        'campanha_exemplo.json'
    )

    if not os.path.exists(example_file):
        print(f"\n❌ Arquivo de exemplo não encontrado: {example_file}")
        return False

    try:
        with open(example_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        print(f"\n✅ Arquivo carregado: {example_file}")

        # Validar
        validator = FacebookAdsValidator()
        is_valid, errors, warnings = validator.validate_all(data)

        print(f"\n✅ Validação: {'PASSOU' if is_valid else 'FALHOU'}")

        if errors:
            print("\nErros:")
            for error in errors:
                print(f"  ❌ {error}")

        if warnings:
            print("\nAvisos:")
            for warning in warnings:
                print(f"  ⚠️  {warning}")

        # Calcular combinações
        total = validator.get_total_combinations(data)
        print(f"\n📊 Anúncios que seriam gerados: {total}")

        return is_valid

    except Exception as e:
        print(f"\n❌ Erro: {e}")
        return False


def test_variable_replacement():
    """Testa substituição de variáveis"""
    print("\n" + "="*70)
    print("TESTE 5: Substituição de Variáveis Dinâmicas")
    print("="*70)

    templates = AdTemplates()
    sample_data = templates.get_sample_campaign_data()

    generator = AdGenerator(sample_data)

    # Testar substituição
    produto = sample_data['produtos'][0]
    publico = sample_data['publicos'][0]

    test_cases = [
        "{{produto_nome}} com {{preco}}",
        "{{beneficio_1}} garantido",
        "Aproveite {{produto_nome}} para {{publico}}"
    ]

    print("\n✅ Testando substituição de variáveis:")

    for template in test_cases:
        result = generator._replace_variables(template, produto, publico)
        print(f"\n  Template: {template}")
        print(f"  Resultado: {result}")

        # Verificar se ainda há variáveis não substituídas
        has_unresolved = "{{" in result
        status = "❌" if has_unresolved else "✅"
        print(f"  Status: {status}")

    return True


def run_all_tests():
    """Executa todos os testes"""
    print("\n" + "#"*70)
    print("# EXECUTANDO BATERIA DE TESTES DO FACEBOOK ADS GENERATOR")
    print("#"*70)

    results = []

    # Teste 1: Validação
    results.append(("Validação", test_validation()))

    # Teste 2: Geração
    generation_ok, ads = test_generation()
    results.append(("Geração", generation_ok))

    # Teste 3: Exportação
    if generation_ok and ads:
        results.append(("Exportação", test_export(ads)))
    else:
        results.append(("Exportação", False))

    # Teste 4: Arquivo de exemplo
    results.append(("Arquivo Exemplo", test_example_json()))

    # Teste 5: Substituição de variáveis
    results.append(("Variáveis", test_variable_replacement()))

    # Resumo
    print("\n" + "="*70)
    print("RESUMO DOS TESTES")
    print("="*70)

    all_passed = True
    for name, passed in results:
        status = "✅ PASSOU" if passed else "❌ FALHOU"
        print(f"{status} - {name}")
        if not passed:
            all_passed = False

    print("\n" + "="*70)
    if all_passed:
        print("✅ TODOS OS TESTES PASSARAM!")
    else:
        print("❌ ALGUNS TESTES FALHARAM")
    print("="*70 + "\n")

    return all_passed


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
