from imagenesUtil import obtenerImagen
from tkinter import *
from cartasUtil import obtenerCartas,barajarCartas,obtenerPosicioImagen,obtenerValorCarta,analizarIntermedia
from tkinter import messagebox

listaImagenes=[] #lista con las imágenes de las cartas
cartas=[] #lista con los Strings que representan a cada carta
montoTotal=200 #valor de dinero que dispone el jugador
infoMenor=None #info de la carta menor
infoMayor=None #info de la carta mayor
ganaPierde=0
def cargarImagenes():
    misCartas=obtenerCartas()
    for carta in misCartas:
        partesCarta=carta.split("-")
        nombreImagen=f"{partesCarta[1]}_{partesCarta[2]}.png"
        listaImagenes.append(obtenerImagen(nombreImagen,130))
def pintarCarta(lblPintar,infoCarta):
    posicion=obtenerPosicioImagen(infoCarta)
    imagenCarta=listaImagenes[posicion]
    lblPintar.config(image=imagenCarta)
def fnLanzar():
    global infoMenor
    global infoMayor
    global ganaPierde
    btnLanzar.config(state="disabled")
    btnApostar.config(state="normal")
    lblPierdeGana.config(text="")
    ganaPierde=2
    txtApuesta.delete(0,END)
    lblIntermedia.config(image=imgCartaOpaca)
    lblFueraMenor.config(image=imgCartaOpaca)
    lblFueraMayor.config(image=imgCartaOpaca)
    if len(cartas)<3: #no alcanzan las cartas para otra ronda: se vuelve a barajar el mazo completo
        barajarCartas()
    infoCarta1=cartas.pop()
    valorCarta1=obtenerValorCarta(infoCarta1)
    infoCarta2=cartas.pop()
    valorCarta2=obtenerValorCarta(infoCarta2)
    if valorCarta1>valorCarta2:
        pintarCarta(lblCartaMenor,infoCarta2)
        pintarCarta(lblCartaMayor,infoCarta1)
        infoMenor=infoCarta2
        infoMayor=infoCarta1
    elif valorCarta1<valorCarta2:
        pintarCarta(lblCartaMenor,infoCarta1)
        pintarCarta(lblCartaMayor,infoCarta2)
        infoMenor=infoCarta1
        infoMayor=infoCarta2
    else:
        pintarCarta(lblCartaMenor,infoCarta2)
        pintarCarta(lblCartaMayor,infoCarta1)
        infoMenor=infoCarta2
        infoMayor=infoCarta1
def fnApostar():
    global ganaPierde
    global infoMayor
    global infoMenor
    global montoTotal
    apuesta=validarApuesta(txtApuesta.get())
    if apuesta != None: #si la apuesta no es válida se puede corregir sin perder la ronda
        btnApostar.config(state="disabled")
        btnLanzar.config(state="normal")
        infoTercera=cartas.pop()
        posicion=obtenerPosicioImagen(infoTercera)
        retorno=analizarIntermedia(infoMenor,infoMayor,infoTercera)
        if retorno==0:
            lblIntermedia.config(image=listaImagenes[posicion])
            ganaPierde=apuesta
        if retorno==-1:
            lblFueraMenor.config(image=listaImagenes[posicion])
            ganaPierde=-apuesta
        if retorno==1:
            lblFueraMayor.config(image=listaImagenes[posicion])
            ganaPierde=-apuesta
        if retorno==-2:
            lblFueraMenor.config(image=listaImagenes[posicion])
            ganaPierde=-apuesta*2
        if retorno==2:
            lblFueraMayor.config(image=listaImagenes[posicion])
            ganaPierde=-apuesta*2
        if ganaPierde>=0:
            lblPierdeGana.config(text=f"+ {ganaPierde}")
        if ganaPierde<0:
            lblPierdeGana.config(text=ganaPierde)
        montoTotal=montoTotal+ganaPierde
        lblMontoTotal.config(text=montoTotal)
        if montoTotal<40: #con menos de 40 ya no se puede apostar el mínimo (20) sin pasar de la mitad
            messagebox.showinfo(message=f"Te quedan {montoTotal} monedas y ya no puedes apostar. Empieza una nueva partida con 200.")
            montoTotal=200
            lblMontoTotal.config(text=montoTotal)
def validarApuesta(apuestaStr):
    global montoTotal
    try:
        apuesta=int(apuestaStr)
        if apuesta<20:
            messagebox.showerror(message="La apuesta no puede ser menor a 20")
            return None
        if apuesta>(montoTotal/2):
            messagebox.showerror(message="La apuesta no puede ser mayor a la mitad de sus monedas")
            return None
        else:
            return apuesta
    except:
        messagebox.showerror(message="Debe ingresar un número")

ventana=Tk()
ventana.geometry("800x500")
ventana.title("Carta Intermedia")
colorFondo="white"
tamanioLetras=14
fuente="Arial"
lblFondo = Label(ventana,background="SkyBlue1",width=800,height=500)
lblFondo.place(x=0,y=0)
#FRAMES
framePrincipal=Frame(ventana,background=colorFondo)
frameApuesta=Frame(framePrincipal,background=colorFondo)
frameMonto=Frame(framePrincipal,background=colorFondo)
frameApuesta.grid_remove()

#BOTONES
btnLanzar=Button(framePrincipal,text="LANZAR",font=(fuente,tamanioLetras),background="SpringGreen2",command=fnLanzar)
btnApostar=Button(frameApuesta,text="APOSTAR",font=(fuente,tamanioLetras),background="Orange",command=fnApostar,state="disabled")

lblTitulo=Label(framePrincipal,text="CARTA INTERMEDIA",pady=10,font=(fuente,tamanioLetras),background=colorFondo)
lblTitulo.grid(row=0,column=1,columnspan=3)
imgfondoCarta1=obtenerImagen("partidoIzquierda.png",130)
lblCartaMenor=Label(framePrincipal,image=imgfondoCarta1,background=colorFondo)
lblCartaMenor.grid(row=1,column=1)
imgfondoCarta2=obtenerImagen("partidoDerecha.png",130)
lblCartaMayor=Label(framePrincipal,image=imgfondoCarta2,background=colorFondo)
lblCartaMayor.grid(row=1,column=3)
btnLanzar.grid(row=1,column=2)
imgCartaOpaca=obtenerImagen("opaca.png",130)
lblFueraMayor=Label(framePrincipal,image=imgCartaOpaca,background=colorFondo)
lblFueraMayor.grid(row=2,column=4)
lblIntermedia=Label(framePrincipal,image=imgCartaOpaca,background=colorFondo)
lblIntermedia.grid(row=2,column=2)
lblFueraMenor=Label(framePrincipal,image=imgCartaOpaca,background=colorFondo)
lblFueraMenor.grid(row=2,column=0)
frameMonto.grid(row=1,column=0)
lblMontoTotal=Label(frameMonto,text=montoTotal,background=colorFondo,font=(fuente,20),foreground="blue")
lblMontoTotal.grid(row=1,column=0)
imgMonedas=obtenerImagen("moneda.png",50)
lblMonedas=Label(frameMonto,background=colorFondo,image=imgMonedas)
lblMonedas.grid(row=2,column=0)
frameApuesta.grid(row=1,column=4)
lblApostar=Label(frameApuesta,text="Ingrese su apuesta",background=colorFondo,font=(fuente,tamanioLetras),foreground="red")
lblApostar.grid(row=0,column=0,pady=10)
txtApuesta=Entry(frameApuesta,background="Orange",font=(fuente,tamanioLetras),width=5,foreground="white")
txtApuesta.insert(0,"")
txtApuesta.grid(row=1,column=0)
btnApostar.grid(row=2,column=0,pady=10)
lblPierdeGana=Label(frameApuesta,text="?",background=colorFondo,foreground="red",font=(fuente,tamanioLetras))
lblPierdeGana.grid(row=3,column=0)
framePrincipal.place(x=60,y=20)

cargarImagenes()
cartas=barajarCartas()
ventana.mainloop()