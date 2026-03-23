#Caixa Registradora

total = 0.0
valor = -1
print("Bem-Vindo ao Mercadinho Maria")
print("Digite o valor do produto ou 0 para finalizar")
while valor != 0:
  valor = float(input("Preço do Produto:R$"))
  if valor >0:
     total= total + valor
     print(f"subtotal:R${total:.2f}")
  elif valor <0:
     print("Valor Invalido, sistema não aceita valor negativo")
print(f"Valor total da compra:R$:{total:2f}\n Volte Sempre!")
