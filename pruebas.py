
# documento con pruegas 
import os 
pcPath = "/Users/luismanjarrezcarbajal/Music/Music/Media.localized/MUSIC"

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

# utilidades 
def cleanList(artistas: list, omitidos: list) -> list:
    return [artista for artista in artistas if artista not in omitidos and not artista.startswith("._")]

def getListArtist(path : str , omitidos : list) -> None : 
    lista_artistas = os.listdir(path)
    artistas = cleanList(lista_artistas, omitidos)
    return artistas

def joinPathArtist(artistas : list , path : str) -> list : 
    artistasPath = []
    for  artista in artistas :
        artistasPath.append(path,artista)
    return artistasPath     

artistasPc = getListArtist(pcPath,listaOmitidos)
pathArtistas = joinPathArtist(artistasPc,pcPath)
print (pathArtistas)