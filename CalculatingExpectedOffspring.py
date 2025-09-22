import os
from pathlib import Path


def calculate_expected_dominant_offspring(genotype_counts):
    """
    Calcula o número esperado de descendentes com fenótipo dominante.
    """
    offspring_per_pair = 2
    probabilities = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]

    expected_dominant = 0
    for i in range(6):
        expected_dominant += genotype_counts[i] * offspring_per_pair * probabilities[i]

    return expected_dominant


def find_rosalind_file():
    """
    Encontra o arquivo do Rosalind no diretório do script e em downloads.
    """
    # Diretórios para buscar
    search_directories = [
        Path(__file__).parent,  # Diretório do script atual
        Path.home() / "Downloads",
        Path.home() / "Desktop",
        Path.home() / "OneDrive" / "Área de Trabalho",
        Path.home() / "OneDrive" / "Desktop",
    ]

    # Padrões de nome de arquivo
    filename_patterns = [
        "rosalind_iev.txt",
        "rosalind_iev",
        "iev.txt",
        "ROSALIND_IEV.txt",
        "iev",
    ]

    # Busca em todos os diretórios
    for directory in search_directories:
        if directory.exists():
            print(f"Buscando em: {directory}")
            for pattern in filename_patterns:
                # Busca exata
                file_path = directory / pattern
                if file_path.exists():
                    print(f"Arquivo encontrado: {file_path}")
                    return file_path

                # Busca por arquivos que contenham o padrão
                for file in directory.glob(f"*{pattern}*"):
                    if file.is_file():
                        print(f"Arquivo encontrado (busca padrão): {file}")
                        return file

    return None


def solve_rosalind_iev():
    """Versão principal que resolve o problema"""
    print("Buscando arquivo do Rosalind...")

    # Tenta encontrar o arquivo automaticamente
    file_path = find_rosalind_file()

    if file_path is None:
        print("Arquivo não encontrado automaticamente.")
        print("\nPor favor, certifique-se de que:")
        print("1. O arquivo está na mesma pasta deste script")
        print("2. O arquivo tem um nome como: rosalind_iev.txt")
        print("3. Ou digite o caminho manualmente")

        # Opção para digitar o caminho manualmente
        manual_path = input("\nDigite o caminho completo do arquivo (ou Enter para sair): ").strip()
        if manual_path and os.path.exists(manual_path):
            file_path = Path(manual_path)
        else:
            print("Arquivo não encontrado. Encerrando.")
            return

    # Lê e processa o arquivo
    try:
        with open(file_path, "r", encoding='utf-8') as f:
            data = f.read().strip()
            counts = list(map(int, data.split()))

        if len(counts) != 6:
            print(f"Erro: Esperados 6 números, encontrados {len(counts)}")
            return

        # Calcula o resultado
        result = calculate_expected_dominant_offspring(counts)

        # Mostra o resultado
        print(f"\n=== RESULTADO ===")
        print(f"Contagens lidas: {counts}")
        print(f"Número esperado de descendentes dominantes: {result}")

        # Salva o resultado
        output_file = Path(__file__).parent / "resultado_iev.txt"
        with open(output_file, "w", encoding='utf-8') as f:
            f.write(str(result))
        print(f"Resultado salvo em: {output_file}")

        # Versão para colar diretamente no Rosalind
        print(f"\nPara enviar ao Rosalind, use este valor: {result}")

    except Exception as e:
        print(f"Erro ao processar o arquivo: {e}")


def list_files_in_current_directory():
    """Lista arquivos no diretório atual para ajudar a encontrar o arquivo"""
    current_dir = Path(__file__).parent
    print(f"\nArquivos no diretório atual ({current_dir}):")

    files = list(current_dir.glob("*"))
    for i, file in enumerate(files, 1):
        print(f"{i:2d}. {file.name} {'(DIR)' if file.is_dir() else ''}")

    return files


def alternative_simple_version():
    """
    Versão alternativa mais simples - use esta se a anterior não funcionar
    """
    print("\n=== VERSÃO SIMPLIFICADA ===")

    # Lista arquivos do diretório atual
    files = list_files_in_current_directory()

    # Pede ao usuário para selecionar o arquivo
    try:
        choice = input("\nDigite o número do arquivo do Rosalind (ou o nome completo): ").strip()

        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(files) and files[idx].is_file():
                filename = files[idx]
            else:
                print("Número inválido!")
                return
        else:
            filename = Path(choice)
            if not filename.exists():
                filename = Path(__file__).parent / choice

        # Processa o arquivo
        with open(filename, "r", encoding='utf-8') as f:
            data = f.read().strip()
            counts = list(map(int, data.split()))

        # Cálculo direto
        result = 2 * (counts[0] + counts[1] + counts[2] + 0.75 * counts[3] + 0.5 * counts[4])

        print(f"\nResultado: {result}")
        with open("resultado.txt", "w") as f:
            f.write(str(result))
        print("Resultado salvo em 'resultado.txt'")

    except Exception as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    print("=== Calculadora de Esperança de Descendentes Dominantes ===")
    print("Resolvendo problema Rosalind IEV\n")

    # Tenta a versão automática primeiro
    solve_rosalind_iev()

    # Se não funcionar, oferece a versão alternativa
    print("\n" + "=" * 50)
    retry = input("Deseja tentar a versão simplificada? (s/n): ").lower()
    if retry == 's':
        alternative_simple_version()