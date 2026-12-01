# Detalle final para el regalo de cumpleaños de Arya

# Importe de paquetes
import sys
import tkinter as tk

# Control de aparición del texto + color
VELOCIDAD_MS = 38
TICK_DIBUJO_MS = 15
LOTE_DIBUJO = 5
PASOS_BRILLO = 12
BRILLO_MS = 35
PAUSA_PUNTUACION_MS = 220
PAUSA_SALTO_MS = 350
ESPERA_BOTON_MS = 1500

BG = "#1b1033"
FG = "#f4ecff"
ORO = "#ffd166"
ROJO = "#ff2d2d"
NEON = (255, 60, 190)
DESTELLO = (255, 238, 250)

DIBUJO = r"""           ------------          -----------------       
       ////-          -\\\\   ///-               \\\\    
      //                  \\///                     \\\  
     |/                                               \\ 
    ||                                                 \|
    |        \\\                                        |
    |          \\|                                      |
    |\          //                                      |
     \\       ///                                      ||
      \\\                                             // 
        \\\\                                         //  
           --\                                    ////   
                                            -------      
                                     /-------            
                                 /////                   
                               ///                       
                             ///                         
                            //                |          
                           |/                 |          
                           |                  |          
                           |\                //          
                            \\\            ///           
                              \\---------///             
                                   --                    """

# Textito
TEXTO = """{t}Hola de nuevo;{/t} 

Escribo este texto el día 29/11/2026, sobre las 11:00AM. Tu ahora mismo estás dormida (o eso asumo). Cada día queda menos para tu cumpleaños, aunque creo que por mi parte fui demasiado impulsivo al hacerte todo este regalo, ya que realmente no me queda mucho para terminarlo.

Me hubiera gustado añadir algo que te gustase, pero lamentablemente no te conozco lo suficiente, al menos no en estas fechas. Espero que en un futuro no tan lejano, confíes más en mí en ese aspecto. A veces, en el fondo, tengo esa sensación de precaución que aspiras tener. ¿Es normal, no? Tan solo me llama bastante la atención.

Por mi parte, no tengo mucho más que ofrecerte o comentarte. Como dije en uno de los scripts anteriores, me encantaría hacer bastantes cosas contigo, poder guardar memorias, recuerdos... Esas chorradas para poder hacer algo con ello en algún futuro. ¡A mi me encantaría! No sé si tengas la misma visión que yo.

Todo es cuestión de lo que tu decidas, {r}abogada 67{/r}. Recuerda decirme qué tal te pareció todo, estoy dispuesto a mejorar mis próximos regalos o detalles para encajar más en tus gustos :D.

Hasta entonces, ¡Recuerda que {r}se te quiere, Arya{/r}!

"""

ETIQUETAS_VALIDAS = {"r", "t"}

# Definiciones para el ajusto de las letras (color, formato, etc...) 
def parsear(texto):
    resultado = []
    activas = []
    i = 0
    while i < len(texto):
        if texto[i] == "{":
            fin = texto.find("}", i)
            nombre = texto[i + 1:fin]
            if nombre.startswith("/") and nombre[1:] in ETIQUETAS_VALIDAS:
                if nombre[1:] in activas:
                    activas.remove(nombre[1:])
                i = fin + 1
                continue
            if nombre in ETIQUETAS_VALIDAS:
                activas.append(nombre)
                i = fin + 1
                continue
        resultado.append((texto[i], tuple(activas)))
        i += 1
    return resultado

# Qué mierda he hecho aquí... Ni ya me acuerdo :'(
def mezclar(c1, c2, f):
    return tuple(int(a + (b - a) * f) for a, b in zip(c1, c2))


def a_hex(c):
    return "#%02x%02x%02x" % c

# Configuración gráfica del programa (lo que se ve)
class Nota:
    def __init__(self, root):
        self.root = root
        root.title("💌 Nota")
        root.configure(bg=BG)
        root.geometry("900x760")
        root.minsize(640, 480)
        root.protocol("WM_DELETE_WINDOW", self.cerrar)

        marco = tk.Frame(root, bg=BG)
        marco.pack(fill="both", expand=True, padx=30, pady=(25, 10))

        self.texto = tk.Text(
            marco, wrap="word", bg=BG, fg=FG, bd=0, highlightthickness=0,
            font=("Georgia", 14), spacing1=2, spacing3=4, padx=10, pady=5,
            cursor="arrow", insertwidth=0, state="disabled",
        )
        self.texto.pack(fill="both", expand=True)

        self.texto.tag_configure("r", foreground=ROJO, underline=True,
                                 font=("Georgia", 14, "bold"))
        self.texto.tag_configure("t", foreground=ORO, font=("Georgia", 18, "bold"))

        self.lineas_dibujo = DIBUJO.split("\n")
        self.texto.tag_configure(
            "dib", justify="center", font=("Courier New", 12, "bold"),
            spacing1=0, spacing3=0,
        )
        self.texto.tag_configure("centro", justify="center")
        self.texto.tag_raise("r")

        self.pie = tk.Frame(root, bg=BG, height=70)
        self.pie.pack(fill="x", pady=(0, 15))
        self.pie.pack_propagate(False)

        self.caracteres = parsear(TEXTO)
        self.indice = 0
        self.fila = 0
        self.columna = 0
        self.contador = 0
        self.activos = []
        self.dibujo_listo = False
        self.root.after(600, self.escribir)

    def escribir(self):
        if self.indice >= len(self.caracteres):
            self.texto.configure(state="normal")
            self.texto.insert("end", "\n", "centro")
            self.texto.configure(state="disabled")
            self.root.after(500, self.dibujar)
            return

        caracter, etiquetas = self.caracteres[self.indice]
        self.indice += 1

        self.texto.configure(state="normal")
        try:
            self.texto.insert("end", caracter, etiquetas)
        except tk.TclError:
            pass
        self.texto.configure(state="disabled")
        self.texto.see("end")

        espera = VELOCIDAD_MS
        if caracter in ".,!?;:":
            espera += PAUSA_PUNTUACION_MS
        elif caracter == "\n":
            espera += PAUSA_SALTO_MS
        self.root.after(espera, self.escribir)
    # Dibujo de símbolo (nickname) de Arya
    def dibujar(self):
        if self.contador == 0 and self.fila == 0 and self.columna == 0:
            self.desvanecer()

        insertados = 0
        self.texto.configure(state="normal")
        while self.fila < len(self.lineas_dibujo) and insertados < LOTE_DIBUJO:
            linea = self.lineas_dibujo[self.fila]
            if self.columna >= len(linea):
                self.texto.insert("end", "\n", "dib")
                self.fila += 1
                self.columna = 0
                continue
            caracter = linea[self.columna]
            self.columna += 1
            if caracter == " ":
                self.texto.insert("end", " ", "dib")
                continue
            etiqueta = "c%d" % self.contador
            self.contador += 1
            self.texto.tag_configure(etiqueta, foreground=a_hex(DESTELLO))
            self.texto.insert("end", caracter, ("dib", etiqueta))
            self.activos.append([etiqueta, 0])
            insertados += 1
        self.texto.configure(state="disabled")
        self.texto.see("end")

        if self.fila >= len(self.lineas_dibujo):
            self.dibujo_listo = True
            self.root.after(ESPERA_BOTON_MS, self.mostrar_boton)
        else:
            self.root.after(TICK_DIBUJO_MS, self.dibujar)

    def desvanecer(self):
        restantes = []
        for item in self.activos:
            item[1] += 1
            color = mezclar(DESTELLO, NEON, min(item[1] / PASOS_BRILLO, 1))
            self.texto.tag_configure(item[0], foreground=a_hex(color))
            if item[1] < PASOS_BRILLO:
                restantes.append(item)
        self.activos = restantes
        if not (self.dibujo_listo and not self.activos):
            self.root.after(BRILLO_MS, self.desvanecer)
    
    def mostrar_boton(self): # -> Botón de cierre (configuración)
        self.boton = tk.Button(
            self.pie, text="", width=22, font=("Georgia", 13, "bold"),
            bg=ROJO, fg="white", activebackground="#ff5c5c",
            activeforeground="white", relief="flat", bd=0, pady=8,
            cursor="hand2", command=self.cerrar,
        )
        self.boton.pack(pady=8)
        self.etiqueta = "Cerrar este programa"
        self.pos_etiqueta = 0
        self.escribir_boton()

    def escribir_boton(self):
        if self.pos_etiqueta > len(self.etiqueta):
            return
        self.boton.configure(text=self.etiqueta[:self.pos_etiqueta])
        self.pos_etiqueta += 1
        self.root.after(VELOCIDAD_MS + 30, self.escribir_boton)

    def cerrar(self):
        self.root.destroy()
        sys.exit(0)


if __name__ == "__main__":
    ventana = tk.Tk()
    Nota(ventana)
    ventana.mainloop()

# Ya no se me ocurre que meter, jeje. Sorry!
