PLANILLAS ML · CONVERTIR PLANILLA ANTIGUA AL FORMATO NUEVO
==========================================================

Webapp local que convierte planillas viejas de Mercado Libre (ya
rellenadas) al formato nuevo que descargás de ML. La conversión viene
incluida en esta carpeta: para convertir NO hace falta tener
RellenarPlanilla.

CÓMO ARRANCAR
1. Doble clic a iniciar.bat
   - Primera vez: crea venv e instala flask (1 minuto, necesita internet)
   - Abre el navegador en http://127.0.0.1:8778
2. Cerrás con la X de la ventana negra.

FLUJO DE CONVERSIÓN (sección "Convertir planilla antigua")
  1. Planillas viejas con datos: arrastrá una o varias (.xlsx o .xlsm).
     Quedan en lista como "N planilla(s) lista(s) para convertir".
  2. Plantilla nueva de Mercado Libre: arrastrá el .xlsx que descargaste
     de ML. Se guarda y aparece "Plantilla cargada: <nombre> ·
     categorías: ... · lista para convertir".
  3. Convertir al formato nuevo: el botón se habilita cuando hay
     plantilla cargada y planillas para convertir.
     - Varias planillas juntas: salen UN solo archivo
       planillas-combinadas-nuevo-formato.xlsx.
     - Una sola planilla: sale <nombre>-nuevo-formato.xlsx.
  4. Conversión lista: resumen por archivo (filas, hoja, columnas
     descartadas y contadores) con el botón de descarga. Los archivos
     quedan en la carpeta salida\.

REGLAS QUE SE RESPETAN
- La plantilla nueva manda: nunca se pisa una fórmula. La hoja
  "extra info" y las hojas que no se usan quedan idénticas.
- Cada planilla vieja va a su hoja según la categoría del producto. Si
  la plantilla no tiene esa categoría, se informa el error y el listado
  de categorías que sí tiene.
- Filas consecutivas por producto (variantes juntas): UNA fila en blanco
  entre productos distintos y otra entre planillas, y esas filas quedan
  realmente vacías (sin "Nuevo", "$", ni ningún valor por defecto).
- Título: sin "Ripholia", traducido al español (ciertas palabras en
  inglés se mantienen) y con el MODELO sin prefijo al final. No duplica
  el código si ya aparece en el título y conserva el máximo de 60
  caracteres priorizando el código final.
- Fotos: todas las URLs se copian tal cual, incluidos los .webp.
- SKU y MODELO quedan con un único prefijo H-: convierte un prefijo
  inicial L- a H-, elimina prefijos iniciales repetidos y conserva el
  resto del identificador sin asumir un formato específico.
- EAN: si la plantilla tiene la columna "Código universal de producto",
  conserva los códigos válidos y únicos; si falta uno, no es válido o se
  repite, genera un código aleatorio único de 13 dígitos con dígito
  verificador.
- SKU repetidos dentro de la misma corrida se omiten (contador "SKU
  repetidos omitidos").
- Columnas de la planilla vieja que no existen en la plantilla nueva se
  listan como descartadas.

BOTONES
- Borrar planillas subidas: vacía la lista de planillas viejas (pide
  confirmación).
- Borrar plantilla: quita la plantilla nueva cargada (pide
  confirmación).

QUÉ NO TOCA
- No modifica tus Excel de origen.
- No pisa RellenarPlanilla: si la tenés al lado, sigue funcionando
  igual (ahí se guarda el flujo de generación, que está aparte y
  oculto en esta app).

REQUISITOS
- Python 3.9+ (Add to PATH).
- Archivos .xlsx o .xlsm.
- Internet solo la primera vez (para instalar flask y compañía) y si
  activás opciones que consultan Mercado Libre.
- RellenarPlanilla NO es necesaria para convertir: va incluida en esta
  carpeta. Solo la necesitarías para el flujo de generación.

SOLUCIÓN DE PROBLEMAS
- "No encontré RellenarPlanilla": no es un problema para convertir, la
  conversión funciona igual. Solo la necesitás para el flujo de
  generación; si lo usás, poné esa carpeta al lado de PlanillasML-Web.
- "Categoría no encontrada": la plantilla nueva no tiene la hoja de esa
  categoría; subí la plantilla que corresponda (el error lista las que
  tiene).
- Puerto 8778 ocupado: otra copia abierta; cerrala.
- Si el navegador no abre: visita http://127.0.0.1:8778 a mano.
