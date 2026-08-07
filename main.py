# Automação responsável pela exportação dos dados de relógios de ponto
# ControlID e DIMEP e posterior importação no software TOTVS RM com recálculos
# em suas respectivas coligadas.
#
# Criação    : 31/07/2026
# Autor      : Kinan Principe <kprincipe@outlook.com>
#
# Atualizado : 05/08/2026
# Versão     : 1.4

import locale
locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')

import control_id
import dimep
import totvsrm

import pyautogui
import mssql_python

import datetime
from dotenv import load_dotenv
from os import getenv

load_dotenv()

# Carregar credenciais para autenticação
CI_USUARIO = getenv("CI_USUARIO")
CI_SENHA = getenv("CI_SENHA")

# Credenciais para autenticação no DIMEP
RM_USUARIO = getenv("RM_USUARIO")
RM_SENHA = getenv("RM_SENHA")

# Endereços de entrada no Control ID
CI_ENDERECOS = {
    "fiodeagua": getenv("CI_IP_FIODEAGUA"),
    "producao": getenv("CI_IP_PRODUCAO"),
    "portaria": getenv("CI_IP_PORTARIA")
}

DIRETORIO_DADOS = getenv("DIRETORIO_DADOS")

trabalhar_com_proximo_periodo = False

# PERGUNTAS
# + Existe a possibilidade de não ter nenhum período ativo?
# + 

def verificar_periodo():
    # Atribui data do dia de execução
    data_atual = datetime.datetime.now()#(2026, 7, 15)
    
    # Conecta com o Banco de Dados com informações da TOTVS
    conexao = mssql_python.connect(getenv("SQL_CONNECTION_STRING"))
    cursor = conexao.cursor()
    
    # Requisição de informações de período do banco de dados
    cursor.execute("""
        select FIMMENSAL, STATUSPERIODO, ATIVO
        from APERIODO
        where STATUSPERIODO != 0;
    """)
    linhas = cursor.fetchall()
    
    fora_de_periodo = False
    periodo_futuro_existe = False
    
    #linhas.append((datetime.datetime(2026, 8, 15), 2, 0))
    
    for linha in linhas:
        data_final_periodo, status_periodo, ativo = linha[0], linha[1], linha[2]
        
        # if(status_periodo == 2): continue
        
        print(linha)
        
        # Verifica se data atual está fora do período ativo
        if ativo == 1 and data_atual > data_final_periodo:
            fora_de_periodo = True
        
        # Verifica se existe um período futuro
        if status_periodo == 2:
            periodo_futuro_existe = True
            
    if fora_de_periodo:
        if periodo_futuro_existe:
            return True
        else:
            pyautogui.alert(text='Data atual fora do período ativo e período futuro inexistente!', title='Erro!', button='OK')
            exit()
            
    return False

trabalhar_com_proximo_periodo = verificar_periodo()

print(trabalhar_com_proximo_periodo)

#control_id.exportar_pontos(CI_USUARIO, CI_SENHA, DIRETORIO_DADOS, CI_ENDERECOS);
#dimep.exportar_pontos(DIRETORIO_DADOS);
totvsrm.importar_pontos(RM_USUARIO, RM_SENHA, DIRETORIO_DADOS, trabalhar_com_proximo_periodo);

pyautogui.alert(text='Processo conluído com sucesso!', title='Automação', button='OK')