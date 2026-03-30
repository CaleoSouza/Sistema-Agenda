"""
Cria tabela de organização de batizados usando Pillow (PIL)
Design moderno e personalizável
"""
from PIL import Image, ImageDraw, ImageFont
import os

def criar_tabela_batizados():
    # Dados da tabela
    dados = [
        ("Janeiro", "Souza Foto Art"),
        ("Fevereiro", "KR Produções"),
        ("Março", "Souza Foto Art"),
        ("Abril", "KR Produções"),
        ("Maio", "Souza Foto Art"),
        ("Junho", "KR Produções"),
        ("Julho", "Souza Foto Art"),
        ("Agosto", "KR Produções"),
        ("Setembro", "Souza Foto Art"),
        ("Outubro", "KR Produções"),
        ("Novembro", "Souza Foto Art"),
        ("Dezembro", "KR Produções"),
    ]
    
    # Configurações de design moderno
    largura = 800
    altura_linha = 60
    altura_header = 80
    altura_total = altura_header + (len(dados) * altura_linha) + 40
    
    # Cores modernas (paleta azul/branco)
    cor_fundo = (240, 244, 248)  # Cinza claro
    cor_header = (30, 64, 175)   # Azul escuro
    cor_linha_par = (255, 255, 255)  # Branco
    cor_linha_impar = (226, 232, 240)  # Cinza muito claro
    cor_texto_header = (255, 255, 255)  # Branco
    cor_texto_corpo = (30, 41, 59)  # Azul muito escuro
    
    # Criar imagem
    img = Image.new('RGB', (largura, altura_total), cor_fundo)
    draw = ImageDraw.Draw(img)
    
    # Tentar usar fonte do sistema, senão usa padrão
    try:
        fonte_titulo = ImageFont.truetype("arial.ttf", 32)
        fonte_header = ImageFont.truetype("arialbd.ttf", 22)
        fonte_corpo = ImageFont.truetype("arial.ttf", 18)
    except:
        # Fallback para fonte padrão
        fonte_titulo = ImageFont.load_default()
        fonte_header = ImageFont.load_default()
        fonte_corpo = ImageFont.load_default()
    
    y_pos = 20
    
    # Desenhar título
    titulo = "ORGANIZAÇÃO DE BATIZADOS 2026"
    bbox = draw.textbbox((0, 0), titulo, font=fonte_titulo)
    titulo_largura = bbox[2] - bbox[0]
    draw.text(((largura - titulo_largura) // 2, y_pos), titulo, 
              fill=cor_header, font=fonte_titulo)
    
    y_pos += 60
    
    # Desenhar header da tabela
    draw.rectangle([20, y_pos, largura-20, y_pos + altura_header], 
                   fill=cor_header, outline=cor_header)
    
    # Textos do header
    draw.text((80, y_pos + 25), "MÊS", fill=cor_texto_header, font=fonte_header)
    draw.text((400, y_pos + 25), "FOTÓGRAFO", fill=cor_texto_header, font=fonte_header)
    
    y_pos += altura_header
    
    # Desenhar linhas da tabela
    for i, (mes, fotografo) in enumerate(dados):
        cor_linha = cor_linha_par if i % 2 == 0 else cor_linha_impar
        
        # Retângulo da linha
        draw.rectangle([20, y_pos, largura-20, y_pos + altura_linha], 
                      fill=cor_linha, outline=(200, 200, 200))
        
        # Textos da linha
        draw.text((80, y_pos + 18), mes, fill=cor_texto_corpo, font=fonte_corpo)
        draw.text((400, y_pos + 18), fotografo, fill=cor_texto_corpo, font=fonte_corpo)
        
        y_pos += altura_linha
    
    # Salvar imagem
    img.save('tabela_batizados_pillow.jpg', 'JPEG', quality=95)
    print("✓ Imagem criada: tabela_batizados_pillow.jpg")

if __name__ == "__main__":
    criar_tabela_batizados()
