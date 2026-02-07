precio1=float(input("ingrese el precio del articulo"))
cantidad1=int(input("ingrese la cantidad del articulo"))
total1=precio1*cantidad1
precio2=float(input("ingrese el precio del articulo"))
cantidad2=int(input("ingrese la cantidad del articulo"))
total2=precio2*cantidad2
precio3=float(input("ingrese el precio del articulo"))
cantidad3=int(input("ingrese la cantidad del articulo"))
total3=precio3*cantidad3
precio4=float(input("ingrese el precio del articulo"))
cantidad4=int(input("ingrese la cantidad del articulo"))
total4=precio4*cantidad4
subtotal=total1+total2+total3+total4
iva=subtotal*0.19
totalapagar=subtotal+iva
print("subtotal:",subtotal)
print("iva",iva)
print("total a pagar",totalapagar)