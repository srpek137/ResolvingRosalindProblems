import os
from pathlib import Path

# Tabela de massas monoisotópicas dos aminoácidos (fonte: Rosalind)
MONOISOTOPIC_MASS_TABLE = {
    'A': 71.03711,
    'C': 103.00919,
    'D': 115.02694,
    'E': 129.04259,
    'F': 147.06841,
    'G': 57.02146,
    'H': 137.05891,
    'I': 113.08406,
    'K': 128.09496,
    'L': 113.08406,
    'M': 131.04049,
    'N': 114.04293,
    'P': 97.05276,
    'Q': 128.05858,
    'R': 156.10111,
    'S': 87.03203,
    'T': 101.04768,
    'V': 99.06841,
    'W': 186.07931,
    'Y': 163.06333,
}


def calculate_protein_mass(protein_string):
    """
    Calcula a massa monoisotópica de uma proteína.

    Args:
        protein_string: String contendo a sequência de aminoácidos

    Returns:
        Massa monoisotópica total da proteína
    """
    total_mass = 0.0

    for amino_acid in protein_string:
        if amino_acid in MONOISOTOPIC_MASS_TABLE:
            total_mass += MONOISOTOPIC_MASS_TABLE[amino_acid]
        else:
            print(f"Aviso: Aminoácido '{amino_acid}' não reconhecido. Ignorando.")

    return total_mass


def find_rosalind_file(filename_patterns=None):
    """
    Encontra automaticamente o arquivo do Rosalind.
    """
    if filename_patterns is None:
        filename_patterns = [
            "rosalind_prtm.txt",
            "rosalind_prtm",
            "prtm.txt",
            "PRTM.txt",
            "prtm",
        ]

    # Diretórios para buscar
    search_directories = [
        Path(__file__).parent,  # Diretório do script
        Path.home() / "Downloads",
        Path.home() / "Desktop",
        Path.home() / "OneDrive" / "Área de Trabalho",
        Path.home() / "OneDrive" / "Desktop",
        Path.cwd(),  # Diretório de trabalho atual
    ]

    for directory in search_directories:
        if directory.exists():
            for pattern in filename_patterns:
                # Busca exata
                file_path = directory / pattern
                if file_path.exists():
                    return file_path

                # Busca por padrão
                for file in directory.glob(f"*{pattern}*"):
                    if file.is_file():
                        return file

    return None


def read_protein_sequence(file_path):
    """
    Lê a sequência proteica do arquivo.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read().strip()

            # Remove possíveis quebras de linha e espaços
            protein_sequence = content.replace('\n', '').replace(' ', '')

            return protein_sequence
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return None


def manual_file_selection():
    """
    Permite seleção manual do arquivo.
    """
    current_dir = Path(__file__).parent
    print(f"\nArquivos no diretório atual ({current_dir}):")

    # Lista arquivos de texto
    text_files = list(current_dir.glob("*.txt"))
    if not text_files:
        print("Nenhum arquivo .txt encontrado.")
        all_files = list(current_dir.glob("*"))
        for i, file in enumerate(all_files, 1):
            print(f"{i:2d}. {file.name} {'(DIR)' if file.is_dir() else ''}")
        files = all_files
    else:
        for i, file in enumerate(text_files, 1):
            print(f"{i:2d}. {file.name}")
        files = text_files

    if files:
        try:
            choice = input("\nDigite o número do arquivo ou o nome completo: ").strip()

            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(files):
                    return files[idx]
                else:
                    print("Número inválido!")
            else:
                file_path = current_dir / choice
                if file_path.exists():
                    return file_path
                else:
                    print("Arquivo não encontrado!")
        except ValueError:
            print("Entrada inválida!")

    return None


def main():
    """
    Função principal do programa.
    """
    print("=== Calculadora de Massa Proteica ===")
    print("Problema Rosalind: Calculating Protein Mass (PRTM)\n")

    # Tenta encontrar o arquivo automaticamente
    file_path = find_rosalind_file()

    if file_path:
        print(f"Arquivo encontrado: {file_path}")
    else:
        print("Arquivo não encontrado automaticamente.")
        print("\nVamos tentar seleção manual...")
        file_path = manual_file_selection()

    if not file_path:
        # Última opção: digitar a sequência manualmente
        print("\nDigite a sequência proteica manualmente:")
        protein_sequence = input("Sequência: ").strip().upper()

        if protein_sequence:
            mass = calculate_protein_mass(protein_sequence)
            display_results(protein_sequence, mass, "entrada manual")
            return
        else:
            print("Nenhuma sequência fornecida. Encerrando.")
            return

    # Lê e processa o arquivo
    protein_sequence = read_protein_sequence(file_path)

    if protein_sequence:
        # Calcula a massa
        mass = calculate_protein_mass(protein_sequence)

        # Exibe resultados
        display_results(protein_sequence, mass, file_path.name)

        # Salva o resultado
        save_result(mass, file_path)
    else:
        print("Não foi possível ler a sequência proteica do arquivo.")


def display_results(sequence, mass, source):
    """
    Exibe os resultados de forma organizada.
    """
    print(f"\n{'=' * 50}")
    print("RESULTADOS")
    print(f"{'=' * 50}")
    print(f"Fonte: {source}")
    print(f"Sequência: {sequence[:50]}{'...' if len(sequence) > 50 else ''}")
    print(f"Tamanho da proteína: {len(sequence)} aminoácidos")
    print(f"{'=' * 50}")
    print(f"Massa monoisotópica total: {mass:.6f}")
    print(f"Massa (arredondada): {mass:.3f}")
    print(f"{'=' * 50}")


def save_result(mass, original_file_path):
    """
    Salva o resultado em um arquivo.
    """
    output_filename = "resultado_prtm.txt"

    try:
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(f"{mass:.6f}")

        print(f"\nResultado salvo em: {output_filename}")
        print(f"Valor para o Rosalind: {mass:.6f}")

        # Também salva em um formato mais legível
        with open("resultado_detalhado.txt", 'w', encoding='utf-8') as f:
            f.write(f"=== Cálculo de Massa Proteica ===\n")
            f.write(f"Massa monoisotópica: {mass:.6f}\n")
            f.write(f"Massa (3 decimais): {mass:.3f}\n")

        print("Resultado detalhado salvo em: resultado_detalhado.txt")

    except Exception as e:
        print(f"Erro ao salvar resultado: {e}")


def validate_amino_acids(sequence):
    """
    Valida se todos os aminoácidos na sequência são reconhecidos.
    """
    valid_aa = set(MONOISOTOPIC_MASS_TABLE.keys())
    sequence_aa = set(sequence)

    unknown_aa = sequence_aa - valid_aa
    if unknown_aa:
        print(f"Aviso: Aminoácidos não reconhecidos: {unknown_aa}")
        return False
    return True


# Versão rápida para uso direto
def quick_solve():
    """
    Versão rápida para quando você sabe o nome do arquivo.
    """
    try:
        # Tenta ler o arquivo diretamente
        with open("rosalind_prtm.txt", "r") as f:
            sequence = f.read().strip().replace('\n', '')

        mass = calculate_protein_mass(sequence)
        print(f"{mass:.6f}")

        # Salva o resultado
        with open("output_prtm.txt", "w") as f:
            f.write(f"{mass:.6f}")

        return mass
    except FileNotFoundError:
        print("Arquivo 'rosalind_prtm.txt' não encontrado no diretório atual.")
        return None


if __name__ == "__main__":
    # Verifica se há argumentos de linha de comando
    import sys

    if len(sys.argv) > 1:
        # Modo linha de comando: python script.py arquivo.txt
        file_path = Path(sys.argv[1])
        if file_path.exists():
            sequence = read_protein_sequence(file_path)
            if sequence:
                mass = calculate_protein_mass(sequence)
                print(f"{mass:.6f}")
            else:
                print("Erro ao ler o arquivo.")
        else:
            print(f"Arquivo {sys.argv[1]} não encontrado.")
    else:
        # Modo interativo
        main()