import pyautogui
import time

def calcular():
    pyautogui.shortcut("alt", "m")
    pyautogui.press(["c", "a"])
    time.sleep(2)
    pyautogui.shortcut("alt", "r")
    pyautogui.shortcut("alt", "n")

    print(f"LOG: executando calculo...")
    while True:
        try:
            pyautogui.locateOnScreen("imagens/rm_processo_concluido.png")
            print(f"LOG: cálculo concluído!")
            break
        except pyautogui.ImageNotFoundException:
            time.sleep(10)
            pass
    
    pyautogui.shortcut("alt", "f")

def lancamento_horarios():
    pyautogui.shortcut("alt", "p")
    pyautogui.press(["l", "a"])
    time.sleep(1)

    for _ in range(4):
        pyautogui.shortcut("alt", "r")

    while True:
        try:
            pyautogui.locateOnScreen("imagens/rm_processo_concluido.png", confidence=0.9)
            break
        except pyautogui.ImageNotFoundException:
            time.sleep(2)

    pyautogui.shortcut("alt", "f")

def importar_dado_de_ponto(diretorio_dados, arquivo, relogio):
    # Entrada de Dados para Importar
    pyautogui.shortcut("alt", "e")
    pyautogui.press("n")
    pyautogui.press("i")
    pyautogui.press("m")

    time.sleep(5)

    pyautogui.shortcut("ctrl", "a")
    pyautogui.write(diretorio_dados + arquivo)

    # Selecionar relogio de ponto
    for _ in range(7):
        pyautogui.press("tab")
    
    pyautogui.press("enter")

    pyautogui.write(relogio)
    pyautogui.press("enter", presses=2)

    pyautogui.shortcut("alt", "r")

    while True:
        try:
            pyautogui.locateOnScreen("imagens/rm_processo_concluido.png")
            print(f"LOG: processamento concluido: {arquivo}")
            break
        except pyautogui.ImageNotFoundException:
            print(f"LOG: processando {arquivo}...")
            time.sleep(10)
            pass

    time.sleep(2)
    pyautogui.shortcut("alt", "f")
    time.sleep(2)

def alterar_coligada(coligada):
    pyautogui.shortcut("alt", "c")
    pyautogui.press("n")
    pyautogui.press("a")

    pyautogui.shortcut("shift", "tab")
    pyautogui.press("enter")
    
    pyautogui.write(coligada)
    pyautogui.press("enter", presses=2)

    for _ in range(2):
        pyautogui.shortcut("alt", "r")

    pyautogui.press("enter")
    pyautogui.sleep(5)

# IMPORTAÇÃO DE DADOS DO DIMEP PELO RM
def importar_pontos(usuario, senha, diretorio_dados, trabalhar_proximo_periodo):
    # Abrir RM
    pyautogui.press("win")
    pyautogui.write("RM")
    pyautogui.press("enter")

    while True:
        try:
            pyautogui.locateOnScreen("imagens/rm_login.png", confidence=0.9)
            break
        except pyautogui.ImageNotFoundException:
            time.sleep(2)

    # Inserir credenciais e entrar
    pyautogui.write(senha)

    # Subir para campo de usuario
    pyautogui.hotkey("shift", "tab")

    pyautogui.write(usuario)
    pyautogui.press("enter")

    while True:
        try:
            pyautogui.locateOnScreen("imagens/rm_painel.png", confidence=0.9)
            print("LOG: Login no TOVS RM efetuado")
            break
        except pyautogui.ImageNotFoundException:
            time.sleep(2)
    
    if trabalhar_proximo_periodo:
        pyautogui.shortcut("alt", "c", "o")
        pyautogui.shortcut("t", "o")

        # Gabriel: verifica se a opção de trabalhar com o próximo período está marcada
        # Se não estiver marcada, marca a opção e salva as alterações
        # Se estiver, não faz nada e continua o processo de importação de dados

        while True:
            try:
                area_parametro = pyautogui.locateOnScreen("imagens/trabalhar_proximo_periodo_desmarcado.png", confidence=0.70)
                if area_parametro is not None:
                    break
            except pyautogui.ImageNotFoundException:
                print("LOG: Aguardando carregamento da tela de parâmetros...")
                time.sleep(5)

        centro_parametro = pyautogui.center(area_parametro)

        OFFSET_X = -120

        x_checkbox = int(centro_parametro.x + OFFSET_X)
        y_checkbox = int(centro_parametro.y)

        cor_rgb = pyautogui.pixel(x_checkbox, y_checkbox)

        print(f"LOG: Pixel RGB do checkbox: {cor_rgb} posição: ({x_checkbox}, {y_checkbox})")

        esta_marcado = (cor_rgb[2] > 150 and cor_rgb[0] < 100)  

        if not esta_marcado:
            print("LOG: Checkbox está DESMARCADO (detectado via Pixel RGB).)")
            pyautogui.click(x_checkbox, y_checkbox)
            pyautogui.press("tab")
            time.sleep(5)
            pyautogui.press("enter", presses=2)
        else:
            print("LOG: Opção de trabalhar com o próximo período já está MARCADA (detectado via Pixel RGB)")
            pyautogui.press("tab", presses=3)
            pyautogui.press("enter")
    exit()

    time.sleep(2)
            

    importar_dado_de_ponto(diretorio_dados, "dimep.txt", "DIMEP - REP")
    importar_dado_de_ponto(diretorio_dados, "control_id_portaria.txt", "CONTROLID")
    importar_dado_de_ponto(diretorio_dados, "control_id_producao.txt", "CONTROLID")
    lancamento_horarios()
    calcular()

    alterar_coligada("FIO DE AGUA")
    importar_dado_de_ponto(diretorio_dados, "control_id_fiodeagua.txt", "REP")
    lancamento_horarios()
    calcular()
    alterar_coligada("BICHO DA SEDA")

    pyautogui.shortcut("alt", "f4")
    pyautogui.press("enter")