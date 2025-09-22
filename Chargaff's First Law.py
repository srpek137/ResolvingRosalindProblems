from Bio import SeqIO
from Bio.Seq import Seq
import os


def analyze_chargaff(file_path):
    # Inicializa contadores para ambas as fitas
    a_total = t_total = c_total = g_total = other_total = 0
    total_seqs = 0
    total_length = 0

    for seq in SeqIO.parse(file_path, "fasta"):
        seq_str = str(seq.seq).upper()

        # Fita original
        a_total += seq_str.count('A')
        t_total += seq_str.count('T')
        c_total += seq_str.count('C')
        g_total += seq_str.count('G')
        other_total += len(seq_str) - (
                    seq_str.count('A') + seq_str.count('T') + seq_str.count('C') + seq_str.count('G'))

        # Fita complementar
        complement = str(Seq(seq_str).complement())
        a_total += complement.count('A')
        t_total += complement.count('T')
        c_total += complement.count('C')
        g_total += complement.count('G')
        other_total += len(complement) - (
                    complement.count('A') + complement.count('T') + complement.count('C') + complement.count('G'))

        total_length += len(seq_str) * 2  # Duas fitas por sequência
        total_seqs += 1

    # Cálculos finais
    gc_content = (g_total + c_total) / total_length * 100 if total_length > 0 else 0
    ratio_at = a_total / t_total if t_total > 0 else 0
    ratio_cg = c_total / g_total if g_total > 0 else 0

    # Resultados
    print("\n" + "=" * 50)
    print(f"**Análise de Chargaff ({total_seqs} sequências, {total_length} bases totais)**")
    print("\nDistribuição de Bases (Original + Complementar):")
    print(f"Adenina (A): {a_total} ({a_total / total_length * 100:.2f}%)")
    print(f"Timina (T): {t_total} ({t_total / total_length * 100:.2f}%)")
    print(f"Citosina (C): {c_total} ({c_total / total_length * 100:.2f}%)")
    print(f"Guanina (G): {g_total} ({g_total / total_length * 100:.2f}%)")
    print(f"Outros: {other_total} bases")
    print(f"\nConteúdo GC: {gc_content:.2f}%")
    print(f"Razão A/T: {ratio_at:.4f} (Esperado: 1.0)")
    print(f"Razão C/G: {ratio_cg:.4f} (Esperado: 1.0)")
    print("=" * 50)

    # Verificação da Lei de Chargaff
    if 0.98 <= ratio_at <= 1.02 and 0.98 <= ratio_cg <= 1.02:
        print("\n✅ Lei de Chargaff válida: A ≈ T e C ≈ G (dentro de 2% de variação).")
    else:
        print("\n❌ Lei de Chargaff NÃO atendida. Possíveis causas:")
        print("- Arquivo contém DNA de fita simples (ssDNA)")
        print("- Presença de sequências não biológicas (vetores, adaptadores)")
        print("- Erros de sequenciamento/assembly")


# Uso
file_path = os.path.expanduser(r"C:\Users\ronal\Downloads/Mycoplasmoides-genitalium-strain-G37-chromosome-complete_genome.fasta")
if os.path.exists(file_path):
    analyze_chargaff(file_path)
else:
    print(f"Arquivo não encontrado: {file_path}")