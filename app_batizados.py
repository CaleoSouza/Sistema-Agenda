"""
Aplicação para criar tabelas de organização de batizados
Design moderno com CustomTkinter
"""
import customtkinter as ctk
from PIL import Image, ImageDraw, ImageFont
import tkinter.messagebox as messagebox

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("blue")


class AppBatizados(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configurar janela
        self.title("Organizador de Batizados - Gerador de Imagens")
        self.geometry("900x700")
        
        # Dados dos meses
        self.meses_fotografos = [
            ["Janeiro", "Souza Foto Art"],
            ["Fevereiro", "KR Produções"],
            ["Março", "Souza Foto Art"],
            ["Abril", "KR Produções"],
            ["Maio", "Souza Foto Art"],
            ["Junho", "KR Produções"],
            ["Julho", "Souza Foto Art"],
            ["Agosto", "KR Produções"],
            ["Setembro", "Souza Foto Art"],
            ["Outubro", "KR Produções"],
            ["Novembro", "Souza Foto Art"],
            ["Dezembro", "KR Produções"],
        ]
        
        # Layout grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # ========== HEADER ==========
        self.header_frame = ctk.CTkFrame(self, corner_radius=10)
        self.header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        
        self.titulo_label = ctk.CTkLabel(
            self.header_frame,
            text="📋 Título da Tabela",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.titulo_label.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")
        
        self.titulo_entry = ctk.CTkEntry(
            self.header_frame,
            placeholder_text="ORGANIZAÇÃO DE BATIZADOS 2026",
            width=500,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.titulo_entry.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="ew")
        self.titulo_entry.insert(0, "ORGANIZAÇÃO DE BATIZADOS 2026")
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        # ========== ÁREA PRINCIPAL ==========
        self.main_frame = ctk.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(1, weight=1)
        
        # Título da lista
        self.lista_titulo = ctk.CTkLabel(
            self.main_frame,
            text="📅 Meses e Fotógrafos",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.lista_titulo.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # ScrollableFrame para lista de meses
        self.scrollable_frame = ctk.CTkScrollableFrame(
            self.main_frame,
            label_text="Clique em um item para editar",
            corner_radius=10
        )
        self.scrollable_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.scrollable_frame.grid_columnconfigure((0, 1, 2), weight=1)
        
        # Header da tabela
        ctk.CTkLabel(
            self.scrollable_frame,
            text="MÊS",
            font=ctk.CTkFont(size=13, weight="bold")
        ).grid(row=0, column=0, padx=10, pady=5, sticky="w")
        
        ctk.CTkLabel(
            self.scrollable_frame,
            text="FOTÓGRAFO",
            font=ctk.CTkFont(size=13, weight="bold")
        ).grid(row=0, column=1, padx=10, pady=5, sticky="w")
        
        ctk.CTkLabel(
            self.scrollable_frame,
            text="EDITAR",
            font=ctk.CTkFont(size=13, weight="bold")
        ).grid(row=0, column=2, padx=10, pady=5)
        
        # Criar linhas da tabela
        self.criar_linhas_tabela()
        
        # ========== BOTÕES DE AÇÃO ==========
        self.botoes_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.botoes_frame.grid(row=2, column=0, padx=20, pady=(10, 20), sticky="ew")
        self.botoes_frame.grid_columnconfigure((0, 1), weight=1)
        
        self.btn_preview = ctk.CTkButton(
            self.botoes_frame,
            text="👁️ Visualizar Prévia",
            command=self.visualizar_previa,
            height=45,
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=10
        )
        self.btn_preview.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        
        self.btn_gerar = ctk.CTkButton(
            self.botoes_frame,
            text="📸 Gerar JPEG",
            command=self.gerar_jpeg,
            height=45,
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=10,
            fg_color="#2563EB",
            hover_color="#1E40AF"
        )
        self.btn_gerar.grid(row=0, column=1, padx=(10, 0), pady=0, sticky="ew")
    
    def criar_linhas_tabela(self):
        """Criar linhas editáveis da tabela"""
        for i, (mes, fotografo) in enumerate(self.meses_fotografos):
            row = i + 1
            
            # Label do mês
            mes_label = ctk.CTkLabel(
                self.scrollable_frame,
                text=mes,
                font=ctk.CTkFont(size=12)
            )
            mes_label.grid(row=row, column=0, padx=10, pady=8, sticky="w")
            
            # Entry do fotógrafo (editável)
            fotografo_entry = ctk.CTkEntry(
                self.scrollable_frame,
                placeholder_text="Nome do fotógrafo",
                height=32
            )
            fotografo_entry.insert(0, fotografo)
            fotografo_entry.grid(row=row, column=1, padx=10, pady=8, sticky="ew")
            
            # Botão editar
            btn_edit = ctk.CTkButton(
                self.scrollable_frame,
                text="✏️",
                width=50,
                height=32,
                command=lambda idx=i, entry=fotografo_entry: self.editar_fotografo(idx, entry),
                corner_radius=8
            )
            btn_edit.grid(row=row, column=2, padx=10, pady=8)
    
    def editar_fotografo(self, index, entry):
        """Atualizar o nome do fotógrafo"""
        novo_nome = entry.get().strip()
        if novo_nome:
            self.meses_fotografos[index][1] = novo_nome
            messagebox.showinfo("✓ Atualizado", f"{self.meses_fotografos[index][0]}: {novo_nome}")
        else:
            messagebox.showwarning("Aviso", "Digite um nome válido!")
    
    def visualizar_previa(self):
        """Mostrar prévia dos dados"""
        titulo = self.titulo_entry.get() or "ORGANIZAÇÃO DE BATIZADOS 2026"
        
        previa = f"TÍTULO: {titulo}\n\n"
        previa += "=" * 50 + "\n\n"
        
        for mes, fotografo in self.meses_fotografos:
            previa += f"• {mes:12} → {fotografo}\n"
        
        # Criar janela de prévia
        janela = ctk.CTkToplevel(self)
        janela.title("Prévia da Tabela")
        janela.geometry("500x600")
        
        textbox = ctk.CTkTextbox(janela, font=ctk.CTkFont(size=12))
        textbox.pack(fill="both", expand=True, padx=20, pady=20)
        textbox.insert("1.0", previa)
        textbox.configure(state="disabled")
    
    def gerar_jpeg(self):
        """Gerar imagem JPEG da tabela"""
        titulo = self.titulo_entry.get() or "ORGANIZAÇÃO DE BATIZADOS 2026"
        
        # Configurações de design
        largura = 800
        altura_linha = 60
        altura_header = 80
        altura_total = altura_header + (len(self.meses_fotografos) * altura_linha) + 80
        
        # Cores modernas
        cor_fundo = (240, 244, 248)
        cor_header = (37, 99, 235)  # Azul
        cor_linha_par = (255, 255, 255)
        cor_linha_impar = (226, 232, 240)
        cor_texto_header = (255, 255, 255)
        cor_texto_corpo = (30, 41, 59)
        
        # Criar imagem
        img = Image.new('RGB', (largura, altura_total), cor_fundo)
        draw = ImageDraw.Draw(img)
        
        # Fontes
        try:
            fonte_titulo = ImageFont.truetype("arial.ttf", 28)
            fonte_header = ImageFont.truetype("arialbd.ttf", 20)
            fonte_corpo = ImageFont.truetype("arial.ttf", 16)
        except:
            fonte_titulo = ImageFont.load_default()
            fonte_header = ImageFont.load_default()
            fonte_corpo = ImageFont.load_default()
        
        y_pos = 25
        
        # Desenhar título
        bbox = draw.textbbox((0, 0), titulo, font=fonte_titulo)
        titulo_largura = bbox[2] - bbox[0]
        draw.text(((largura - titulo_largura) // 2, y_pos), titulo,
                  fill=cor_header, font=fonte_titulo)
        
        y_pos += 55
        
        # Header da tabela
        draw.rectangle([20, y_pos, largura-20, y_pos + altura_header],
                       fill=cor_header, outline=cor_header)
        
        draw.text((80, y_pos + 28), "MÊS", fill=cor_texto_header, font=fonte_header)
        draw.text((400, y_pos + 28), "FOTÓGRAFO", fill=cor_texto_header, font=fonte_header)
        
        y_pos += altura_header
        
        # Linhas da tabela
        for i, (mes, fotografo) in enumerate(self.meses_fotografos):
            cor_linha = cor_linha_par if i % 2 == 0 else cor_linha_impar
            
            draw.rectangle([20, y_pos, largura-20, y_pos + altura_linha],
                          fill=cor_linha, outline=(200, 200, 200))
            
            draw.text((80, y_pos + 20), mes, fill=cor_texto_corpo, font=fonte_corpo)
            draw.text((400, y_pos + 20), fotografo, fill=cor_texto_corpo, font=fonte_corpo)
            
            y_pos += altura_linha
        
        # Salvar
        nome_arquivo = 'tabela_batizados.jpg'
        img.save(nome_arquivo, 'JPEG', quality=95)
        
        messagebox.showinfo(
            "✓ Sucesso!",
            f"Imagem gerada com sucesso!\n\nArquivo: {nome_arquivo}"
        )


if __name__ == "__main__":
    app = AppBatizados()
    app.mainloop()
