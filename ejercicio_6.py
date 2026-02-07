valordecompra=float(input("ingrese el valor de la compra:"))
descuento= valordecompra*0.10
valorcondescuento= valordecompra-descuento
iva= valorcondescuento*0.19
total=valorcondescuento + iva
print("el valor del descuento es:",descuento)
print("el valor con descuento es:",valorcondescuento)
print("el valor del iva es:", iva)
print("el valor a pagar es de:", total)
