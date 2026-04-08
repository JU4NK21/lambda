import tkinter as Ventana
#Zona de funciones
def inicio_sesion(dato): 
    print("Se ha iniciado la sesion del usuario...")
    print(dato)

#Crear la ventana
obj_ventana = Ventana.Tk()
obj_ventana.title("Inicio de sesion")
obj_ventana.geometry("800x800")
obj_ventana.config(bg="red")

#crear los widgets --> elementos de interracion con el usuario
label_usuario = Ventana.Label(obj_ventana, text="Escriba el usuario")
label_usuario.pack()
entry_usuario = Ventana.Entry(obj_ventana)
entry_usuario.pack()
dato_usuario = entry_usuario.get()

label_contraseña = Ventana.Label(obj_ventana, text="Escriba la contraseña")
label_contraseña.pack()
entry_contraseña = Ventana.Entry(obj_ventana)
entry_contraseña.pack()

boton_inicio = Ventana.Button(obj_ventana, text = "Inicio Sesion", command= lambda : inicio_sesion(dato_usuario))#Si usan argumentos --> Usar lambda
boton_inicio.pack()

obj_ventana.mainloop()#ir al final del proyecto