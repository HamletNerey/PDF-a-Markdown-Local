import asyncio
import shutil
import os
from pypdf import PdfReader
import platform
from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from mcp.client.session import ClientSession
from mcp.client.stdio import stdio_client, StdioServerParameters
import tkinter as tk
from tkinter import filedialog

Model="qwen2.5:1.5b" #
llm= ChatOllama(model=Model, temperature=0.1)

prompt_markdown= PromptTemplate.from_template("""
    Piensa como un experto conversor de archivos .pdf a un archivo markdown.
    Convierte el archivo adjuntado por el usuario a un archivo .md, sin perder información del documento en el proceso.
    Conserva toda la información relevante del documento.
    No inventes contenido ni completes textos faltantes.
    Corrige únicamente errores evidentes de extracción: saltos de línea incorrectos, palabras partidas por guiones al final de línea,
    espacios duplicados
    Mantén el idioma original.
    Devuelve únicamente Markdown, sin explicaciones.

    ESTRUCTURA: Títulos principales: # Título, Subtítulos: ## Subtítulo, secciones inferiores: ### Subsección,
    listas con viñetas: -, *, o listas numeradas según corresponda, citas: usar > bloque de cita,
    código: bloques ```lenguaje, tablas: usar sintaxis Markdown estándar.

    FORMATO: conservar negritas como **texto**, conservar cursivas como *texto*, mantener enlaces en formato Markdown:url
    
    TABLAS: Detectar tablas y convertirlas a Markdown, mantener encabezados y columnas.
    Si una tabla es demasiado compleja para Markdown, representar su estructura de la forma más fiel posible.

    IMÁGENES: No describir imágenes salvo que contengan texto relevante, reemplazar imágenes por: !magen_x

    Si existe pie de foto, conservarlo debajo.
    ENCABEZADOS Y PIES DE PÁGINA: Eliminar encabezados repetidos, eliminar pies de página repetidos, eliminar números de página aislados.

    PÁGINAS: No insertar marcadores de página salvo que el cambio de página sea importante para la comprensión.

    SALIDA: Generar un único documento Markdown limpio, conservar la jerarquía original del documento, evitar líneas vacías innecesarias.\n\n

    Información: \n{texto}                                                                          
""")

#prompt_restringir=PromptTemplate.from_template("""
#    Revisa nuevamente el Markdown generado a través del pdf dado por el usuario, al hacerlo, ve que se cumplieran los siguientes puntos:                                           
#    No resumir.
#    No reescribir.
#    No traducir y dejar en el idioma de origen.
#    No agregar contenido nuevo.
#    Se devuelve únicamente Markdown válido.
#    resultado: \n{final}
#""")

pipeline_markdown= prompt_markdown | llm | StrOutputParser()
#pipeline_restringir= prompt_restringir | llm | StrOutputParser() 

async def inicio():
    root=tk.Tk()
    root.withdraw()
    
    print("Seleccione el archivo pdf que desea convertir a Markdown")
    entrada= filedialog.askopenfilename(title="Seleccionando archivo...",filetypes=[("Archivos PDF","*.pdf"), ("Todos los archivos","*.*")])
    
    if not entrada:
        print("No se seleccionó ningún archivo.")
        return
    
    try:
        directorio_actual=os.path.dirname(entrada)
        archivo= os.path.basename(entrada)
        nombre_sin_ext, _ = os.path.splitext(archivo)
        salida=os.path.join(directorio_actual,f"{nombre_sin_ext}_markdown.md")
        print(f"Carpeta en uso {directorio_actual}")
        
    except Exception as e:
        print(f"Deteniendo proceso:{e}")
        return
    
    try:
        comando_npx= "npx.cmd" if platform.system()== "Windows" else "npx"
        ruta= shutil.which(comando_npx)
        print("Ruta encontrada...")
        servidor= StdioServerParameters(command=ruta, args=["-y", "@modelcontextprotocol/server-filesystem", directorio_actual])
        print("Inicializando...")
        
        async with stdio_client(servidor) as (read,write):
            async with ClientSession(read,write) as consulta:
                await consulta.initialize()
                
                #Lectura MCP
                print(f"Leyendo archivo: {entrada}")
                lector = PdfReader(entrada)
                texto = "\n".join(pag.extract_text() or "" for pag in lector.pages)

                if not texto.strip():
                    print("Aviso: No se pudo extraer texto. Si es un PDF escaneado (imagen), requiere OCR.")
                    return
                
                #Flujo LLM:
                
                print("LLM_1: Convirtiendo archivo...")
                markdown= pipeline_markdown.invoke({"texto": texto})
                
                #print("LLM_2: Revisión general...")
                #restriccion= pipeline_restringir.invoke({"final":markdown})
                
                #Escritura MCP
                
                print(f"Guardando archivo en: {salida}")
                resultado = await consulta.call_tool("write_file",arguments={"path": str(salida),
                "content": str(markdown),},)

                if hasattr(resultado, "isError") and resultado.isError:
                    print(
                        f"Error devuelto por la tool MCP: {resultado.content}"
                    )
                else:
                    print("¡Archivo Markdown generado y guardado con éxito!")
    
    except Exception as e:
        print("Path {ruta} no encontrado: {e}")
        return
        
if __name__== "__main__":
    asyncio.run(inicio())
    
