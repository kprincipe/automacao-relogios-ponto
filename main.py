# Automação responsável pela exportação dos dados de relógios de ponto
# ControlID e DIMEP e posterior importação no software TOTVS RM com recálculos
# em suas respectivas coligadas.
#
# Criação    : 31/07/2026
# Autor      : Kinan Principe <kprincipe@outlook.com>
#
# Atualizado : 32/07/2026
# Versão     : 1.0.0

import control_id
import dimep
import totvsrm

from dotenv import load_dotenv
import os
import pyautogui

load_dotenv()

# Carregar credenciais para autenticação
CI_USUARIO = os.getenv("CI_USUARIO")
CI_SENHA = os.getenv("CI_SENHA")

# Credenciais para autenticação no DIMEP
RM_USUARIO = os.getenv("RM_USUARIO")
RM_SENHA = os.getenv("RM_SENHA")

# Endereços de entrada no Control ID
CI_ENDERECOS = {
    "fiodeagua": os.getenv("CI_IP_FIODEAGUA"),
    "producao": os.getenv("CI_IP_PRODUCAO"),
    "portaria": os.getenv("CI_IP_PORTARIA")
}

DIRETORIO_DADOS = f"H:\\RH\\PONTO E VALE TRANSPORTE\\BDS\\BATIDAS RELOGIO\\"

#control_id.exportar_pontos(CI_USUARIO, CI_SENHA, DIRETORIO_DADOS, CI_ENDERECOS);
#dimep.exportar_pontos(DIRETORIO_DADOS);
totvsrm.importar_pontos(RM_USUARIO, RM_SENHA, DIRETORIO_DADOS);

pyautogui.alert(text='Processo conluído com sucesso!', title='Automação', button='OK')