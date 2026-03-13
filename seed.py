import pandas as pd

# Definimos los datos (las 60 frases que acordamos)
data = {
    "text": [
        # ILUMINACIÓN (0)
        "Enciende las luces del aula 1", "Apaga el proyector", "Desactiva las luces del pasillo", 
        "Ilumina el salón de actos", "Hay poca luz en la biblioteca", "Enciende los focos del patio",
        "Apaga todas las luces al salir", "Pon las luces al 50%", "Está muy oscuro en el aula 3", 
        "Quita la luz del laboratorio", "Enciende la lámpara de la mesa", "Luz máxima en el comedor",
        "Apaga el alumbrado exterior", "Activa el modo lectura en la sala", "No veo nada en el taller",
        "Enciende los LED de la pizarra", "Apaga las luces de emergencia", "Iluminación tenue en el aula magna",
        "Dale más brillo a las bombillas", "Corta la electricidad de los focos",
        # ACCESOS (1)
        "Abre la puerta de secretaría", "Cierra las persianas del laboratorio", "Apertura automática de la entrada", 
        "Bloquea el acceso al taller", "Cierra el portón del garaje", "Abre la ventana de la oficina",
        "Cierra con llave el aula magna", "Baja las persianas de clase", "Desbloquea la puerta principal", 
        "Cierra la entrada del gimnasio", "Sube la persiana del aula 4", "Abre el cerrojo del almacén",
        "Cierra todas las salidas", "Abre la puerta del ascensor", "Baja los estores del salón",
        "Asegura las ventanas del segundo piso", "Abre la verja del jardín", "Cierra el acceso a la azotea",
        "Permite la entrada en el aula 2", "Bloquea las taquillas del vestuario",
        # CLIMATIZACIÓN (2)
        "Pon la calefacción a 22 grados", "Baja la temperatura de la biblioteca", "Hace mucho frío en el aula", 
        "Sube el termostato dos grados", "Enciende el aire acondicionado", "Apaga la calefacción del pasillo",
        "Me aso de calor, pon el aire", "Ajusta la temperatura a 20 grados", "Refresca el aula de informática", 
        "Hace calor en el despacho", "Apaga el radiador", "Pon el ventilador a tope",
        "Climatiza la sala de profesores", "El termostato marca mucho frío", "Sube la calefacción del baño",
        "Hace una temperatura insoportable", "Activa el modo invierno", "Desconecta el aire del laboratorio",
        "Enfría el ambiente un poco", "Pon el clima en modo automático"
    ],
    "label": [0]*20 + [1]*20 + [2]*20
}

# Crear DataFrame y guardar a CSV
df = pd.DataFrame(data)
df.to_csv("comandos_escuela.csv", index=False, encoding="utf-8")
print("✅ Archivo 'comandos_escuela.csv' creado con éxito.")