import pywhatkit
from datetime import datetime, timedelta




contactos = {
    "Marcos" : "+543705******",
    "Victor" : "+543718******",
    "kike"   : "+543704******"
}


envio = datetime.now() + timedelta(minutes=3)

for nombre, numero in contactos.items():
    mensaje = f"Dale viejooooooo 🍻, hoy so toca solooooo"
    pywhatkit.sendwhatmsg(
        numero, 
        mensaje, 
        envio.hour, 
        envio.minute,
        40,
        True,
        2       # Probar si funciona para cerrar la ventanilla
    )
    envio += timedelta(minutes=1)
    


