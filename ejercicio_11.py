nota1=float(input("ingrese la primera nota:"))
nota2=float(input("ingrese la segunda nota:"))
nota3=float(input("ingrese la tercera nota:"))
promediodenotas=(nota1+nota2+nota3)/3
examenfinal= float(input("ingrese la nota del examen final:"))
trabajofinal=float(input("ingrese la nota del trabajo final:"))
notafinal=(promediodenotas*0.55)+(examenfinal*0.30)+(trabajofinal*0.15)
print("la calificacion de la matera de algoritmos es de:",notafinal)