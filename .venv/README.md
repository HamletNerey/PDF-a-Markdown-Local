
# Convertidor PDF-Markdown Local

Selecciona un archivo PDF para convertir su contenido a texto plano por medio del lenguaje de marcado ligero (Markdown)

#### Conversor Inteligente de Datos Desestructurados a CSV/Excel

- Script al que le adjuntamos un archivo PDF convirtiendo su contenido en un archivo Markdown fácil de manipular por modelos de inteligencia artificial externos, dónde se busca la optimización de tokens ante las consultas del día a día que agotan los planes gratuitos de los usuarios.

- La herramienta funciona a través de un modelo de inteligencia artificial ligero en local. Internamente la gobiernan un modelo de lenguaje (LLM), que se especializa en extraer y posteriormente dar formato a la información del archivo seleccionado.

- Puede haber pérdida de información si el archivo PDF contiene capturas, escaneos, fotos o imágenes ya que el script no cuenta con Reconocimiento Óptico de Carácteres (OCR).
![Logo](https://images.seeklogo.com/logo-png/27/1/markdown-logo-png_seeklogo-273638.png)


## Insignias

[![Python](https://img.shields.io/badge/Python-3.14%2B-blue?logo=python&logoColor=white)](https://www.python.org/)

[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-lightgrey?logo=ollama&logoColor=black)](https://ollama.com/)

[![Qwen 2.5](https://img.shields.io/badge/LLM-Qwen%202.5%201.5B-orange?logo=alibabacloud&logoColor=white)](https://huggingface.co/Qwen)

[![LangChain](https://img.shields.io/badge/LangChain-Integration-yellow?logo=chainlink&logoColor=white)](https://www.langchain.com/)

[![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-purple?logo=protocols&logoColor=white)](https://modelcontextprotocol.io/)

[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](https://choosealicense.com/licenses/mit/)


## Requisitos previos

1. Instala Ollama para ejecutar modelos localmente.

```bash
https://ollama.com/download/windows
```
2. Después de correr Ollama por primera vez, haz clic en "Permitir acceso para redes privadas" y mantén abierta la aplicación de escritorio.

3. En el CMD, ejecuta:

```bash
ollama pull qwen2.5:1.5b
```
4. Descarga Node Js en su última versión LTS (Soporte a largo plazo):

```bash
https://nodejs.org/
```
5. Abre el archivo que se descargó. Sigue las instrucciones del instalador haciendo clic en "Next".

#### Importante: 
Deja todas las opciones por defecto. El instalador automáticamente agregará Node.js al "PATH" de tu sistema

6. Reinicia tu computadora.

7. Finalmente, abre nuevamente tu terminal (Busca cmd o Símbolo del sistema en Windows).

Escribe npx -v y presiona Enter.

Si te da la versión del programa (por ejemplo, 10.8.2), significa que todo está listo para que ejecutes el main.exe.

## Correr en local

(Aún no disponible: En desarrollo)

Para utilizar esta aplicación debes:

1. Descarga el ejecutable desde Releases en el repositorio:

```bash
https://github.com/HamletNerey/PDF-a-Markdown-Local/releases/tag/v1.0.0
```
2. Ejecuta el programa dando doble click y comprueba su funcionamiento seleccionando un archivo .txt desde tu explorador de archivos.

## License

[MIT](https://choosealicense.com/licenses/mit/)

