from random import shuffle

cartas=[]

def cargarCartas():
    #Cargar las cartas (se vacía la lista antes para poder volver a armar el mazo completo)
    cartas.clear()
    cartas.append("0-A-D-1")
    cartas.append("1-A-N-1")
    cartas.append("2-A-R-1")
    cartas.append("3-A-T-1")
    cartas.append("4-2-D-2")
    cartas.append("5-2-N-2")
    cartas.append("6-2-R-2")
    cartas.append("7-2-T-2")
    cartas.append("8-3-D-3")
    cartas.append("9-3-N-3")
    cartas.append("10-3-R-3")
    cartas.append("11-3-T-3")
    cartas.append("12-4-D-4")
    cartas.append("13-4-N-4")
    cartas.append("14-4-R-4")
    cartas.append("15-4-T-4")
    cartas.append("16-5-D-5")
    cartas.append("17-5-N-5")
    cartas.append("18-5-R-5")
    cartas.append("19-5-T-5")
    cartas.append("20-6-D-6")
    cartas.append("21-6-N-6")
    cartas.append("22-6-R-6")
    cartas.append("23-6-T-6")
    cartas.append("24-7-D-7")
    cartas.append("25-7-N-7")
    cartas.append("26-7-R-7")
    cartas.append("27-7-T-7")
    cartas.append("28-8-D-8")
    cartas.append("29-8-N-8")
    cartas.append("30-8-R-8")
    cartas.append("31-8-T-8")
    cartas.append("32-9-D-9")
    cartas.append("33-9-N-9")
    cartas.append("34-9-R-9")
    cartas.append("35-9-T-9")
    cartas.append("36-10-D-10")
    cartas.append("37-10-N-10")
    cartas.append("38-10-R-10")
    cartas.append("39-10-T-10")
    cartas.append("40-J-D-11")
    cartas.append("41-J-N-11")
    cartas.append("42-J-R-11")
    cartas.append("43-J-T-11")
    cartas.append("44-Q-D-12")
    cartas.append("45-Q-N-12")
    cartas.append("46-Q-R-12")
    cartas.append("47-Q-T-12")
    cartas.append("48-K-D-13")
    cartas.append("49-K-N-13")
    cartas.append("50-K-R-13")
    cartas.append("51-K-T-13")
    return cartas
def obtenerPosicioImagen(infoCarta):
    partesCarta=infoCarta.split("-")
    Posicion=int(partesCarta[0])
    return Posicion
def obtenerValorCarta(infoCarta):
    partesCarta=infoCarta.split("-")
    valor=int(partesCarta[3])
    return valor    
def analizarIntermedia(infoMenor,infoMayor,infoTercera):
    valorCartaMenor=obtenerValorCarta(infoMenor)
    valorCartaMayor=obtenerValorCarta(infoMayor)
    valorCartaTercera=obtenerValorCarta(infoTercera)
    if valorCartaTercera==valorCartaMenor:
        return -2
    if valorCartaTercera==valorCartaMayor:
        return 2
    if valorCartaTercera<valorCartaMenor:
        return -1
    if valorCartaTercera>valorCartaMayor:
        return 1
    else:
        return 0



cargarCartas()

def barajarCartas():
    cargarCartas() #mazo completo de 52 cartas
    shuffle(cartas)
    return cartas

def obtenerCartas():
    return cartas

