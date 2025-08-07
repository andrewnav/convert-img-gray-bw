# main.py

from PIL import Image
import os

def to_grayscale(source_path, gray_path):
    """
    Abre qualquer imagem (PNG, JPG, BMP...), converte para tons de cinza
    e salva em gray_path.
    """
    img = Image.open(source_path)
    gray = img.convert('L')    # 'L' = luminância (0–255)
    gray.save(gray_path)
    print(f"[ok] tons de cinza → {gray_path}")
    return gray_path

def to_binary(gray_path, bw_path, threshold=128):
    """
    Abre a imagem em tons de cinza (0–255) de gray_path,
    aplica um limiar e salva PB em bw_path.
    """
    gray = Image.open(gray_path)
    # ponto a ponto: se pixel>=threshold → 255, senão 0
    bw = gray.point(lambda p: 255 if p >= threshold else 0)
    bw = bw.convert('1')       # opcional: converte para modo binário interno
    bw.save(bw_path)
    print(f"[ok] preto e branco → {bw_path}")

if __name__ == "__main__":
    src = "input.jpg"  # ou .png, .bmp — desde que exista na pasta
    if not os.path.isfile(src):
        print(f"Coloque sua imagem colorida como '{src}' aqui.")
        exit(1)

    gray_file = "saida_gray.png"
    bw_file   = "saida_bw.png"

    # passo 1: colorida → cinza
    to_grayscale(src, gray_file)

    # passo 2: cinza → PB
    to_binary(gray_file, bw_file, threshold=130)
