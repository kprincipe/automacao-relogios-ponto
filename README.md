# Automação de Relógios de Ponto
Esta automação tem função de exportar os dados de batidas de pontos dos relógios _CONTROL ID_ e _DIMEP_ e importação dessas batidas no software _TOTVS RM_.

> [!IMPORTANT]
> Esta automação foi desenvolvida pensando no contexto específico de uma empresa, portanto, sem o ambiente exato dificilmente será possível executá-la de forma integral.

# Como executar?
## Dependêcias
&emsp;É exigido que o `Python 3` ou superior esteja instalado em sua máquina, além do _Mozilla Firefox_, _TOTVS RM_ e _DMPREP_. As demais dependências são instaladas automaticamente ao iniciar
o script `iniciar.bat`.
## Variáveis de Ambiente
&emsp;Para a automação funcionar, será necessário criar um arquivo `.env` com as variáveis de ambiente e credenciais de acesso aos relógios de ponto e ao _TOTVS RM_. As variáveis devem estar no seguinte formato:
```bash
CI_USUARIO=usuario
CI_SENHA=123

RM_USUARIO=usuario
RM_SENHA=123

CI_IP_FIODEAGUA=123.123.1.1
CI_IP_PRODUCAO=123.123.1.2
CI_IP_PORTARIA=123.123.1.3

DIRETORIO_DADOS=H:\DIRETORIO DE EXEMPLO\
```
