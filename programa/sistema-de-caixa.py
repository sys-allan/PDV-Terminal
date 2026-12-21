from rich.console import Console
from rich.panel import Panel
from rich.table import Table
eh_vip = False
continuar = True 
Console = Console()
Console.print(Panel("BITRIX PDV",subtitle="Caixa ativo",style="green"))
nome = input("digite seu nome: ")
idade = int(input("digite sua idade: "))
senha = int(input("digite uma senha: "))
# começo cadastro 
Console.print(Panel("[7] Sim [8] Não [9] Já tenho cadastro, [10] pular essa parte", title= "cadastro"))  
cadastro = int(input("escolha umas das opçoes: "))
if cadastro == 7:
    Console.print(Panel(f"o cadastro foi ativado no sistema, {nome}.",title="resposta", style="green"))
elif cadastro == 8:
   Console.print(Panel(f"voce continuara visitante! {nome}",title="resposta", style="purple"))
  
elif cadastro == 9:
    Console.print(Panel(f"aproveite o seus desconto! {nome}",title="resposta", style="yellow"))
    
else:
    Console.print(Panel(f"ok! {nome}",title="resposta", style="green"))
    
# metade cadastro
if cadastro == 9:
    print(f"ok, {nome}.")
    eh_vip = True
elif cadastro == 10: 
    Console.print(Panel("encerrado. esse modulo", title="encerrado", style="red")) 
#cadastro   

# fim decisao
Console.print(Panel("[1] Já sou VIP, [2] Quero me tornar VIP, [3] Não tenho interesse.", style="yellow", title="status vip"))
status_vip = int(input("qual das opçoes: "))
if status_vip == 1:
    Console.print(Panel("boas-vindas ao clube VIP", style="purple"))
    eh_vip = True
    continuar = True
elif status_vip == 2:
    Console.print(Panel(f"ok, {nome}. voce ja se tornou membro do BITRIX"))
    eh_vip = False
    continuar = False
else:
    continuar = True
    
    
# opçao 3 usuario nao interessado    
    
# confirmaçao usuario
confirmaçao_usuario = "vamos para a etapa de confirmaçao!"
if confirmaçao_usuario == 4:
    print(f"OK. {nome}.")
elif confirmaçao_usuario == 5:
    print("OK, encerrado!")

# verificando idade


if idade >= 18:
    eh_vip = True
    Console.print(Panel(f"aproveite. {nome}, a promoçao! do vip",title="IDADE", style="yellow"))
elif idade <= 17:
    eh_vip = False
    Console.print(Panel("o programa VIP é exclusivo para maiores de 18 anos.", title="resposta", style="red"))
else: 
    print("ENCERRADO!")
    
# calculo de desconto
valor = float(input("Digite o valor total da compra: "))

if Table:
    desconto = valor * 0.20
    valor_final = valor - desconto
else:
    desconto = valor * 0.05
    valor_final = valor - desconto

tabela = Table(title="Cupom Bitrix")
tabela.add_column("Item")
tabela.add_column("Valor", justify="right")

tabela.add_row("Valor original", f"R$ {valor:.2f}")
tabela.add_row("Desconto", f"- R$ {desconto:.2f}")
tabela.add_row("Valor final a pagar", f"R$ {valor_final:.2f}")

Console.print(tabela)

