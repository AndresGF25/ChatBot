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
        return "¡Hola crack! Soy tu ChatFútbol ⚽. ¿Quieres aprender de la historia del fútbol?"
    elif "como" in lematizar and "estas" in lematizar:
        return "¡Estoy listo para hablar de goles, mundiales y leyendas! 😃"
    elif "bien" in lematizar:
        return "¡Perfecto! Entonces hablemos de fútbol ⚽."
    elif "quien" in lematizar and "eres" in lematizar:
        return "Soy ChatFútbol, tu guía de la historia del deporte más popular del mundo 🌍⚽."

    elif "origen" in lematizar or "historia" in lematizar:
        return "El fútbol moderno nació en Inglaterra en 1863, cuando se fundó la Football Association. Pero juegos parecidos existían en China, Egipto y Grecia hace miles de años."
    elif "primer" in lematizar and "mundial" in lematizar:
        return "El primer Mundial se jugó en 1930 en Uruguay 🇺🇾. Participaron 13 selecciones y Uruguay fue campeón."
    elif "mundial" in lematizar and "campeon" in lematizar:
        return "Brasil es el máximo campeón de la historia con 5 Copas del Mundo. Le siguen Alemania e Italia con 4."
    elif "mundial" in lematizar:
        return "El Mundial es el torneo más importante de selecciones, jugado cada 4 años desde 1930."
    elif "club" in lematizar or "equipo" in lematizar:
        return "Clubes históricos incluyen: Real Madrid 🇪🇸 (14 Champions League), AC Milan 🇮🇹, Boca Juniors 🇦🇷 y Santos 🇧🇷."
    elif "balon" in lematizar and "oro" in lematizar:
        return "El Balón de Oro premia al mejor jugador del mundo desde 1956. Messi es el máximo ganador con 8 trofeos."
    
    elif "maradona" in lematizar:
        return "Maradona es una leyenda argentina. Condujo a su país a ganar el Mundial 1986. Su 'Gol del Siglo' es inolvidable."
    elif "pele" in lematizar:
        return "Pelé ganó 3 Mundiales (1958, 1962, 1970) con Brasil 🇧🇷. Marcó más de 1000 goles en su carrera."
    elif "messi" in lematizar:
        return "Messi ganó el Mundial 2022 con Argentina 🇦🇷. Es considerado uno de los mejores de la historia."
    elif "cristiano" in lematizar or "ronaldo" in lematizar:
        return "Cristiano Ronaldo es ícono de Portugal 🇵🇹. Ha sido goleador histórico de la Champions League."
    elif "zidane" in lematizar:
        return "Zinedine Zidane fue figura de Francia 🇫🇷 y campeón mundial en 1998. También destacó como DT del Real Madrid."
    
    elif "regla" in lematizar:
        return "El fútbol se juega 11 vs 11 durante 90 minutos. Gana quien marque más goles. El fuera de juego es una de las reglas más polémicas."
    
    elif "adios" in lematizar or "salir" in lematizar:
        return "Adiós 👋 ¡Que viva el fútbol siempre! ⚽"
    elif "gracias" in lematizar:
        return "¡De nada crack! ⚽🙌"
    elif "ayuda" in lematizar:
        return "Puedes preguntarme sobre: origen del fútbol, primer mundial, campeones, clubes, Balón de Oro, Maradona, Pelé, Messi..."
    else:
        return "No entendí 😅. Pregúntame algo sobre la historia del fútbol ⚽."


def enviar_mensaje():
    entrada_usuario = entrada.get()
    if entrada_usuario.strip() == "":
        return
    
    chat_area.insert(tk.END, f"👤 Tú: {entrada_usuario}\n", "usuario")
    
    lematizar_usuario = procesar_texto(entrada_usuario)
    respuesta = dialogo(lematizar_usuario)
    chat_area.insert(tk.END, f"🤖 ChatFútbol: {respuesta}\n\n", "bot")
    
    entrada.delete(0, tk.END)

ventana = tk.Tk()
ventana.title("ChatFútbol ⚽")
ventana.geometry("600x550")
ventana.config(bg="#1e5631")  

chat_area = scrolledtext.ScrolledText(
    ventana, wrap=tk.WORD, width=70, height=25, state="normal", bg="#f0f0f0", fg="black", font=("Arial", 11)
)
chat_area.pack(pady=10)

chat_area.tag_config("usuario", foreground="blue", font=("Arial", 11, "bold"))
chat_area.tag_config("bot", foreground="green", font=("Arial", 11, "italic"))

chat_area.insert(tk.END, "🤖 ChatFútbol: ¡Hola! Soy tu ChatFútbol ⚽. Pregúntame sobre la historia del fútbol.\n\n", "bot")

entrada = tk.Entry(ventana, width=50, font=("Arial", 12))
entrada.pack(side=tk.LEFT, padx=10, pady=10)

boton_enviar = tk.Button(ventana, text="⚽ Enviar", command=enviar_mensaje, bg="yellow", font=("Arial", 12, "bold"))
boton_enviar.pack(side=tk.LEFT)

ventana.mainloop()
