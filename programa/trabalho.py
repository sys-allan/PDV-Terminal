print(20*"=")
print("ola, bem vindo a mediçao de altura! taf")
print(20*"=")

nome = input("digite seu nome: ")
idade = int(input("digite sua idade: "))
altura = float(input(f"digite sua altura {nome}: "))

if idade >= 18:
    print("ja pode se alistar para o exercito")
elif idade <= 17:
    print(f"voce nao pode fazer o alistamento volte quando fizer 18 anos {nome}")
else:
    print("aguarde mais um pouco")
#verificaçao de idade


#verificaçao de altura
if altura >= 1.50:
    print(f"voce esta no permitido e esta apto para fazer o taf: {nome}")
elif altura < 1.40:
    print(f"voce nao esta na altura permitida!")
else: 
    print(f"obrigado por participar, {nome}")
    
    
print(20*"=")
print("governo do brasil. mao forte braço amiga! juntos samos fortes")
print(20*"=")