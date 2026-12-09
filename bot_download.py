import sys
import time
from pathlib import Path

import pyautogui
from PIL import Image

PASTA = Path(__file__).resolve().parent
CONFIANCA = 0.8        # diminua (0.7) se não achar; aumente (0.9) se clicar errado
PAUSA_BUSCA = 0.5      # tempo entre uma procura e outra
PAUSA_CICLO = 3        # espera depois dos 2 cliques

pyautogui.FAILSAFE = True  # mouse no canto superior esquerdo = para o bot


def carregar(nome):
    caminho = PASTA / nome
    if not caminho.exists():
        input(f"Falta o arquivo {nome} na pasta {PASTA}. Aperte Enter para sair.")
        sys.exit(1)
    return Image.open(caminho).convert("RGB")


def esperar_e_clicar(imagem, nome):
    print(f"Procurando {nome}...")
    while True:
        pyautogui.failSafeCheck()
        try:
            ponto = pyautogui.locateCenterOnScreen(
                imagem, confidence=CONFIANCA, grayscale=True
            )
        except (pyautogui.ImageNotFoundException, OSError):
            ponto = None  # não achou (ou a tela está bloqueada): continua esperando

        if ponto:
            pyautogui.click(ponto)
            print(f"Cliquei em {nome}")
            return
        time.sleep(PAUSA_BUSCA)


def main():
    manual = carregar("manual.png")
    slow = carregar("slow.png")
    total = 0
    print("Bot rodando. Para parar: Ctrl+C ou mouse no canto superior esquerdo.")
    try:
        while True:
            esperar_e_clicar(manual, "DOWNLOAD MANUALLY")
            time.sleep(1)
            esperar_e_clicar(slow, "SLOW DOWNLOAD")
            total += 1
            print(f"Ciclos completos: {total}")
            time.sleep(PAUSA_CICLO)
    except (KeyboardInterrupt, pyautogui.FailSafeException):
        print("Bot parado.")


if __name__ == "__main__":
    main()
