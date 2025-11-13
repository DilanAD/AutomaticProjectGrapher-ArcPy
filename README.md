# ⚡ AutomaticProjectGrapher  
### Herramienta de automatización en ArcGIS Desktop para la creación de buffers y gestión de proyectos GIS

---

## 📖 Descripción General

El **AutomaticProjectGrapher.py** está diseñada para ser ejecutada como herramienta dentro de un ToolBox de ArcMAP. Su función principal es: Selecionar entidades de una capa de entrada según un usuario *(EDITOR_USER)*. Crea un buffer alrededor de estas entidades. Insertar *(append)* el resultado en una capa destino como “proyectos”. Forzar valores por defecto en campos específicos *(como SUBTYPE, COUNTRY, etc.)* en el último registro insertado por el ese usuario. Esto permite garantizar consistencia en los datos, minimizar errores manuales y facilitar la migración de información hacia capas globales en productivo.

Este desarrollo fue implementado dentro del **área GIS de Celsia Energía**, logrando una **mejora del 1% en la eficiencia de actualización de bases geográficas (GDBs)**, optimizando tareas repetitivas de edición y carga de datos.

---

## 🚀 Características Principales

- 🔎 **Selección automática por usuario:** filtra registros según el campo `EDITOR_USER`.  
- 🌀 **Generación de buffers configurable:** permite definir distancia y unidades (por ejemplo, “10 Meters”).  
- 📦 **Inserción inteligente:** agrega automáticamente los buffers creados en la capa de proyectos destino.  
- 🧾 **Actualización de atributos:** asigna valores por defecto al último registro insertado.  
- ⚙️ **Manejo robusto de errores:** permite continuar la ejecución incluso con geometrías vacías o nulas.  
- 💬 **Mensajes informativos:** muestra advertencias, errores y confirmaciones en el panel de resultados de ArcMap.  

---

## 🧩 Detalles Técnicos

| Componente | Descripción |
|-------------|-------------|
| **Software** | ArcMap 10.x (ArcGIS Desktop) |
| **Lenguaje** | Python 2.7 |
| **Librería** | ArcPy |
| **Entorno** | Geodatabases (.gdb), ArcToolbox |

---

## ⚙️ Parámetros de Entrada

| Parámetro | Descripción |
|------------|-------------|
| **Capa de entrada** | Contiene las entidades a procesar (por ejemplo: “Tramos BT”). |
| **Usuario (`EDITOR_USER`)** | Nombre de usuario utilizado para filtrar los registros. |
| **Distancia del buffer** | Tamaño y unidad del buffer a aplicar (ejemplo: “10 Meters”). |
| **Capa destino (Proyectos)** | Tabla o *feature class* donde se insertarán los resultados. |

---

## 📘 Documentación

El repositorio incluye un manual técnico completo en PDF: `Manual_Tecnico.pdf`

El manual describe:
- Configuración de parámetros de entrada.  
- Flujo del proceso interno.  
- Mensajes esperados y validaciones.  
- Errores comunes y sus soluciones.  

---

## 📈 Impacto en la Organización

La implementación de esta herramienta permitió a **Celsia Energía**:

- Reducir los tiempos de edición manual dentro de ArcMap.  
- Incrementar la eficiencia operativa de actualización en aproximadamente **1%**.  

---

## 🧠 Flujo del Proceso

1. **Selección de registros:** se filtran las entidades según el usuario definido.  
2. **Generación del buffer:** se crean zonas de influencia alrededor de las entidades seleccionadas.  
3. **Inserción en la capa destino:** los resultados se agregan automáticamente a la capa de proyectos.  
4. **Actualización de atributos:** el último registro insertado se completa con valores por defecto definidos.  
5. **Mensajes finales:** se muestran advertencias, totales y confirmaciones del proceso.  

---

## 🧰 Estructura del Repositorio

AutomaticProjectGrapher/
│
├── AutomaticProjectGrapher.py # Script principal con la lógica de automatización (ArcPy)
├── Manual_Tecnico.pdf # Manual técnico de uso y configuración
├── README.md # Descripción general del proyecto


---

## 👨‍💻 Autor

**Dillan Andrey Díaz Bocanegra**  
Gestor GIS | Desarrollador de Automatización con Python  
Desarrollado dentro del área GIS de **Celsia Energía**.

🌐 [Perfil de LinkedIn](https://www.linkedin.com/in/dillan-diaz?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BdG1SS2ClQfmY5gq1EN%2BqFw%3D%3D)  
💻 [Perfil de GitHub](https://github.com/yourusername)

  
> Todos los nombres de capas, usuarios y rutas corporativas han sido adaptados para su publicación pública.
