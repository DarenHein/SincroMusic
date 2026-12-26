
import os 


# prueba para validar los albumes enn memoria , si todo funciona solo lo tomamos en el escript main.py 

externalPath = "/Volumes/MEMORIA/MUSICA"  
pathOrigen = [
        "/Users/luismanjarrezcarbajal/Music/Music/Media.localized/MUSIC/Chuck Mangione"
    ]

listaOmitidos = [
    # --- macOS System & Finder ---
    ".DS_Store",
    ".AppleDouble",
    ".AppleDesktop",
    ".LSOverride",
    "Icon\r",           # Archivo invisible de iconos personalizados de Mac
    ".Spotlight-V100",
    ".Trashes",
    ".TemporaryItems",
    "Temporary Items",
    
    # --- Linux System & File Managers ---
    ".directory",       # Creado por Dolphin/KDE
    ".Trash",
    ".Trash-1000",      # Papelera genérica de Linux
    
    # --- Apple Music / iTunes (Ripping y Gestión) ---
    "Compilations",
    "Album Artwork",
    "Previous iTunes Libraries",
    "Automatically Add to Music",
    "Automatically Add to iTunes",
    "Unknown Artist",
    "Unknown Album"
]

def cleanList(artistas: list, omitidos: list) -> list:
    return [artista for artista in artistas if artista not in omitidos and not artista.startswith("._")]
      
def albumValidate2(pathOrigen , pathSalida , listaOmitidos):
    # xplicacion de los parametros 
    # una lista con path esta contendra la ruta al artista ()
    # devolvera la ruta del extenal para copiar eso es otra funcion 
    albumes = []
   
    for elemento in pathOrigen:
        if os.path.basename(elemento) in listaOmitidos: 
            continue
        
        if os.path.exists(elemento):
            for subelemento in os.listdir(elemento):
                if subelemento in listaOmitidos or subelemento.startswith("._"):
                    continue
                
                albumes.append(os.path.join(pathSalida, os.path.basename(elemento) + "/" + subelemento))
                
    return albumes

def validateExistAlbumInExternalPath(lista): 
    # aqui mandamos la lista ya con el path y hacemos os.path.exist a cada uno de los elementos de la 
    listaAlbumesFaltantes = []
    for elemento in lista : 
        if not os.path.exists(elemento) :
            listaAlbumesFaltantes.append(elemento)
    
    return listaAlbumesFaltantes
             
  # hasta este punto sabmoes cuales albumes faltan 
  
  # ahora lo que falta es moverlos y para ello necesitamos el origen y el destino el destino ya lo tenemos falta el origen            

def origenPath(path): 
    artista = []
    albumes = []
    
    for elemento in os.listdir(path) : 
        artista.append(os.path.join(path,elemento))
        
    return artista
    
    

if __name__ == "__main__": 
    #albumes = albumValidate2(pathOrigen,externalPath,listaOmitidos) #contiene los paths con la ruta para mover al dap 
    #albumesFaltantes = validateExistAlbumInExternalPath(albumes) # esto nos devuelve una lista con los albumes que no existen en el host 
    
    artistaOrigen = origenPath("/Users/luismanjarrezcarbajal/Music/Music/Media.localized/MUSIC/")
    for artista in artistaOrigen : 
        print(artista)
     
    for album in os.listdir(artista) : 
        print(album)
    

