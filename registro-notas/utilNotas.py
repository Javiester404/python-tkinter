def buscarEstudiante(cedula,listaEstudiantes):
    for est in listaEstudiantes:
        ParteEstudiante=est.split("#")
        if ParteEstudiante[0]==cedula:
            return est
    return None
def calcularTotal(n1,n2,n3,faltas):
    if faltas==0:
        n4=10
    elif faltas>=1 and faltas<4:
        n4=9
    elif faltas==4 or faltas==5:
        n4=8
    elif faltas>5:
        n4=7
    Prom=(n1+n2+n3+n4)/4
    Promedio=round(Prom,2)
    return Promedio
def calcularPromedioCurso(listaEstudiantes):
    totalSuma=0
    for est in listaEstudiantes:
        parteEstudiantes=est.split("#")
        notaTotalStr=parteEstudiantes[7]
        notaTotal=float(notaTotalStr)
        totalSuma=totalSuma+notaTotal
    Promedio=totalSuma/len(listaEstudiantes)
    return round(Promedio,4)

        