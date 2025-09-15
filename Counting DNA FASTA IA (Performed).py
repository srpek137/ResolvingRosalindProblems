from Bio import SeqIO
import os

def analyze_large_fasta(file_path):
    # Inicializa contadores
    a_total = t_total = c_total = g_total = other_total = 0
    total_seqs = 0
    total_length = 0

    # Processa cada sequência individualmente
    for seq in SeqIO.parse(file_path, "fasta"):
        seq_str = str(seq.seq).upper()  # Converte para maiúsculas
        a_total += seq_str.count('A')
        t_total += seq_str.count('T')
        c_total += seq_str.count('C')
        g_total += seq_str.count('G')
        other_total += len(seq_str) - (seq_str.count('A') + seq_str.count('T') + seq_str.count('C') + seq_str.count('G'))
        total_length += len(seq_str)
        total_seqs += 1

    # Calcula o conteúdo GC
    gc_content = (g_total + c_total) / total_length * 100 if total_length > 0 else 0

    # Exibe resultados consolidados
    print("\n" + "="*50)
    print(f"**Análise Agregada de {total_seqs} Sequências**")
    print(f"Comprimento total: {total_length} bases")
    print("\nDistribuição de Nucleotídeos:")
    print(f"Adenina (A): {a_total} ({a_total/total_length*100:.2f}%)")
    print(f"Timina (T): {t_total} ({t_total/total_length*100:.2f}%)")
    print(f"Citosina (C): {c_total} ({c_total/total_length*100:.2f}%)")
    print(f"Guanina (G): {g_total} ({g_total/total_length*100:.2f}%)")
    print(f"Outros/Desconhecidos: {other_total} bases")
    print(f"Conteúdo GC total: {gc_content:.2f}%")
    print("="*50)

# Uso
file_path = os.path.expanduser(r"C:\Users\ronal\Downloads/sequence_mtb_HN-321.txt")
if os.path.exists(file_path):
    analyze_large_fasta(file_path)
else:
    print(f"Arquivo não encontrado: {file_path}")