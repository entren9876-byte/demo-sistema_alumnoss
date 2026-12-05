
import streamlit as st
import pandas as pd

from servicios import (
    listar_programas,
    registrar_programa,
    listar_alumnos,
    registrar_alumno,
    editar_alumno,
    eliminar_alumno,
    listar_cursos,
    registrar_curso,
    listar_matriculas,
    registrar_matricula,
    listar_pagos,
    registrar_pago,
    listar_detalles,
    registrar_detalle
)


# CONFIGURACION GENERAL
st.set_page_config(
    page_title="Sistema de Registro de Alumnos",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 SISTEMA DE REGISTRO DE ALUMNOS")
st.caption("Administración de Redes y Comunicaciones")

st.sidebar.title("MENÚ PRINCIPAL")

menu = st.sidebar.selectbox(
    "Selecciona una opción",
    [
        "Inicio",
        "Programas de Estudios",
        "Registrar Alumno",
        "Lista de Alumnos",
        "Buscar Alumno",
        "Editar Alumno",
        "Eliminar Alumno",
        "Cursos",
        "Matrículas",
        "Pagos",
        "Detalle de Matrícula"
    ]
)


# FUNCION PARA MOSTRAR ERRORES
def mostrar_error(error):
    st.error(f"Error: {error}")


# =========================
# INICIO
# =========================

if menu == "Inicio":

    st.header("Panel principal")

    try:
        alumnos = listar_alumnos()
        programas = listar_programas()
        cursos = listar_cursos()
        matriculas = listar_matriculas()
        pagos = listar_pagos()

        c1, c2, c3, c4, c5 = st.columns(5)

        c1.metric("Alumnos", len(alumnos))
        c2.metric("Programas", len(programas))
        c3.metric("Cursos", len(cursos))
        c4.metric("Matrículas", len(matriculas))
        c5.metric("Pagos", len(pagos))

        st.success("Conexión con Supabase correcta.")

    except Exception as e:
        mostrar_error(e)


# =========================
# PROGRAMAS DE ESTUDIOS
# =========================

elif menu == "Programas de Estudios":

    st.header("Gestión de programas de estudios")

    st.subheader("Registrar nuevo programa")

    with st.form("form_programa", clear_on_submit=True):

        nombre = st.text_input("Nombre del programa")

        guardar = st.form_submit_button("Guardar programa")

        if guardar:

            if not nombre.strip():
                st.warning("Escribe el nombre del programa.")

            else:
                try:
                    registrar_programa({
                        "nombres": nombre.strip()
                    })

                    st.success("Programa registrado correctamente.")
                    st.rerun()

                except Exception as e:
                    mostrar_error(e)

    st.divider()

    st.subheader("Programas registrados")

    try:
        programas = listar_programas()

        if programas:
            st.dataframe(
                pd.DataFrame(programas),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No hay programas registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# REGISTRAR ALUMNO
# =========================

elif menu == "Registrar Alumno":

    st.header("Registrar nuevo alumno")

    try:
        programas = listar_programas()

        if not programas:
            st.warning("Primero registra un programa de estudios.")

        else:

            opciones = {
                p["nombres"]: p["id_programa"]
                for p in programas
            }

            with st.form("form_alumno", clear_on_submit=True):

                dni = st.text_input("DNI ficticio", max_chars=8)
                nombres = st.text_input("Nombres")
                apellidos = st.text_input("Apellidos")

                ciclo = st.selectbox(
                    "Ciclo",
                    ["I", "II", "III", "IV", "V", "VI"]
                )

                telefono = st.text_input("Teléfono ficticio")
                direccion = st.text_input("Dirección de prueba")

                programa = st.selectbox(
                    "Programa de estudios",
                    list(opciones.keys())
                )

                guardar = st.form_submit_button("Guardar alumno")

                if guardar:

                    if len(dni) != 8 or not dni.isdigit():
                        st.error("El DNI de prueba debe tener 8 números.")

                    elif not nombres.strip() or not apellidos.strip():
                        st.error("Completa nombres y apellidos.")

                    else:

                        datos = {
                            "dni": dni,
                            "nombres": nombres.strip(),
                            "apellidos": apellidos.strip(),
                            "ciclo": ciclo,
                            "telefono": telefono,
                            "direccion": direccion,
                            "id_programa": opciones[programa]
                        }

                        registrar_alumno(datos)

                        st.success("Alumno registrado correctamente.")
                        st.rerun()

    except Exception as e:
        mostrar_error(e)


# =========================
# LISTA DE ALUMNOS
# =========================

elif menu == "Lista de Alumnos":

    st.header("Lista de alumnos")

    try:
        alumnos = listar_alumnos()

        if alumnos:

            df = pd.DataFrame(alumnos)

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Descargar lista de alumnos",
                df.to_csv(index=False).encode("utf-8-sig"),
                "alumnos.csv",
                "text/csv"
            )

        else:
            st.info("No hay alumnos registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# BUSCAR ALUMNO
# =========================

elif menu == "Buscar Alumno":

    st.header("Buscar alumno")

    dni = st.text_input("Escribe el DNI ficticio")

    if st.button("Buscar alumno"):

        try:
            alumnos = listar_alumnos()

            encontrados = [
                a for a in alumnos
                if a["dni"] == dni
            ]

            if encontrados:
                st.dataframe(
                    pd.DataFrame(encontrados),
                    use_container_width=True
                )
            else:
                st.warning("No se encontró el alumno.")

        except Exception as e:
            mostrar_error(e)


# =========================
# EDITAR ALUMNO
# =========================

elif menu == "Editar Alumno":

    st.header("Editar alumno")

    try:
        alumnos = listar_alumnos()

        if alumnos:

            opciones = {
                f'{a["dni"]} - {a["nombres"]} {a["apellidos"]}': a
                for a in alumnos
            }

            elegido = st.selectbox(
                "Selecciona un alumno",
                list(opciones.keys())
            )

            alumno = opciones[elegido]

            ciclos = ["I", "II", "III", "IV", "V", "VI"]

            ciclo_actual = alumno.get("ciclo", "I")
            indice = ciclos.index(ciclo_actual) if ciclo_actual in ciclos else 0

            with st.form("form_editar"):

                nombres = st.text_input(
                    "Nombres",
                    value=alumno["nombres"]
                )

                apellidos = st.text_input(
                    "Apellidos",
                    value=alumno["apellidos"]
                )

                ciclo = st.selectbox(
                    "Ciclo",
                    ciclos,
                    index=indice
                )

                telefono = st.text_input(
                    "Teléfono",
                    value=alumno.get("telefono") or ""
                )

                direccion = st.text_input(
                    "Dirección",
                    value=alumno.get("direccion") or ""
                )

                guardar = st.form_submit_button("Actualizar alumno")

                if guardar:

                    editar_alumno(
                        alumno["id_alumno"],
                        {
                            "nombres": nombres.strip(),
                            "apellidos": apellidos.strip(),
                            "ciclo": ciclo,
                            "telefono": telefono,
                            "direccion": direccion
                        }
                    )

                    st.success("Alumno actualizado.")
                    st.rerun()

        else:
            st.info("No hay alumnos registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# ELIMINAR ALUMNO
# =========================

elif menu == "Eliminar Alumno":

    st.header("Eliminar alumno")

    try:
        alumnos = listar_alumnos()

        if alumnos:

            opciones = {
                f'{a["dni"]} - {a["nombres"]} {a["apellidos"]}': a
                for a in alumnos
            }

            elegido = st.selectbox(
                "Selecciona un alumno",
                list(opciones.keys())
            )

            confirmar = st.checkbox(
                "Confirmo que deseo eliminar este alumno"
            )

            if st.button("Eliminar alumno"):

                if confirmar:

                    eliminar_alumno(
                        opciones[elegido]["id_alumno"]
                    )

                    st.success("Alumno eliminado.")
                    st.rerun()

                else:
                    st.warning("Debes confirmar la eliminación.")

        else:
            st.info("No hay alumnos registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# CURSOS
# =========================

elif menu == "Cursos":

    st.header("Gestión de cursos")

    with st.form("form_curso", clear_on_submit=True):

        nombre = st.text_input("Nombre del curso")

        credito = st.number_input(
            "Créditos",
            min_value=1,
            step=1
        )

        horas = st.number_input(
            "Horas del curso",
            min_value=1,
            step=1
        )

        semestre = st.text_input("Semestre")
        plan = st.text_input("Plan de estudios")

        guardar = st.form_submit_button("Guardar curso")

        if guardar:

            if nombre.strip() and semestre.strip():

                try:
                    registrar_curso({
                        "nombres": nombre.strip(),
                        "credito": int(credito),
                        "hora_curso": int(horas),
                        "semestre": semestre.strip(),
                        "plan_de_estudios": plan
                    })

                    st.success("Curso registrado.")
                    st.rerun()

                except Exception as e:
                    mostrar_error(e)

            else:
                st.warning("Completa el nombre del curso y el semestre.")

    st.divider()

    st.subheader("Cursos registrados")

    try:
        cursos = listar_cursos()

        if cursos:
            st.dataframe(
                pd.DataFrame(cursos),
                use_container_width=True
            )
        else:
            st.info("No hay cursos registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# MATRICULAS
# =========================

elif menu == "Matrículas":

    st.header("Registrar matrícula")

    try:
        alumnos = listar_alumnos()

        if alumnos:

            opciones = {
                f'{a["dni"]} - {a["nombres"]} {a["apellidos"]}': a["id_alumno"]
                for a in alumnos
            }

            with st.form("form_matricula", clear_on_submit=True):

                alumno = st.selectbox(
                    "Selecciona al alumno",
                    list(opciones.keys())
                )

                semestre = st.text_input("Semestre académico")

                guardar = st.form_submit_button("Registrar matrícula")

                if guardar:

                    if semestre.strip():

                        registrar_matricula({
                            "id_alumno": opciones[alumno],
                            "semestre": semestre.strip()
                        })

                        st.success("Matrícula registrada.")
                        st.rerun()

                    else:
                        st.warning("Escribe el semestre.")

        else:
            st.info("Primero registra un alumno.")

        st.divider()
        st.subheader("Matrículas registradas")

        matriculas = listar_matriculas()

        if matriculas:
            st.dataframe(
                pd.DataFrame(matriculas),
                use_container_width=True
            )

    except Exception as e:
        mostrar_error(e)


# =========================
# PAGOS
# =========================

elif menu == "Pagos":

    st.header("Registrar pago")

    with st.form("form_pago", clear_on_submit=True):

        fecha = st.date_input("Fecha de pago")

        monto = st.number_input(
            "Monto",
            min_value=0.0,
            step=10.0
        )

        guardar = st.form_submit_button("Guardar pago")

        if guardar:

            try:
                registrar_pago({
                    "fecha_pago": str(fecha),
                    "monto": monto
                })

                st.success("Pago registrado.")
                st.rerun()

            except Exception as e:
                mostrar_error(e)

    st.divider()
    st.subheader("Pagos registrados")

    try:
        pagos = listar_pagos()

        if pagos:
            st.dataframe(
                pd.DataFrame(pagos),
                use_container_width=True
            )
        else:
            st.info("No hay pagos registrados.")

    except Exception as e:
        mostrar_error(e)


# =========================
# DETALLE DE MATRICULA
# =========================

elif menu == "Detalle de Matrícula":

    st.header("Detalle de matrícula")

    try:
        matriculas = listar_matriculas()
        cursos = listar_cursos()
        pagos = listar_pagos()

        if matriculas and cursos:

            with st.form("form_detalle", clear_on_submit=True):

                matricula = st.selectbox(
                    "Selecciona la matrícula",
                    matriculas,
                    format_func=lambda m: (
                        f'Matrícula {m["id_matricula"]} - '
                        f'Alumno {m["id_alumno"]}'
                    )
                )

                curso = st.selectbox(
                    "Selecciona el curso",
                    cursos,
                    format_func=lambda c: c["nombres"]
                )

                pago = st.selectbox(
                    "Selecciona el pago",
                    [None] + pagos,
                    format_func=lambda p: (
                        "Sin pago" if p is None
                        else f'Pago {p["id_pago"]}'
                    )
                )

                guardar = st.form_submit_button("Guardar detalle")

                if guardar:

                    registrar_detalle({
                        "id_matricula": matricula["id_matricula"],
                        "id_curso": curso["id_curso"],
                        "id_alumno": matricula["id_alumno"],
                        "id_pago": pago["id_pago"] if pago else None
                    })

                    st.success("Detalle registrado correctamente.")
                    st.rerun()

        else:
            st.info("Primero registra alumnos, matrículas y cursos.")

        st.divider()
        st.subheader("Detalles registrados")

        detalles = listar_detalles()

        if detalles:
            st.dataframe(
                pd.DataFrame(detalles),
                use_container_width=True
            )
        else:
            st.info("No hay detalles registrados.")

    except Exception as e:
        mostrar_error(e)
