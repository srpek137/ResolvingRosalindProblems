import os
from Bio import SeqIO
from Bio.Blast import NCBIWWW, NCBIXML
import pandas as pd

def read_fasta(fasta_file):
    """Read DNA sequence from FASTA file."""
    record = SeqIO.read(fasta_file, "fasta")
    return record.seq

def run_blast(sequence):
    """Run BLAST search against NCBI nucleotide database."""
    print("Running BLAST... (pode demorar alguns minutos)")
    result_handle = NCBIWWW.qblast("blastn", "nt", sequence)
    blast_records = NCBIXML.parse(result_handle)
    return blast_records

def classify_blast_results(blast_records):
    """Classify as gene or genome and check for disease association."""
    top_hits = []
    for blast_record in blast_records:
        for alignment in blast_record.alignments[:5]:  # Top 5 hits
            title = alignment.title
            length = alignment.length
            top_hits.append({'title': title, 'length': length})
    df_hits = pd.DataFrame(top_hits)
    # Classify: If length > 10000, likely genome. Else, likely gene.
    df_hits['type'] = df_hits['length'].apply(lambda x: 'genome' if x > 10000 else 'gene')
    # Disease association: Look for keywords in title
    disease_keywords = ['disease', 'cancer', 'syndrome', 'virus', 'infection']
    df_hits['disease_association'] = df_hits['title'].apply(
        lambda x: any(kw.lower() in x.lower() for kw in disease_keywords)
    )
    return df_hits

def report(df_hits):
    print("=== Top BLAST Hits ===")
    print(df_hits[['title', 'type', 'disease_association']])

if __name__ == "__main__":
    fasta_file = "sequence_mtb_HN-321.fasta"  # Troque pelo seu arquivo
    if not os.path.exists(fasta_file):
        print(f"Arquivo {fasta_file} não encontrado.")
    else:
        seq = read_fasta(fasta_file)
        blast_records = run_blast(seq)
        df_hits = classify_blast_results(blast_records)
        report(df_hits)


