import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk, Label, Entry, Button, Frame, LEFT, StringVar, OptionMenu
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.widgets import Slider

# de la Torre Máximo César leg 53522

# Parámetros iniciales
tasa_bits = 1
ganancia = 2
nivel_ruido = 0  # Nivel inicial de ruido
tiempo_bit = 1  # Definir explícitamente un tiempo de bit en segundos

# Conversión de texto a bits
def texto_a_bits(texto):
    if not texto:  # Validar si el texto está vacío
        print("Advertencia: El texto de entrada está vacío.")
        return np.array([])  # Retorna un array vacío si no hay texto

    # Convertir el texto a bytes en UTF-8
    bytes_utf8 = texto.encode('utf-8')

    # Convertir cada byte en su representación binaria de 8 bits
    bits = ''.join(format(byte, '08b') for byte in bytes_utf8)

    # Convertir la cadena de bits en una lista de enteros (0s y 1s)
    return np.array([int(b) for b in bits])


def bits_a_texto(bits):
    # Convertir los bits en una cadena binaria
    bits_str = ''.join(str(b) for b in bits)

    # Dividir la cadena de bits en bytes de 8 bits
    bytes_list = [bits_str[i:i+8] for i in range(0, len(bits_str), 8)]

    # Convertir cada byte binario a su valor decimal y luego a un carácter
    texto = ''.join(chr(int(byte, 2)) for byte in bytes_list)

    return texto




# Codificación Unipolar NRZ
def codificacion_unipolar_nrz(bits):

    print(f"Señal codificada: {bits}")  # Imprimir señal codificada 
    return np.array([ganancia if b == 1 else 0 for b in bits])

def decodificacion_unipolar_nrz(senal_recibida):
    
    print(f"Bits decodificados: {senal_recibida}")
    return np.array([1 if muestra >= ganancia / 2 else 0 for muestra in senal_recibida])

# Codificación NRZ-L
def codificacion_nrz_l(bits):
    print(f"Entrada de bits para codificación: {bits}")
    return np.array([-ganancia if b == 0 else ganancia for b in bits])

def decodificacion_nrz_l(senal_recibida):
    print(f"Bits decodificados: {senal_recibida}")
    return np.array([1 if muestra > 0 else 0 for muestra in senal_recibida])

# Codificación NRZ-I
def codificacion_nrz_i(bits):
    print(f"Entrada de bits para codificación: {bits}")
    senal = []
    nivel_actual = ganancia  # Nivel inicial fijo en ganancia
    
    for bit in bits:
        if bit == 1:
            nivel_actual = -nivel_actual  # Invertir el nivel si el bit es 1
        senal.append(nivel_actual)
    
    print(f"Señal codificada: {senal}")  # Imprimir señal codificada
    return np.array(senal)

def decodificacion_nrz_i(senal_recibida):
    bits = []
    nivel_anterior = senal_recibida[0]  # Usar el primer nivel como referencia inicial
    print(f"Nivel inicial de referencia: {nivel_anterior}")
    
    # Decodificar los bits basados en los cambios de nivel
    for muestra in senal_recibida[1:]:
        if muestra != nivel_anterior:  # Si la señal cambia, es un 1
            bits.append(1)
            nivel_anterior = muestra  # Actualizar el nivel de referencia
        else:
            bits.append(0)  # Si la señal no cambia, es un 0

    # Agregar el bit inicial conocido explícitamente como 0
    bits.insert(0, 0)  # Insertar el bit de sincronización explícito
    print(f"Bits decodificados: {senal_recibida}")
    return np.array(bits)




# Codificación Bipolar AMI
def codificacion_bipolar_ami(bits):
    print(f"Entrada de bits para codificación: {bits}")
    senal = []
    nivel_actual = ganancia
    for bit in bits:
        if bit == 0:
            senal.append(0)
        else:
            senal.append(nivel_actual)
            nivel_actual = -nivel_actual

    print(f"Señal codificada: {senal}")  # Imprimir señal codificada  
    return np.array(senal)

def decodificacion_unipolar_nrz(senal_recibida):
    return np.array([1 if muestra >= ganancia / 2 else 0 for muestra in senal_recibida])

def decodificacion_nrz_l(senal_recibida):
    return np.array([1 if muestra > 0 else 0 for muestra in senal_recibida])

def decodificacion_nrz_i(senal_recibida):
    bits = []
    nivel_anterior = senal_recibida[0]
    for muestra in senal_recibida[1:]:
        if muestra != nivel_anterior:
            bits.append(1)
            nivel_anterior = muestra
        else:
            bits.append(0)
    bits.insert(0, 0)  # Asume que el primer bit es 0
    return np.array(bits)

def decodificacion_bipolar_ami(senal_recibida):
    bits = []
    umbral = ganancia / 2  # Umbral para decidir entre 0 y 1
    for muestra in senal_recibida:
        if abs(muestra) < umbral:
            bits.append(0)
        else:
            bits.append(1)
    return np.array(bits)





# Ruido

def agregar_ruido(senal, nivel_ruido):
    if nivel_ruido == 0:
        return senal  # Sin ruido, devuelve la señal original
    ruido = np.random.normal(0, nivel_ruido, senal.shape)  # Generar ruido blanco
    senal_con_ruido = senal + ruido  # Añadir ruido a la señal
    return senal_con_ruido  # Devolver la señal con ruido sin binarizar





# Mostrar bits decodificados en la interfaz
def mostrar_bits_decodificados(bits_originales, bits_decodificados):
    for widget in frame_bits_decodificados.winfo_children():
        widget.destroy()
    for i, (bit_original, bit_decodificado) in enumerate(zip(bits_originales, bits_decodificados)):
        color = "red" if bit_original != bit_decodificado else "black"
        bit_label = Label(frame_bits_decodificados, text=str(bit_decodificado), fg=color, font=("Arial", 14))
        bit_label.pack(side=LEFT, padx=1)

    
  

# Graficar señal codificada SIN RUIDO y CON RUIDO según la codificación seleccionada

def graficar_senal_con_ruido(texto, nivel_ruido):
    bits = texto_a_bits(texto)
    
    if len(bits) == 0:
        print("Error: No se generaron bits. Asegúrese de ingresar texto válido.")
        return

    texto_bits = ' '.join(map(str, bits))
    etiqueta_bits.config(text=f"Bits transmitidos: {texto_bits}")
    
    for widget in frame_bits_transmitidos.winfo_children():
        widget.destroy()
    
    for bit in bits:
        bit_label = Label(frame_bits_transmitidos, text=str(bit), font=("Arial", 14), bg="white")
        bit_label.pack(side=LEFT, padx=1)
    
    codificaciones = {
        "Unipolar NRZ": (codificacion_unipolar_nrz, decodificacion_unipolar_nrz),
        "NRZ-L": (codificacion_nrz_l, decodificacion_nrz_l),
        "NRZ-I": (codificacion_nrz_i, decodificacion_nrz_i),
        "AMI": (codificacion_bipolar_ami, decodificacion_bipolar_ami),
    }
    codificar, decodificar = codificaciones[modo_codificacion.get()]
    senal_codificada = codificar(bits)

    if modo_codificacion.get() == "NRZ-I":
        mensaje_codificacion.config(
            text="La codificación NRZ-I invierte el nivel de voltaje con bit = 1. No hay inversión para el 0"
        )
    else:
        mensaje_codificacion.config(text="")

    # Agregar ruido
    senal_con_ruido = agregar_ruido(senal_codificada, nivel_ruido)

    bits_decodificados = decodificar(senal_con_ruido)
    mostrar_bits_decodificados(bits, bits_decodificados[:len(bits)])    
    texto_recuperado = bits_a_texto(bits_decodificados[:len(bits)])
    etiqueta_texto_recuperado.config(
        text=f"Texto recibido ({modo_codificacion.get()}): {texto_recuperado}"
    )

    if len(senal_codificada) % 2 == 0:
        senal_codificada = np.append(senal_codificada, senal_codificada[-1])
        senal_con_ruido = np.append(senal_con_ruido, senal_con_ruido[-1])

    # Calcular límites comunes
    amplitud_maxima = max(max(senal_codificada), max(senal_con_ruido))
    amplitud_minima = min(min(senal_codificada), min(senal_con_ruido))
    limite_y = max(abs(amplitud_maxima), abs(amplitud_minima)) + 1

    # Graficar señal sin ruido
    x = np.arange(len(senal_codificada))
    ejes[0].clear()
    ejes[0].step(x, senal_codificada, where='post')
    ejes[0].set_xticks(np.arange(0, len(bits) * tiempo_bit + tiempo_bit, tiempo_bit))
    ejes[0].set_title(f"Señal Codificada {modo_codificacion.get()} sin Ruido")
    ejes[0].set_xlabel("Tiempo (segundos)")
    ejes[0].set_ylabel("Nivel de Voltaje")
    ejes[0].set_ylim(-limite_y, limite_y)
    ejes[0].grid(True, axis='x', linestyle='--', color='gray', alpha=0.5)
    
    for i, bit in enumerate(bits):
        ejes[0].text((i + 0.5) * tiempo_bit, 0.5, str(bit), ha='center', va='center', fontsize=8, color='blue')

    # Graficar señal con ruido
    ejes[1].clear()
    ejes[1].step(x, senal_con_ruido, label="Señal con Ruido", color='black', where='post')
    ejes[1].set_xticks(np.arange(0, len(bits) * tiempo_bit + tiempo_bit, tiempo_bit))
    ejes[1].grid(True, axis='x', linestyle='--', color='gray', alpha=0.5)
    ejes[1].set_title(f"Señal Codificada {modo_codificacion.get()} con Ruido (Nivel de Ruido: {nivel_ruido})", pad=20)
    ejes[1].set_xlabel("Tiempo (segundos)")
    ejes[1].set_ylabel("Nivel de Voltaje")
    ejes[1].set_ylim(-limite_y, limite_y)

    for i, (bit_original, bit_decodificado) in enumerate(zip(bits, bits_decodificados)):
        color = "red" if bit_original != bit_decodificado else "black"
        ejes[1].text((i + 0.5) * tiempo_bit, 0.5, str(bit_decodificado), fontsize=8, ha='center', color=color)

    canvas.draw()




# Función para actualizar la gráfica al mover el slider de ruido
def actualizar_grafica(val):
    texto = entrada.get()
    nivel_ruido = slider_ruido.val  # Obtener el nivel de ruido
    graficar_senal_con_ruido(texto, nivel_ruido)



# Configuración de la ventana principal
ventana = Tk()
ventana.title("Codificación y Decodificación de Línea")
ventana.geometry("1000x800")
ventana.config(bg='white')


# Frame principal que divide la ventana en dos columnas

frame_izquierdo = Frame(ventana, bg='blue')  # Frame para los elementos alineados a la izquierda
frame_izquierdo.pack(side='left', fill='y', padx=20)

frame_derecho = Frame(ventana, bg='blue')  # Frame para los elementos alineados a la derecha
frame_derecho.pack(side='right', fill='y', padx=20)

# Elementos en el frame izquierdo

Label(frame_izquierdo, text="Texto a enviar:", font=("Arial", 14), bg='white').pack(pady=10, anchor='w')
entrada = Entry(frame_izquierdo, font=("Arial", 14), width=20, justify='center')
entrada.pack(pady=5, anchor='w')
entrada.insert(0, "")

def validar_y_graficar():
    texto = entrada.get().strip()  # Obtiene el texto del campo y elimina espacios innecesarios
    if not texto:
        # Muestra el mensaje de error en el campo de entrada
        entrada.delete(0, 'end')  # Limpia el contenido actual del campo
        entrada.insert(0, "Campo de texto vacío.")  # Inserta el mensaje de error
        entrada.config(fg="red")  # Cambia el color del texto a rojo para indicar el error
        return
    
    # Restablece el estilo si la validación pasa
    entrada.config(fg="black")  # Restaura el color del texto al color normal
    graficar_senal_con_ruido(texto, slider_ruido.val)  # Llama a la función original si pasa la validación


Button(
    frame_izquierdo,
    text="Generar Gráfica",
    command=lambda: validar_y_graficar(),  # Llama a una función auxiliar para validar y graficar
    font=("Arial", 14),
    bg='lightblue',
    fg='black'
).pack(pady=5, anchor='w')


Label(frame_izquierdo, text="Seleccionar Codificación:", font=("Arial", 14), bg='white').pack(pady=5, anchor='w')
modo_codificacion = StringVar(ventana)
modo_codificacion.set("Unipolar NRZ")
menu_codificacion = OptionMenu(
    frame_izquierdo, modo_codificacion, 
    "Unipolar NRZ", "NRZ-L", "NRZ-I", "AMI"
)
menu_codificacion.pack(pady=5, anchor='w')

# Elementos en el frame derecho

etiqueta_bits = Label(frame_derecho, text="Bits transmitidos:", font=("Arial", 14), bg='white')
etiqueta_bits.pack(pady=5, anchor='w')  # Alineación derecha

# Frame adicional para mostrar los bits transmitidos
frame_bits_transmitidos = Frame(frame_derecho, bg='white')  # Se define dentro de `frame_derecho`
frame_bits_transmitidos.pack(padx=20, pady=5, anchor='w')  # Alineación izquierda

# Frame adicional para mostrar bits decodificados con errores
Label(frame_derecho, text="Bits Decodificados (Errores en rojo):", font=("Arial", 14), bg='white').pack(pady=5, anchor='w')
frame_bits_decodificados = Frame(frame_derecho, bg='white')  # Se define dentro de `frame_derecho`
frame_bits_decodificados.pack(padx=20, pady=5, anchor='w')


etiqueta_texto_recuperado = Label(frame_derecho, text="Texto recibido:", font=("Arial", 14), bg='white')
etiqueta_texto_recuperado.pack(pady=5, anchor='w')  # Alineación derecha


# Crear figura y ejes de matplotlib
figura, ejes = plt.subplots(2, 1, figsize=(10, 7))
plt.subplots_adjust(left=0.1, bottom=0.15, top=0.9, hspace=0.6)
canvas = FigureCanvasTkAgg(figura, master=ventana)
canvas.draw()
canvas.get_tk_widget().pack()

# Ajustamos el slider para controlar el SNR en lugar del ruido directo
ax_slider_ruido = plt.axes([0.2, 0.02, 0.65, 0.03], facecolor="lightgoldenrodyellow")
slider_ruido = Slider(ax_slider_ruido, "Nivel de Ruido", 0, 1, valinit=nivel_ruido)  # Nivel de ruido de 0 a 2
slider_ruido.on_changed(actualizar_grafica)


# Label para mensajes adicionales según codificación
mensaje_codificacion = Label(frame_izquierdo, text="", font=("Arial", 14), bg='white', fg='blue', wraplength=300)  # Ajusta wraplength según el tamaño
mensaje_codificacion.pack(pady=10)

ventana.mainloop()
