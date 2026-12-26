import os 
import shutil


# OJO : si necesitamos sincronizqar el disco duro con la memoria de la pc cambia los paths local == pc and extenal == disoc duro 

# --- Rutas de Configuración ---
pcPath = "/Users/luismanjarrezcarbajal/Music/Music/Media.localized/MUSIC"
localPath = "/Volumes/MEMORIA/MUSICA"          # Disco duro externo / Fuente principal 
externalPath = "/Volumes/MEMORIA/MUSICA"        # Dispositivo musical (DAP) 
dbPath = "database.txt"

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

# primeros pasos 
def validateLocalHost(localPath):
    if os.path.exists(localPath) : 
        return True 
    else : 
        return False
      
def validateSDPath(SDPath) : 
    if os.path.exists(SDPath) : 
            return True 
    else : 
            return False
        
def flagStep1(flaglocal : bool , flagSd : bool) -> bool : 
    if flaglocal == True and flagSd == True : 
        return True 
    else : 
        return False  

# --- Funciones de Validación ---
def validateDB(dbFile: str) -> bool:
    return os.path.exists(dbFile)

def validateLocalHost(pathHost: str) -> bool:
    return os.path.exists(pathHost)

# --- Funciones de Limpieza y Listas ---
def cleanList(artistas: list, omitidos: list) -> list:
    return [artista for artista in artistas if artista not in omitidos and not artista.startswith("._")]

def createListArtist(ruta: str, omitidos: list) -> list:
    if not os.path.exists(ruta):
        return []
    listaArtistas = os.listdir(ruta)
    return cleanList(listaArtistas, omitidos)
    
def createListArtistPath(listArtist: list, ruta: str) -> list:
    return [os.path.join(ruta, elemento) for elemento in listArtist]
  
def compareList(externalList: list, localList: list) -> list:
    return [artista for artista in localList if artista not in externalList]

# --- Funciones de Base de Datos (DB) ---
def writeDB(lista: list, dbFile: str = dbPath):
    with open(dbFile, "w", encoding="utf-8") as file:
        for artista in lista:
            file.write(artista + "\n") 
            
def readDB(dbPath: str) -> list:
    if not os.path.exists(dbPath):
        return []
    with open(dbPath, "r", encoding="utf-8") as file:
        return file.read().splitlines()

# --- Función de Movimiento / Transferencia ---
def artistMove(artistasFaltantes: list, origenPath: str, destinoPath: str):
    print(f"\n[+] Iniciando transferencia de {len(artistasFaltantes)} artistas...")
    for elemento in artistasFaltantes:
        rutaOrigen = os.path.join(origenPath, elemento)
        rutaDestino = os.path.join(destinoPath, elemento)
        
        try:
            if os.path.exists(rutaOrigen):
                if os.path.exists(rutaDestino):
                    print(f"  -> El artista '{elemento}' ya existe en el destino. Omitiendo...")
                    continue
                shutil.move(rutaOrigen, rutaDestino)
                print(f"  [Éxito] Movido: {elemento}")
            else:
                print(f"  [Advertencia] No se encontró el origen: {rutaOrigen}")
        except Exception as e:
            print(f"  [Error] No se pudo mover a {elemento}: {e}")


if __name__ == "__main__":
    flagDb = validateDB(dbPath)
    flagHost = validateLocalHost(localPath)
    
    artistLocalLista = []
    
    if flagHost:
        print(f"[Info] Leyendo artistas desde la fuente local/externa: {localPath}")
        artistLocalLista = createListArtist(localPath, listaOmitidos)
        writeDB(artistLocalLista, dbPath)
    elif flagDb:
        print("[Info] Fuente local no disponible. Leyendo desde la base de datos (database.txt)...")
        artistLocalLista = readDB(dbPath)
    else:
        print("[Error] No hay memorias disponibles ni base de datos válida.")
        exit(1)
        
    # Validar que el DAP/Dispositivo externo esté conectado
    if not validateLocalHost(externalPath):
        print(f"[Error] El dispositivo externo {externalPath} no está conectado.")
        exit(1)
        
    artistExternalList = createListArtist(externalPath, listaOmitidos)
    
    listaFaltantes = compareList(artistExternalList, artistLocalLista)
    
    if not listaFaltantes:
        print(f"\n[✓] ¡Todo sincronizado! El dispositivo {externalPath} ya está al día.")
    else:
        print(f"\nElementos faltantes en {externalPath} ({len(listaFaltantes)} encontrados):\n")
        for elemento in listaFaltantes:
            print(f" -> {elemento}")
            
        option = input(f"\n¿Deseas mover los elementos de:\n  {localPath}\na\n  {externalPath}?\n(s/n): ").strip().lower()
        
        if option == "s":
            artistMove(listaFaltantes, localPath, externalPath)
            print("\n[✓] ¡Proceso completado con éxito!")
        else:
            print("Operación cancelada. ¡Gracias!")