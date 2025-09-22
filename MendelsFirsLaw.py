import os


def mendelian_inheritance(k, m, n):
    total = k + m + n
    p_recessivo = ((n / total) * ((n - 1) / (total - 1)) * 1.0 +
                   (n / total) * (m / (total - 1)) * 0.5 +
                   (m / total) * (n / (total - 1)) * 0.5 +
                   (m / total) * ((m - 1) / (total - 1)) * 0.25)
    return round(1 - p_recessivo, 5)


# Várias tentativas de caminhos possíveis
possible_paths = [
    r"C:\Users\ronal\Downloads\mendels1law.txt",
    r"C:\Users\ronal\Downloads\rosalind_mend.txt",
    r"C:\Users\ronal\Downloads\MEND.txt",
    r"mendels1law.txt",
    r"rosalind_mend.txt"
]

for file_path in possible_paths:
    try:
        with open(file_path, 'r') as file:
            data = file.read().split()
            k = int(data[0])
            m = int(data[1])
            n = int(data[2])

        result = mendelian_inheritance(k, m, n)
        print(f"Arquivo encontrado: {file_path}")
        print(f"Resultado: {result}")
        break

    except FileNotFoundError:
        continue
else:
    print("Arquivo não encontrado em nenhum dos locais:")
    for path in possible_paths:
        print(f"  - {path}")
    print("\nDigite os números manualmente:")
    data = input().split()
    k = int(data[0])
    m = int(data[1])
    n = int(data[2])
    result = mendelian_inheritance(k, m, n)
    print(f"Resultado: {result}")