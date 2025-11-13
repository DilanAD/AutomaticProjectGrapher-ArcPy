# -*- coding: utf-8 -*-
# ---------------------------------------------------------------------------
# AutomaticProjectGrapher.py
# Script para ejecutar desde Toolbox en ArcMap (Python 2.7 + arcpy).
#
# Funcionalidad principal:
#   1. Selecciona registros de una capa según el usuario (EDITOR_USER).
#   2. Crea un buffer alrededor de esos registros.
#   3. Inserta el buffer resultante en una capa destino de proyectos.
#   4. Actualiza campos con valores por defecto en el último registro insertado.
#
# ---------------------------------------------------------------------------

import arcpy

def main():
    # Permitir sobrescritura de salidas
    arcpy.env.overwriteOutput = True  

    # -------- PARÁMETROS DEFINIDOS EN LA TOOLBOX --------
    capa = arcpy.GetParameterAsText(0)        # Capa de entrada
    usuario = arcpy.GetParameterAsText(1)     # Usuario para filtrar EDITOR_USER
    buffer_dist = arcpy.GetParameterAsText(2) # Distancia del buffer (ejemplo: "10 Meters")
    destino = arcpy.GetParameterAsText(3)     # Capa destino (feature class proyectos)

    # -------- VARIABLES INTERNAS (temporales) --------
    seleccion = arcpy.env.scratchGDB + "\\seleccion"
    buffer_result = arcpy.env.scratchGDB + "\\Buffer_result"

    # Eliminar capas temporales previas
    for fc in [seleccion, buffer_result]:
        if arcpy.Exists(fc):
            arcpy.AddMessage(u"Eliminando capa temporal existente: {}".format(fc))
            arcpy.Delete_management(fc)

    try:
        arcpy.AddMessage(u"=== INICIO DEL PROCESO ===")
        arcpy.AddMessage(u"Capa recibida: {}".format(capa))
        arcpy.AddMessage(u"Usuario buscado: {}".format(usuario))
        arcpy.AddMessage(u"Destino: {}".format(destino))
        arcpy.AddMessage(u"Scratch GDB: {}".format(arcpy.env.scratchGDB))

        # -------------------------------------------------------------------
        # 1. FILTRAR REGISTROS POR USUARIO
        # -------------------------------------------------------------------
        where_clause = "UPPER(EDITOR_USER) = '{}'".format(usuario.upper())
        arcpy.AddMessage(u"WhereClause aplicado: {}".format(where_clause))
        arcpy.Select_analysis(capa, seleccion, where_clause)

        count = int(arcpy.GetCount_management(seleccion)[0])
        arcpy.AddMessage(u"Registros seleccionados: {}".format(count))

        if count == 0:
            arcpy.AddWarning(u"No se encontraron registros con EDITOR_USER = {}".format(usuario))
            return

        # -------------------------------------------------------------------
        # 2. CREAR BUFFER (con manejo de error sin detener el flujo)
        # -------------------------------------------------------------------
        arcpy.AddMessage(u"Generando buffer de {} sobre {} registros...".format(buffer_dist, count))
        try:
            arcpy.Buffer_analysis(
                seleccion, buffer_result, buffer_dist,
                "FULL", "ROUND", "ALL", "", "PLANAR"
            )
        except arcpy.ExecuteError:
            arcpy.AddWarning(u"⚠ ArcPy reportó un error durante la creación del buffer (posibles geometrías vacías).")
            arcpy.AddWarning(arcpy.GetMessages(2))  # Mensajes técnicos de ArcGIS
            arcpy.AddWarning(u"El proceso continuará sin detenerse.")
        except Exception as e:
            arcpy.AddWarning(u"⚠ Ocurrió un error inesperado durante la creación del buffer.")
            arcpy.AddWarning(u"Detalle: {}".format(e))
            arcpy.AddWarning(u"El proceso continuará sin detenerse.")

        # -------------------------------------------------------------------
        # 3. INSERTAR BUFFER EN CAPA DESTINO
        # -------------------------------------------------------------------
        if arcpy.Exists(buffer_result):
            arcpy.AddMessage(u"Insertando resultados en {}...".format(destino))
            arcpy.Append_management(buffer_result, destino, "NO_TEST")
        else:
            arcpy.AddWarning(u"No se generó ningún buffer válido; se omite la inserción.")
            return

        # -------------------------------------------------------------------
        # 4. ACTUALIZAR EL ÚLTIMO REGISTRO DEL USUARIO
        # -------------------------------------------------------------------
        valores_por_defecto = {
            "SUBTYPE": 1,
            "STATUS": "NR",
            "TYPE": "ABI",
            "COUNTRY": "CO",
            "FINANCIAL": "NA"
        }

        try:
            ultimo_id = None
            with arcpy.da.SearchCursor(
                destino, ["OBJECTID", "EDITOR_USER"],
                where_clause="UPPER(EDITOR_USER) = '{}'".format(usuario.upper())
            ) as cursor:
                for row in cursor:
                    if ultimo_id is None or row[0] > ultimo_id:
                        ultimo_id = row[0]

            if ultimo_id:
                arcpy.AddMessage(u"Último registro del usuario {} es OBJECTID = {}".format(usuario, ultimo_id))

                campos_existentes = [f.name for f in arcpy.ListFields(destino)]
                campos_actualizar = ["OBJECTID"] + [c for c in valores_por_defecto.keys() if c in campos_existentes]

                with arcpy.da.UpdateCursor(destino, campos_actualizar, where_clause="OBJECTID = {}".format(ultimo_id)) as cursor:
                    for row in cursor:
                        for i, campo in enumerate(campos_actualizar):
                            if campo == "OBJECTID":
                                continue
                            nuevo_valor = valores_por_defecto[campo]
                            row[i] = nuevo_valor
                            arcpy.AddMessage("   → Campo {} actualizado con '{}'".format(campo, nuevo_valor))
                        cursor.updateRow(row)

                arcpy.AddMessage(u"✔ Valores por defecto aplicados correctamente.")
            else:
                arcpy.AddWarning("No se encontró ningún registro para actualizar en {}".format(destino))

        except Exception as e:
            arcpy.AddWarning(u"No se pudo actualizar los campos del último registro.")
            arcpy.AddWarning(u"Detalle: {}".format(e))

        # -------------------------------------------------------------------
        # 5. FINALIZAR
        # -------------------------------------------------------------------
        total_destino = int(arcpy.GetCount_management(destino)[0])
        arcpy.AddMessage(u"Total registros en destino después del append: {}".format(total_destino))
        arcpy.AddMessage(u"✔ Proceso finalizado: {} registros procesados para usuario {}.".format(count, usuario))
        arcpy.AddMessage(u"=== FIN DEL PROCESO ===")

    except Exception as e:
        arcpy.AddError("Error en el proceso: {}".format(e))


# ---------------------------------------------------------------------------
# EJECUCIÓN PRINCIPAL
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()
