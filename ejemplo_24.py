monto = float(input("Ingrese el monto del préstamo: "))
interes_anual = monto * 0.05
interes_trimestre = interes_anual / 4
interes_mes = interes_anual / 12
interes_total = interes_anual * 5
total_pagar = monto + interes_total
print("Intereses pagados en un año:", interes_anual)
print("Intereses pagados en el tercer trimestre:", interes_trimestre)
print("Intereses pagados en el primer mes:", interes_mes)
print("Total a pagar incluyendo intereses:", total_pagar)