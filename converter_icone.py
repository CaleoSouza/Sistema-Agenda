from PIL import Image

# Abrir PNG e converter para ICO
img = Image.open('bat.png')

# Redimensionar para tamanhos comuns de ícone
img_256 = img.resize((256, 256), Image.Resampling.LANCZOS)

# Salvar como ICO com múltiplos tamanhos
img_256.save('bat.ico', format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])

print("✓ Ícone bat.ico criado com sucesso!")
