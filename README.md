# Sistema de Registro de Alumnos

Aplicación académica desarrollada con Python, Streamlit, Pandas y Supabase.

## Módulos
- Panel principal con indicadores.
- Registro y listado de programas de estudios.
- Registro, listado, búsqueda, edición y eliminación de alumnos.
- Gestión de cursos.
- Matrículas.
- Pagos.
- Detalle de matrícula.
- Exportación de la lista de alumnos a CSV.

## Requisitos
- Python 3.10 o superior.
- Una cuenta/proyecto de Supabase.
- Las tablas creadas en Supabase con los nombres y columnas que utiliza el proyecto.

## Instalación en Visual Studio Code

Abre la carpeta del proyecto en VS Code y ejecuta en la terminal:

```bash
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Configurar Supabase

1. En Supabase abre Project Settings > API.
2. Copia la Project URL y la clave `anon` / publishable.
3. Dentro de `.streamlit`, crea un archivo llamado `secrets.toml`.
4. Copia el contenido de `secrets.toml.example` y reemplaza los valores por los tuyos.

No publiques `secrets.toml` ni compartas claves privadas. El archivo está excluido de Git mediante `.gitignore`.

## Ejecutar

```bash
streamlit run app.py
```

Streamlit mostrará una dirección local, normalmente `http://localhost:8501`.

## Importante sobre la base de datos

El código utiliza estas tablas:
`programa_estudios`, `alumno`, `curso`, `matricula`, `pago` y `detalle_matricula`.

La tabla `curso` utiliza la columna `nombres` para el nombre del curso. Verifica que las columnas de tus tablas en Supabase coincidan con los campos que envía la aplicación. Si tienes Row Level Security (RLS) activado, configura políticas adecuadas para las operaciones permitidas. No uses la `service_role` key en una aplicación que se vaya a publicar.

## Publicar en GitHub

1. Crea un repositorio nuevo en GitHub.
2. En VS Code abre la terminal dentro de esta carpeta.
3. Ejecuta:

```bash
git init
git add .
git commit -m "Primer avance del sistema de alumnos"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/TU-REPOSITORIO.git
git push -u origin main
```

Cambia la URL del remoto por la dirección real de tu repositorio.


## Crear las tablas y cargar datos de prueba

Abre `database/schema.sql`, copia todo su contenido y ejecútalo en Supabase:
**SQL Editor > New query > Run**. El script crea las seis tablas y agrega
cinco alumnos ficticios y cursos de ejemplo. Puedes ejecutarlo más de una vez
sin duplicar los alumnos de prueba.

**Seguridad:** las políticas incluidas permiten acceso público con la clave
`anon` para que la aplicación académica pueda probar altas, consultas,
ediciones y eliminaciones sin inicio de sesión. Usa únicamente datos ficticios.
No uses esta configuración para información real de estudiantes.
