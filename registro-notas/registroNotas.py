from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from utilNotas import buscarEstudiante
from utilNotas import calcularTotal
from utilNotas import calcularPromedioCurso
#VARIABLES GLOBALES
#datos ficticios de ejemplo: cedula#nombre#apellido#nota1#nota2#nota3#inasistencias#promedio
estudiantes=[]
for cedula,nombre,apellido,n1,n2,n3,faltas in [
    ("1000000001","Ana","Torres",10,8.5,9,0),
    ("1000000002","Luis","Paredes",7.5,6,8.5,3),
    ("1000000003","Sofia","Vega",9,9.5,6,6),
    ]:
    estudiantes.append(f"{cedula}#{nombre}#{apellido}#{n1}#{n2}#{n3}#{faltas}#{calcularTotal(n1,n2,n3,faltas)}")


#messagebox.showinfo(title="", message="")
def fnBuscar():
    estudianteEncontrado=buscarEstudiante(txtCedula.get(),estudiantes)
    if estudianteEncontrado == None:
        messagebox.showwarning(title="IMPORTANTE", message="No existe el estudiante")
    else:
        partesEstudiante=estudianteEncontrado.split("#")
        limpiar()
        txtCedula.insert(0,partesEstudiante[0])
        txtNombre.insert(0,partesEstudiante[1])
        txtApellido.insert(0,partesEstudiante[2])
        txtNota1.insert(0,partesEstudiante[3])
        txtNota2.insert(0,partesEstudiante[4])
        txtNota3.insert(0,partesEstudiante[5])
        txtInasistencias.insert(0,partesEstudiante[6])
        lblTotal.config(text=partesEstudiante[7])
        

def obtenerCadena(txtInfo,lblError,minimo):
    valor=txtInfo.get()
    if len(valor)>=minimo:
        lblError.config(text="")
        return valor
    else:
        lblError.config(text=f"Debe ingresar al menos {minimo} caracteres")
        return None
    
def fnObtenerFloat(txtInfo,lblError,desde,hasta):
    valorFloat=None
    try:
        valorFloat=float(txtInfo.get())
        if valorFloat>=desde and valorFloat<=hasta:
            lblError.config(text="")
            return valorFloat
        else:
            lblError.config(text=f"Debe ingresar un valor entre {desde} y {hasta}")
    except:
        lblError.config(text="Debe ingresar un número")
    return valorFloat

def fnObtenerEntero(txtInfo, lblError, desde, hasta=None):
    valorEntero = None
    try:
        valorEntero = int(txtInfo.get())
        if hasta != None:
            if valorEntero >= desde and valorEntero <= hasta:
                lblError.config(text="")
                return valorEntero
            else:
                lblError.config(text=f"Debe ingresar un valor entre {desde} y {hasta}")
        elif valorEntero >= desde:
            lblError.config(text="")
            return valorEntero
        else:
            lblError.config(text=f"Debe ingresar un valor mayor o igual que {desde}")
    except ValueError:
        lblError.config(text="Debe ingresar un número entero")
    return valorEntero


#FUNCIONES
def fnGuardar():
    cedula=obtenerCadena(txtCedula,lblErrorCedula,10)
    nombre=obtenerCadena(txtNombre,lblErrorNombre,3)
    apellido=obtenerCadena(txtApellido,lblErrorApellido,3)
    nota1=fnObtenerFloat(txtNota1,lblErrorNota1,0,10)
    nota2=fnObtenerFloat(txtNota2,lblErrorNota2,0,10)
    nota3=fnObtenerFloat(txtNota3,lblErrorNota3,0,10)
    inasistencias=fnObtenerEntero(txtInasistencias,lblErrorInasistencias,0)
    estEncontrado=buscarEstudiante(cedula,estudiantes)
    if estEncontrado == None: #no existe en la lista
        if nota1!=None and nota2!=None and nota3!=None and nombre!=None and apellido!=None and cedula!=None and inasistencias!=None:
            #el promedio se calcula solo cuando todos los datos son válidos
            Promedio=calcularTotal(nota1,nota2,nota3,inasistencias)
            estudiantes.append(f"{cedula}#{nombre}#{apellido}#{nota1}#{nota2}#{nota3}#{inasistencias}#{Promedio}")
            lblTotal.config(text=Promedio)
            actualizarLista()
            messagebox.showinfo(title="IMPORTANTE", message=f"Estudiante Guardado")
    else:
        messagebox.showwarning(title="IMPORTANTE", message=f"Ya existe el estudiante con la cedula {cedula}")

def actualizarLista():
    #muestra todos los estudiantes en la tabla de la pestaña LISTA y el promedio del curso
    for fila in tablaEstudiantes.get_children():
        tablaEstudiantes.delete(fila)
    for est in estudiantes:
        partes=est.split("#")
        tablaEstudiantes.insert("",END,values=(partes[0],partes[1],partes[2],partes[3],partes[4],partes[5],partes[6],partes[7]))
    lblPromedioCurso.config(text=f"Promedio del curso: {calcularPromedioCurso(estudiantes)}")

def limpiar():
    txtCedula.delete(0,END)
    txtNombre.delete(0,END)
    txtApellido.delete(0,END)
    txtNota1.delete(0,END)
    txtNota2.delete(0,END)
    txtNota3.delete(0,END)
    txtInasistencias.delete(0,END)
    lblTotal.config(text="")

def fnNuevo():
    limpiar()

#GRAFICA
ventana=Tk()
ventana.title("NOTAS")
ventana.geometry("720x420")
tabControl=ttk.Notebook(ventana)
tab1=ttk.Frame(tabControl)
tab2=ttk.Frame(tabControl)
tabControl.add(tab1,text="REGISTRO")
tabControl.add(tab2,text="LISTA")
tabControl.pack(expand = 1, fill ="both") 
#TAB REGISTRO
frRegistro= Frame(tab1)
frRegistro.place(x=100,y=100)
lblCedula=ttk.Label(frRegistro,text="CEDULA:")
lblNombre=ttk.Label(frRegistro,text="NOMBRE:")
lblApellido=ttk.Label(frRegistro,text="APELLIDO:")
lblNota1=ttk.Label(frRegistro,text="NOTA 1:")
lblNota2=ttk.Label(frRegistro,text="NOTA 2:")
lblNota3=ttk.Label(frRegistro,text="NOTA 3:")
lblInsasistencias=ttk.Label(frRegistro,text="INASISTENCIAS:")
lblTituloPromedio=ttk.Label(frRegistro,text="PROMEDIO:")
lblTotal=ttk.Label(frRegistro,text="0.00",foreground="blue")

txtCedula=ttk.Entry(frRegistro)
txtNombre=ttk.Entry(frRegistro)
txtApellido=ttk.Entry(frRegistro)
txtNota1=ttk.Entry(frRegistro)
txtNota2=ttk.Entry(frRegistro)
txtNota3=ttk.Entry(frRegistro)
txtInasistencias=ttk.Entry(frRegistro)
lblErrorCedula=ttk.Label(frRegistro,text="",foreground="red")
lblErrorNombre=ttk.Label(frRegistro,text="",foreground="red")
lblErrorApellido=ttk.Label(frRegistro,text="",foreground="red")
lblErrorNota1=ttk.Label(frRegistro,text="",foreground="red")
lblErrorNota2=ttk.Label(frRegistro,text="",foreground="red")
lblErrorNota3=ttk.Label(frRegistro,text="",foreground="red")
lblErrorInasistencias=ttk.Label(frRegistro,text="",foreground="red")
frBotones=Frame(frRegistro)
btnGuardar=ttk.Button(frBotones,text="GUARDAR",width=20,command=fnGuardar)
btnNuevo=ttk.Button(frBotones,text="NUEVO",width=20,command=fnNuevo)
btnBuscar=ttk.Button(frBotones,text="BUSCAR",width=20,command=fnBuscar)
btnGuardar.grid(row=0,column=0,padx=10)
btnNuevo.grid(row=0,column=1,padx=10)
btnBuscar.grid(row=0,column=2,padx=10)

lblCedula.grid(row=2,column=1,padx=30)
txtCedula.grid(row=2,column=2,pady=2)
lblErrorCedula.grid(row=2,column=3)
lblNombre.grid(row=3,column=1,pady=2)
txtNombre.grid(row=3,column=2)
lblErrorNombre.grid(row=3,column=3)
lblApellido.grid(row=4,column=1,pady=2)
txtApellido.grid(row=4,column=2)
lblErrorApellido.grid(row=4,column=3)
lblNota1.grid(row=5,column=1,pady=2)
lblErrorApellido.grid(row=4,column=3)
txtNota1.grid(row=5,column=2)
lblErrorNota1.grid(row=5,column=3)
lblNota2.grid(row=6,column=1,pady=2)
txtNota2.grid(row=6,column=2)
lblErrorNota2.grid(row=6,column=3)
lblNota3.grid(row=7,column=1,pady=2)
txtNota3.grid(row=7,column=2)
lblErrorNota3.grid(row=7,column=3)
lblInsasistencias.grid(row=8,column=1)
txtInasistencias.grid(row=8,column=2)
lblErrorInasistencias.grid(row=8,column=3)
lblTituloPromedio.grid(row=9,column=1)
lblTotal.grid(row=9,column=2)
frBotones.grid(row=10,column=0,columnspan=4,pady=10)

#TAB LISTA
columnas=("cedula","nombre","apellido","nota1","nota2","nota3","faltas","promedio")
tablaEstudiantes=ttk.Treeview(tab2,columns=columnas,show="headings",height=12)
for col,titulo,ancho in zip(columnas,["CEDULA","NOMBRE","APELLIDO","NOTA 1","NOTA 2","NOTA 3","FALTAS","PROMEDIO"],[100,90,90,60,60,60,60,80]):
    tablaEstudiantes.heading(col,text=titulo)
    tablaEstudiantes.column(col,width=ancho,anchor="center")
tablaEstudiantes.pack(padx=10,pady=10,fill="both",expand=True)
lblPromedioCurso=ttk.Label(tab2,text="",foreground="blue")
lblPromedioCurso.pack(pady=5)
actualizarLista()

ventana.mainloop()


