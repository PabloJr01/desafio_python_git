from datetime import date
hoje= date.today()
ano_atual= hoje.year
nome= str(input("Digite seu nome :"))
idade= int(input('Digite sua idade :'))
linguagem_fav= str(input('Digite sua linguagem favorita :'))
print(f'O meu nome é {nome}, tenho {idade}, nasci no ano {ano_atual-idade} e minha linguagem favorita é {linguagem_fav}')