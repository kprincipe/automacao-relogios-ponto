import pyautogui as pa

from datetime import datetime
import time
import locale

locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')

# Dia, mês e ano no momento de execução
ANO = datetime.today().strftime("%Y")
MES = datetime.today().strftime("%m")
DIA = datetime.today().strftime("%d")

DIA_SENAMA = datetime.today().weekday()

pa.PAUSE = 0.5

def baixar_dados_control_id(endereco, usuario, senha, diretorio, nome_arquivo):
    pular_aviso_seguranca = False
    area_click = None

    pa.write(endereco)
    pa.press("enter")

    while True:
        try:
            # Relógio está conectado, login carregado
            pa.locateOnScreen("imagens/ci_logo.png", confidence=0.9)
            print("LOG: Login ControlID carregado")
            break
        except pa.ImageNotFoundException:
            # Sair caso relógio não esteja conectado
            try:
                pa.locateOnScreen("imagens/ci_conexao_expirou.png", confidence=0.9)
                pa.alert(text='Relógio de ponto pode estar desligado.', title='Erro!', button='OK')
                exit()
            except pa.ImageNotFoundException:
                print("LOG: Carregando endereco ControlID")

            # Verificar mensagem de rede privativa
            try:
                pa.locateOnScreen('imagens/ci_erro_seguranca.png', confidence=0.9)
                print("LOG: Aviso de rede insegura exibido")
                pular_aviso_seguranca = True
                break
            except pa.ImageNotFoundException:
                pass

            time.sleep(5)

    # Pular aviso caso ele seja exibido
    if pular_aviso_seguranca == True:
        pa.press("tab")
        pa.press("tab")
        pa.press("enter")
        time.sleep(2)
        
        for _ in range(4):
            pa.press("tab")
        pa.press("enter")

        time.sleep(5)

    # Login
    pa.shortcut("ctrl", "a")
    pa.write(usuario)
    pa.press("tab")
    pa.write(senha)
    pa.press("enter")

    time.sleep(2)

    try:
        area_click = pa.locateOnScreen('imagens/ci_afd.png', confidence=0.9)
    except pa.ImageNotFoundException:
        print("ERRO: Aba 'AFD' não encontrada")
        exit()

    pa.click(pa.center(area_click).x, pa.center(area_click).y)
    pa.click(pa.center(area_click).x, pa.center(area_click).y + 100)

    time.sleep(1)

    for _ in range(2):
        pa.press("tab")

    dia_exportacao = str(int(DIA) - 1)
    pa.write(dia_exportacao + MES + ANO)

    pa.press("enter")

    time.sleep(5)

    pa.write(nome_arquivo)

    pa.shortcut("ctrl", "l")
    pa.write(diretorio)
    pa.press("enter")

    pa.shortcut("alt", "l")

    pa.press("tab")
    pa.press("enter")

def exportar_pontos(usuario, senha, diretorio_dados, enderecos):
    # Abrir navegador Firefox
    pa.press("win")
    pa.write("firefox")
    pa.press("enter")

    time.sleep(5)

    baixar_dados_control_id(enderecos["fiodeagua"], usuario, senha, diretorio_dados, "control_id_fiodeagua.txt")
    pa.shortcut("ctrl", "t")
    baixar_dados_control_id(enderecos["producao"], usuario, senha, diretorio_dados, "control_id_producao.txt")
    pa.shortcut("ctrl", "t")
    baixar_dados_control_id(enderecos["portaria"], usuario, senha, diretorio_dados, "control_id_portaria.txt")

    for _ in range(3):
        pa.shortcut("ctrl", "w")