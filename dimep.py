import pyautogui

import time
from datetime import datetime, timedelta
import locale

locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')

# Diretorio da exportação do DIMEP

DATA_ATUAL = datetime.today()

ANO = DATA_ATUAL.strftime("%Y")
MES = DATA_ATUAL.strftime("%m")
DIA = DATA_ATUAL.strftime("%d")

DIA_SEMANA = DATA_ATUAL.weekday()

DIMEP_NOME_ARQUIVO = "dimep.txt"

# Tempo de espera entre as ações
pyautogui.PAUSE = 0.3

# EXPORTAÇÃO DE DADOS DE PONTO DO DIMEP
def exportar_pontos(diretorio_dados):
    # Abrir DIMAP pelo pesquisar do windows
    pyautogui.press("win")
    pyautogui.write("DMPREP")
    pyautogui.press("enter")

    time.sleep(5)

    # Conectar DIMEP à máquina de ponto REP 2
    pyautogui.shortcut("alt", "c")
    pyautogui.press("down")

    for _ in range(3):
        pyautogui.press("enter")
    
    pyautogui.shortcut("shift", "tab")
    pyautogui.press("down")

    pyautogui.press("enter")
    time.sleep(2)

    # Tratamento de erro de conexão no relógio de ponto DIMEP
    while True:
        try:
            pyautogui.locateOnScreen("imagens/dimep_conectado.png", confidence=0.9)
            print("LOG: DIMEP conectado com sucesso!")
            break
        except pyautogui.ImageNotFoundException:
            # Verificar erro de conexão por relógio desconectado
            try:
                pyautogui.locateOnScreen("imagens/dimep_erro_conexao.png", confidence=0.9)
                pyautogui.alert(text='Não foi possível conectar ao relógio de ponto', title='Erro!', button='OK')
                exit()
            except pyautogui.ImageNotFoundException:
                pass
            
            # Verificar erro desconhecido de código 91
            try:
                pyautogui.locateOnScreen("imagens/dimep_erro_91.png", confidence=0.9)
                pyautogui.alert(text='Não foi possível conectar ao relógio de ponto\nContate o setor de Informática', title='Erro!', button='OK')
                exit()
            except pyautogui.ImageNotFoundException:
                pass
                

    pyautogui.press("enter")
    
    # Fazer coleta da máquina de ponto REP 2
    pyautogui.shortcut("alt", "c")
    pyautogui.press("down")

    for _ in range(2):
        pyautogui.press("enter")

    for _ in range(2):
        pyautogui.press("down")
    
    pyautogui.press("enter")

    time.sleep(25)

    pyautogui.press("tab")
    pyautogui.press("enter")

    # Exportar pontos coletados
    pyautogui.shortcut("alt", "u")
    pyautogui.press("x")
    pyautogui.press("m")
    pyautogui.press("enter")

    time.sleep(2)

    pyautogui.write(DIMEP_NOME_ARQUIVO)
    pyautogui.shortcut("ctrl", "l")
    pyautogui.write(diretorio_dados)
    pyautogui.press("enter")
    pyautogui.shortcut("alt", "l")

    # Selecionar todos os relogios
    for _ in range(4):
        pyautogui.press("tab")

    pyautogui.press("enter")
    time.sleep(1)

    for _ in range(3):
        pyautogui.press("tab")

    offset = 1
    if DIA_SEMANA == 0:
        offset = 3

    data_exportacao = DATA_ATUAL - timedelta(days=offset)
    dia_exportacao = data_exportacao.strftime("%d")
    mes_exportacao = data_exportacao.strftime("%m")

    pyautogui.write(dia_exportacao + mes_exportacao + ANO)

    pyautogui.press("tab")
    pyautogui.write(DIA + MES + ANO)
    pyautogui.press("enter")

    print(f"LOG: Exportando datas {dia_exportacao}/{mes_exportacao}/{ANO} - {DIA}/{MES}/{ANO}")

    while True:
        try:
            pyautogui.locateOnScreen("imagens/dimep_subscrever_exportacao.png", confidence=0.9)
            print("LOG: Exportacao DIMEP concluida")
            break
        except pyautogui.ImageNotFoundException:
            print("LOG: Exportando dados do DIMEP...")

        time.sleep(10)

    pyautogui.shortcut("shift", "tab")
    pyautogui.press("enter")
    pyautogui.press("enter")
    pyautogui.press("esc")

    # Sair do DIMEP
    pyautogui.shortcut("ctrl", "r")
    pyautogui.press("enter")