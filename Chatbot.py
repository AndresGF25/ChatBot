import nltk
import tkinter as tk
from tkinter import scrolledtext
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer


nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')

lematizador = WordNetLemmatizer()

def procesar_texto(texto):
    tokens = word_tokenize(texto.lower())
    lematizar = [lematizador.lemmatize(palabra) for palabra in tokens]
    return lematizar
def dialogo(lematizar):
    if "hola" in lematizar:
        return "¡Hola! Soy el chatAndres. ¿En qué puedo ayudarte?"
    elif "como" in lematizar and "estas" in lematizar:
        return "Estoy muy bien, gracias por preguntar. ¿Y tú?"
    elif "bien" in lematizar:
        return "¡Me alegra escuchar eso! 😃"
    elif "nombre" in lematizar:
        return "Me llamo ChatAndres, tu pequeño chatbot."
    elif "que" in lematizar and "haces" in lematizar:
        return "Estoy aquí para conversar contigo y ayudarte con preguntas básicas."
    elif "adios" in lematizar or "salir" in lematizar:
        return "Adiós 👋, ¡que tengas un buen día!"
    elif "gracias" in lematizar:
        return "¡De nada! Para eso estoy. 🙌"
    elif "quien" in lematizar and "eres" in lematizar:
        return "Soy un chatbot simple hecho en Python con NLTK y Tkinter."
    elif "ayuda" in lematizar:
        return "Claro, puedes preguntarme cosas como: 'hola', 'cómo estás', 'qué haces', 'adiós'."
    else:
        return "No entendí 😅, ¿puedes repetirlo de otra forma?"

def enviar_mensaje():
    entrada_usuario = entrada.get()
    if entrada_usuario.strip() == "":
        return
    
    chat_area.insert(tk.END, f"Tú: {entrada_usuario}\n")
    
    lematizar_usuario = procesar_texto(entrada_usuario)
    respuesta = dialogo(lematizar_usuario)
    chat_area.insert(tk.END, f"ChatAndres: {respuesta}\n\n")
    
    entrada.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("ChatAndres 🤖")
ventana.geometry("500x500")

chat_area = scrolledtext.ScrolledText(ventana, wrap=tk.WORD, width=60, height=20, state="normal")
chat_area.pack(pady=10)
chat_area.insert(tk.END, "ChatAndres: ¡Hola! Soy el chatAndres. ¿En qué puedo ayudarte?")

entrada = tk.Entry(ventana, width=50)
entrada.pack(side=tk.LEFT, padx=10, pady=10)

boton_enviar = tk.Button(ventana, text="Enviar", command=enviar_mensaje)
boton_enviar.pack(side=tk.LEFT)

ventana.mainloop()
