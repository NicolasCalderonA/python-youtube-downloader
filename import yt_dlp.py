import yt_dlp

def descargar():
    url = input("Ingresa la URL del video: ")
    
    print("\nSelecciona una opción:")
    print("1. Video (Mejor calidad disponible)")
    print("2. Video (Calidad fija 720p o inferior)")
    print("3. Solo Audio (MP3)")
    
    opcion = input("\nElige una opción (1-3): ")

    # Configuración de opciones según la elección
    if opcion == '1':
        ydl_opts = {'format': 'bestvideo+bestaudio/best'}
    elif opcion == '2':
        ydl_opts = {'format': 'best[height<=720]'}
    elif opcion == '3':
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }
    else:
        print("Opción no válida.")
        return

    # Proceso de descarga
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\n¡Descarga completada con éxito!")
    except Exception as e:
        print(f"\nError: {e}")

if __name__ == "__main__":
    descargar()