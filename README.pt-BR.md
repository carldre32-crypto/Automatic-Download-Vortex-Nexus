[🇺🇸 English](README.md) | 🇧🇷 Português

# Bot de Download Manual (Nexus Mods + Vortex)

**Download automático de coleções de mods no plano gratuito (sem Premium) do Nexus Mods com o Vortex.**

No plano gratuito, o Vortex não baixa coleções sozinho: para cada mod você precisa clicar em **Download manually** no Vortex e depois em **Slow download** na página do Nexus Mods. Uma coleção pode ter centenas de mods (por exemplo, 318), então este bot faz esses cliques por você.

Ele faz isto em loop:

1. Procura o botão **Download manually** na tela (janela do Vortex) e clica.
2. Procura o botão **Slow download** na tela (página do Nexus Mods no navegador) e clica.
3. Espera 3 segundos e volta ao passo 1.

Se não encontrar um botão, ele fica esperando até aparecer, sem rolar a tela nem mexer em mais nada.

> ⚠️ **Aviso:** os termos de uso do Nexus Mods proíbem download automatizado. Use por sua conta e risco; sua conta pode ser suspensa. A alternativa oficial é o plano Premium, que baixa coleções automaticamente.

---

## Requisitos

- Windows
- [Python 3.8+](https://www.python.org/downloads/) (marque **"Add Python to PATH"** na instalação)
- Vortex e navegador abertos ao mesmo tempo, no monitor principal

## Instalação

1. Baixe os arquivos deste repositório do GitHub (**Code → Download ZIP**) e extraia.
2. Abra o terminal na pasta extraída e instale as dependências:

```bash
pip install pyautogui pillow opencv-python
```

## Imagens

As imagens dos botões (`manual.png` e `slow.png`) já estão incluídas no repositório. Elas funcionam com o Vortex e o Nexus Mods em **inglês**, com zoom de 100% no navegador.

Se o bot não detectar os botões (outro idioma, tema, escala de tela ou zoom), faça seus próprios recortes com `Win + Shift + S`, recortando só o botão, e substitua os arquivos mantendo os mesmos nomes.

## Como usar

1. Deixe o Vortex e o navegador lado a lado, sem um cobrir o botão do outro.
2. Abra o terminal na pasta do projeto e rode:

   ```bash
   python bot_download.py
   ```

3. Inicie a instalação da coleção no Vortex. O bot cuida dos cliques.
4. Evite usar o mouse enquanto o bot roda, porque ele move o cursor para clicar.

## Como parar

- Pressione `Ctrl + C` no terminal, **ou**
- Jogue o mouse no **canto superior esquerdo** da tela (trava de segurança do PyAutoGUI).

## Configuração

No topo do `bot_download.py`:

| Variável | Padrão | O que faz |
|---|---|---|
| `CONFIANCA` | `0.8` | Precisão da busca. Se não achar o botão, diminua (`0.7`). Se clicar no lugar errado, aumente (`0.9`). |
| `PAUSA_BUSCA` | `0.5` | Segundos entre uma tentativa de busca e outra. |
| `PAUSA_CICLO` | `3` | Segundos de espera depois dos dois cliques. |

## Problemas comuns

- **Não clica em nada:** refaça os recortes com o mesmo zoom e tema que você está usando agora, ou baixe o `CONFIANCA`.
- **Erro de `confidence`:** instale o OpenCV com `pip install opencv-python`.
- **Não acha o botão no segundo monitor:** o PyAutoGUI trabalha melhor no monitor principal, então mova as janelas para ele.
- **Clica no botão errado:** aumente o `CONFIANCA` e recorte a imagem de forma mais específica.

## Estrutura

```
.
├── bot_download.py   # o bot
├── manual.png        # imagem do botão "Download manually"
├── slow.png          # imagem do botão "Slow download"
├── README.md         # English
└── README.pt-BR.md   # Português
```
