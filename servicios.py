import os
import streamlit as st
from supabase import create_client


@st.cache_resource
def conectar_supabase():
    """Crea una conexión reutilizable con Supabase."""
    try:
        url = st.secrets.get("SUPABASE_URL") or os.getenv("SUPABASE_URL")
        clave = st.secrets.get("SUPABASE_KEY") or os.getenv("SUPABASE_KEY")
    except Exception:
        url = os.getenv("SUPABASE_URL")
        clave = os.getenv("SUPABASE_KEY")

    if not url or not clave:
        raise RuntimeError(
            "Falta configurar SUPABASE_URL y SUPABASE_KEY. "
            "Agrégalas en .streamlit/secrets.toml."
        )

    return create_client(url, clave)


supabase = conectar_supabase()


def _listar(tabla, columna_id):
    respuesta = (
        supabase.table(tabla)
        .select("*")
        .order(columna_id)
        .execute()
    )
    return respuesta.data or []


def _insertar(tabla, datos):
    return supabase.table(tabla).insert(datos).execute()


def listar_programas():
    return _listar("programa_estudios", "id_programa")


def registrar_programa(datos):
    return _insertar("programa_estudios", datos)


def listar_alumnos():
    return _listar("alumno", "id_alumno")


def registrar_alumno(datos):
    return _insertar("alumno", datos)


def editar_alumno(id_alumno, datos):
    return (
        supabase.table("alumno")
        .update(datos)
        .eq("id_alumno", id_alumno)
        .execute()
    )


def eliminar_alumno(id_alumno):
    return (
        supabase.table("alumno")
        .delete()
        .eq("id_alumno", id_alumno)
        .execute()
    )


def listar_cursos():
    return _listar("curso", "id_curso")


def registrar_curso(datos):
    return _insertar("curso", datos)


def listar_matriculas():
    return _listar("matricula", "id_matricula")


def registrar_matricula(datos):
    return _insertar("matricula", datos)


def listar_pagos():
    return _listar("pago", "id_pago")


def registrar_pago(datos):
    return _insertar("pago", datos)


def listar_detalles():
    return _listar("detalle_matricula", "id_detalle")


def registrar_detalle(datos):
    return _insertar("detalle_matricula", datos)
