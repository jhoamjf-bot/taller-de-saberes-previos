sueldobase=float(input("ingrese su sueldo base:"))
venta1=float(input("ingrese el valor de la venta:"))
venta2=float(input("ingrese el valor de la venta:"))
venta3=float(input("ingrese el valor de la venta:"))
totaldeventas=venta1+venta2+venta3
comision=totaldeventas*0.10
totaldelmes=sueldobase+comision

print("el valor total al mes es de:",totaldelmes)
print("el valor por comisiones es de:",comision)