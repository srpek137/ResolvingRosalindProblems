from Bio import SeqIO
import os

# Caminho para o arquivo
file_path = os.path.expanduser(r"C:\Users\ronal\Downloads/sequence.txt")

# Verifica se o arquivo existe
if not os.path.exists(file_path):
    print(f"Arquivo não encontrado: {file_path}")
    exit()

# Lê todas as sequências e concatena em uma única string
all_sequences = ""
total_seqs = 0
total_length = 0

for seq in SeqIO.parse(file_path, "fasta"):
    all_sequences += str(seq.seq).upper()  # Converte para maiúsculas e concatena
    total_seqs += 1
    total_length += len(seq)

# Análise de nucleotídeos (agregada)
a_count = all_sequences.count('A')
t_count = all_sequences.count('T')
c_count = all_sequences.count('C')
g_count = all_sequences.count('G')
other = len(all_sequences) - (a_count + t_count + c_count + g_count)

# Cálculo do conteúdo GC manualmente (sem depender de Bio.SeqUtils)
gc_content = (g_count + c_count) / len(all_sequences) * 100

# Resultados consolidados
print("\n" + "="*50)
print(f"**Análise Agregada de {total_seqs} Sequências**")
print(f"Comprimento total: {len(all_sequences)} bases")
print("\nDistribuição de Nucleotídeos:")
print(f"Adenina (A): {a_count} ({a_count/len(all_sequences)*100:.2f}%)")
print(f"Timina (T): {t_count} ({t_count/len(all_sequences)*100:.2f}%)")
print(f"Citosina (C): {c_count} ({c_count/len(all_sequences)*100:.2f}%)")
print(f"Guanina (G): {g_count} ({g_count/len(all_sequences)*100:.2f}%)")
print(f"Outros/Desconhecidos: {other} bases")
print(f"Conteúdo GC total: {gc_content:.2f}%")
print("="*50)