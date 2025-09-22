import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import re
import math
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageTk
import numpy as np


class Molecular3DVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("🔬 Molecular 3D Structure Visualizer")
        self.root.geometry("1400x900")

        self.sequences = []
        self.current_structure = None
        self.temp_files = []

        self.setup_ui()

    def setup_ui(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Título
        title_label = tk.Label(main_frame, text="🧬 3D MOLECULAR STRUCTURE VISUALIZER",
                               font=("Arial", 18, "bold"), bg="#2c3e50", fg="white")
        title_label.pack(pady=15)

        # Frame de arquivo
        file_frame = ttk.LabelFrame(main_frame, text="📁 Input Sequence", padding="10")
        file_frame.pack(fill=tk.X, pady=10, padx=10)

        self.file_path = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.file_path, width=60).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="Browse FASTA/TXT", command=self.browse_file).pack(side=tk.LEFT, padx=5)
        ttk.Button(file_frame, text="Load", command=self.load_file).pack(side=tk.LEFT, padx=5)

        # Frame de visualização
        viz_frame = ttk.LabelFrame(main_frame, text="🔬 3D Visualization", padding="10")
        viz_frame.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)

        # Canvas para visualização
        self.canvas = tk.Canvas(viz_frame, bg="black", relief=tk.SUNKEN, bd=2)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Frame de controles
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=10, padx=10)

        # Tipo de visualização
        ttk.Label(control_frame, text="View:").pack(side=tk.LEFT)
        self.view_type = ttk.Combobox(control_frame, values=["Cartoon", "Sticks", "Spheres", "Surface", "Ribbon"])
        self.view_type.set("Cartoon")
        self.view_type.pack(side=tk.LEFT, padx=5)

        # Botões de ação
        ttk.Button(control_frame, text="Generate 3D", command=self.generate_3d).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Open in PyMOL", command=self.open_pymol).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Save PDB", command=self.save_pdb).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Export Image", command=self.export_image).pack(side=tk.LEFT, padx=5)

        # Status
        self.status_var = tk.StringVar(value="Ready")
        status_label = tk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_label.pack(fill=tk.X, side=tk.BOTTOM)

        # Texto inicial no canvas
        self.canvas.create_text(400, 300,
                                text="Load a sequence file to generate 3D molecular structure\n\nFASTA/TXT → 3D DNA/Protein",
                                fill="white", font=("Arial", 14), justify=tk.CENTER)

    def browse_file(self):
        filetypes = [("FASTA/TXT", "*.fasta *.fa *.txt"), ("All files", "*.*")]
        filename = filedialog.askopenfilename(filetypes=filetypes)
        if filename:
            self.file_path.set(filename)

    def load_file(self):
        try:
            with open(self.file_path.get(), 'r') as f:
                content = f.read()

            self.sequences = self.parse_sequences(content)
            self.status_var.set(f"Loaded {len(self.sequences)} sequences")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")

    def parse_sequences(self, content):
        sequences = []
        # Parse FASTA format
        fasta_blocks = re.findall(r'>([^\n]+)\n([A-Za-z\n]+)', content)
        for header, seq in fasta_blocks:
            clean_seq = re.sub(r'[^A-Za-z]', '', seq.upper())
            if len(clean_seq) > 0:
                sequences.append({
                    'header': header.strip(),
                    'sequence': clean_seq,
                    'type': self.detect_sequence_type(clean_seq),
                    'length': len(clean_seq)
                })
        return sequences

    def detect_sequence_type(self, sequence):
        dna_bases = set('ATCG')
        protein_bases = set('ARNDCQEGHILKMFPSTWYV')

        dna_count = sum(1 for c in sequence if c in dna_bases)
        protein_count = sum(1 for c in sequence if c in protein_bases)

        if dna_count / len(sequence) > 0.8:
            return 'dna'
        elif protein_count / len(sequence) > 0.7:
            return 'protein'
        return 'unknown'

    def generate_3d(self):
        if not self.sequences:
            messagebox.showwarning("Warning", "Please load a sequence file first")
            return

        sequence = self.sequences[0]
        if sequence['type'] == 'dna':
            self.generate_dna_structure(sequence)
        else:
            self.generate_protein_structure(sequence)

    def generate_dna_structure(self, sequence):
        """Gera estrutura 3D realista de DNA"""
        self.status_var.set("Generating DNA double helix...")

        # Criar imagem 3D da dupla hélice
        width, height = 800, 600
        img = Image.new('RGB', (width, height), 'black')
        draw = ImageDraw.Draw(img)

        # Desenhar dupla hélice com geometria realista
        center_x, center_y = width // 2, height // 2
        helix_radius = 150
        turns = 10
        bases = sequence['sequence'][:100]  # Usar primeiras 100 bases

        # Desenhar backbone das fitas
        for i in range(360 * turns):
            angle = math.radians(i)
            progress = i / (360 * turns)

            # Posição na hélice
            z = progress * 300 - 150
            x1 = center_x + helix_radius * math.cos(angle)
            y1 = center_y + helix_radius * math.sin(angle)
            x2 = center_x + helix_radius * math.cos(angle + math.pi)
            y2 = center_y + helix_radius * math.sin(angle + math.pi)

            # Desenhar backbone
            draw.ellipse([x1 - 2, y1 - 2, x1 + 2, y1 + 2], fill='lightblue')
            draw.ellipse([x2 - 2, y2 - 2, x2 + 2, y2 + 2], fill='lightcoral')

            # Desenhar pares de bases
            if i % 36 == 0 and i // 36 < len(bases):
                base = bases[i // 36]
                base_color = self.get_base_color(base)
                draw.line([x1, y1, x2, y2], fill=base_color, width=2)
                draw.ellipse([(x1 + x2) / 2 - 3, (y1 + y2) / 2 - 3, (x1 + x2) / 2 + 3, (y1 + y2) / 2 + 3],
                             fill=base_color)

        # Adicionar informações
        draw.text((20, 20), f"DNA Double Helix: {sequence['header']}", fill='white')
        draw.text((20, 40), f"Length: {sequence['length']} bases", fill='white')
        draw.text((20, 60), f"GC Content: {self.calculate_gc_content(sequence['sequence']):.1f}%", fill='white')

        # Exibir imagem
        self.display_image(img)
        self.status_var.set("DNA structure generated")

    def generate_protein_structure(self, sequence):
        """Gera estrutura 3D realista de proteína"""
        self.status_var.set("Generating protein 3D structure...")

        width, height = 800, 600
        img = Image.new('RGB', (width, height), 'black')
        draw = ImageDraw.Draw(img)

        center_x, center_y = width // 2, height // 2
        protein_seq = sequence['sequence'][:50]  # Primeiros 50 aminoácidos

        # Desenhar estrutura proteica com alpha-hélices e folhas beta
        for i, aa in enumerate(protein_seq):
            # Posição na cadeia
            x = 100 + i * 12
            y = center_y + math.sin(i * 0.3) * 50

            # Cor baseada no aminoácido
            color = self.get_amino_acid_color(aa)

            # Desenhar aminoácido
            draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=color)

            # Conectar aminoácidos
            if i > 0:
                prev_x = 100 + (i - 1) * 12
                prev_y = center_y + math.sin((i - 1) * 0.3) * 50
                draw.line([prev_x, prev_y, x, y], fill='white', width=2)

        # Adicionar elementos de estrutura secundária
        self.draw_secondary_structure(draw, protein_seq, center_x, center_y)

        # Informações
        draw.text((20, 20), f"Protein: {sequence['header']}", fill='white')
        draw.text((20, 40), f"Length: {sequence['length']} amino acids", fill='white')
        draw.text((20, 60), f"Sequence: {protein_seq[:20]}...", fill='white')

        # Legenda
        self.draw_protein_legend(draw, width, height)

        self.display_image(img)
        self.status_var.set("Protein structure generated")

    def draw_secondary_structure(self, draw, sequence, center_x, center_y):
        """Desenha elementos de estrutura secundária"""
        # Alpha-hélices
        for i in range(0, len(sequence) - 10, 15):
            if i + 10 < len(sequence):
                self.draw_alpha_helix(draw, sequence[i:i + 10], center_x - 200, center_y - 100 + i * 2)

        # Folhas beta
        for i in range(5, len(sequence) - 5, 12):
            if i + 5 < len(sequence):
                self.draw_beta_sheet(draw, sequence[i:i + 5], center_x + 200, center_y - 100 + i * 2)

    def draw_alpha_helix(self, draw, segment, x, y):
        """Desenha uma alpha-hélice"""
        for i, aa in enumerate(segment):
            helix_x = x + math.cos(i * 0.8) * 20
            helix_y = y + i * 8 + math.sin(i * 0.8) * 5
            color = self.get_amino_acid_color(aa)
            draw.ellipse([helix_x - 3, helix_y - 3, helix_x + 3, helix_y + 3], fill=color)

    def draw_beta_sheet(self, draw, segment, x, y):
        """Desenha uma folha beta"""
        for i, aa in enumerate(segment):
            sheet_x = x + i * 10
            sheet_y = y + math.sin(i * 1.5) * 15
            color = self.get_amino_acid_color(aa)
            draw.rectangle([sheet_x - 4, sheet_y - 4, sheet_x + 4, sheet_y + 4], fill=color)
            if i > 0:
                draw.line([sheet_x - 10, y + math.sin((i - 1) * 1.5) * 15, sheet_x, sheet_y], fill='white')

    def get_base_color(self, base):
        """Retorna cor para base de DNA"""
        colors = {
            'A': '#FF6B6B',  # Adenina - Vermelho
            'T': '#4ECDC4',  # Timina - Turquesa
            'C': '#45B7D1',  # Citosina - Azul
            'G': '#F9A602',  # Guanina - Amarelo
            'N': '#CCCCCC'  # Desconhecido
        }
        return colors.get(base, '#CCCCCC')

    def get_amino_acid_color(self, aa):
        """Retorna cor baseada nas propriedades do aminoácido"""
        # Grupos por propriedade
        hydrophobic = ['A', 'V', 'L', 'I', 'M', 'F', 'W', 'P']
        polar = ['S', 'T', 'N', 'Q']
        acidic = ['D', 'E']
        basic = ['K', 'R', 'H']
        special = ['C', 'G', 'Y']

        if aa in hydrophobic:
            return '#3498DB'  # Azul
        elif aa in polar:
            return '#27AE60'  # Verde
        elif aa in acidic:
            return '#E74C3C'  # Vermelho
        elif aa in basic:
            return '#9B59B6'  # Roxo
        elif aa in special:
            return '#F39C12'  # Laranja
        return '#BDC3C7'  # Cinza

    def draw_protein_legend(self, draw, width, height):
        """Desenha legenda de cores para proteína"""
        groups = [
            ('Hydrophobic', '#3498DB'),
            ('Polar', '#27AE60'),
            ('Acidic', '#E74C3C'),
            ('Basic', '#9B59B6'),
            ('Special', '#F39C12')
        ]

        for i, (name, color) in enumerate(groups):
            y_pos = height - 120 + i * 20
            draw.rectangle([width - 150, y_pos, width - 130, y_pos + 15], fill=color)
            draw.text((width - 125, y_pos), name, fill='white')

    def calculate_gc_content(self, sequence):
        """Calcula conteúdo GC"""
        gc = sequence.count('G') + sequence.count('C')
        return (gc / len(sequence)) * 100 if sequence else 0

    def display_image(self, img):
        """Exibe a imagem no canvas"""
        self.canvas.delete("all")
        photo = ImageTk.PhotoImage(img)
        self.canvas.image = photo  # Manter referência
        self.canvas.create_image(400, 300, image=photo)

    def open_pymol(self):
        """Abre a estrutura no PyMOL"""
        if not self.sequences:
            messagebox.showwarning("Warning", "No sequence loaded")
            return

        try:
            # Gerar arquivo PDB temporário
            pdb_content = self.generate_pdb_file()
            temp_file = self.create_temp_file(pdb_content, ".pdb")

            # Abrir no PyMOL
            subprocess.Popen(["pymol", temp_file])
            self.status_var.set("Opened in PyMOL")

        except Exception as e:
            messagebox.showerror("Error", f"PyMOL not found: {str(e)}")

    def generate_pdb_file(self):
        """Gera arquivo PDB a partir da sequência"""
        sequence = self.sequences[0]
        pdb_lines = []

        # Header
        pdb_lines.append("HEADER    Generated by Molecular Visualizer")
        pdb_lines.append(f"TITLE     {sequence['header']}")
        pdb_lines.append(f"SEQRES    {sequence['length']} residues")

        # Gerar coordenadas atômicas básicas
        if sequence['type'] == 'dna':
            pdb_lines.extend(self.generate_dna_pdb_coordinates(sequence))
        else:
            pdb_lines.extend(self.generate_protein_pdb_coordinates(sequence))

        return "\n".join(pdb_lines)

    def generate_dna_pdb_coordinates(self, sequence):
        """Gera coordenadas PDB para DNA"""
        lines = []
        base_coords = []

        # Gerar dupla hélice
        for i, base in enumerate(sequence['sequence'][:20]):  # Limitar para exemplo
            # Coordenadas para fita 1
            x1 = i * 3.4
            y1 = math.sin(i * 0.6) * 10
            z1 = math.cos(i * 0.6) * 10

            # Coordenadas para fita 2 (complementar)
            x2 = i * 3.4
            y2 = math.sin(i * 0.6 + math.pi) * 10
            z2 = math.cos(i * 0.6 + math.pi) * 10

            # Adicionar átomos
            lines.append(f"ATOM  {i * 4 + 1:5}  N1  {base} A {i + 1:4}    {x1:8.3f}{y1:8.3f}{z1:8.3f}")
            lines.append(f"ATOM  {i * 4 + 2:5}  C1  {base} A {i + 1:4}    {x1 + 1:8.3f}{y1:8.3f}{z1:8.3f}")
            lines.append(
                f"ATOM  {i * 4 + 3:5}  N1  {self.get_complementary_base(base)} B {i + 1:4}    {x2:8.3f}{y2:8.3f}{z2:8.3f}")
            lines.append(
                f"ATOM  {i * 4 + 4:5}  C1  {self.get_complementary_base(base)} B {i + 1:4}    {x2 + 1:8.3f}{y2:8.3f}{z2:8.3f}")

        lines.append("END")
        return lines

    def generate_protein_pdb_coordinates(self, sequence):
        """Gera coordenadas PDB para proteína"""
        lines = []

        for i, aa in enumerate(sequence['sequence'][:30]):  # Limitar para exemplo
            # Coordenadas em alpha-hélice
            x = i * 1.5
            y = math.sin(i * 0.8) * 5
            z = math.cos(i * 0.8) * 5

            lines.append(f"ATOM  {i + 1:5}  N   {aa} A {i + 1:4}    {x:8.3f}{y:8.3f}{z:8.3f}")
            lines.append(f"ATOM  {i + 2:5}  CA  {aa} A {i + 1:4}    {x + 1:8.3f}{y:8.3f}{z:8.3f}")
            lines.append(f"ATOM  {i + 3:5}  C   {aa} A {i + 1:4}    {x + 2:8.3f}{y:8.3f}{z:8.3f}")
            lines.append(f"ATOM  {i + 4:5}  O   {aa} A {i + 1:4}    {x + 3:8.3f}{y:8.3f}{z:8.3f}")

        lines.append("END")
        return lines

    def get_complementary_base(self, base):
        """Retorna base complementar"""
        complements = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
        return complements.get(base, 'N')

    def create_temp_file(self, content, extension):
        """Cria arquivo temporário"""
        import tempfile
        fd, path = tempfile.mkstemp(suffix=extension)
        with os.fdopen(fd, 'w') as f:
            f.write(content)
        self.temp_files.append(path)
        return path

    def save_pdb(self):
        """Salva arquivo PDB"""
        if not self.sequences:
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".pdb",
            filetypes=[("PDB files", "*.pdb")]
        )

        if filename:
            pdb_content = self.generate_pdb_file()
            with open(filename, 'w') as f:
                f.write(pdb_content)
            self.status_var.set(f"Saved {filename}")

    def export_image(self):
        """Exporta a imagem"""
        if not hasattr(self, 'current_image'):
            return

        filename = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )

        if filename:
            self.current_image.save(filename)
            self.status_var.set(f"Exported {filename}")

    def __del__(self):
        """Limpa arquivos temporários"""
        for temp_file in self.temp_files:
            try:
                os.unlink(temp_file)
            except:
                pass


def main():
    root = tk.Tk()
    app = Molecular3DVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()