from django.shortcuts import render


costos = {
    "Empresa 1": {"T": 20, "H": 30, "V": 20, "W": 40},
    "Empresa 2": {"T": 50, "H": 50, "V": 40, "W": 50},
    "Empresa 3": {"T": 60, "H": 55, "V": 50, "W": 60},
    "Empresa 4": {"T": 100, "H": 80, "V": 60, "W": 70},
}

tipos = ["T", "H", "V", "W"]


def heuristica(asignaciones, usadas):

    h = 0

    for tipo in tipos[len(asignaciones):]:

        minimo = 999999

        for empresa in costos:

            if empresa not in usadas:

                precio = costos[empresa][tipo]

                if precio < minimo:
                    minimo = precio

        h += minimo

    return h


def a_estrella():

    empresas = list(costos.keys())

    frontera = [
        {
            "asignaciones": [],
            "usadas": [],
            "g": 0
        }
    ]

    while frontera:

        frontera.sort(
            key=lambda nodo:
            nodo["g"] +
            heuristica(
                nodo["asignaciones"],
                nodo["usadas"]
            )
        )

        nodo = frontera.pop(0)

        if len(nodo["asignaciones"]) == len(tipos):
            return nodo["asignaciones"], nodo["g"]

        nivel = len(nodo["asignaciones"])

        tipo_actual = tipos[nivel]

        for empresa in empresas:

            if empresa not in nodo["usadas"]:

                costo = costos[empresa][tipo_actual]

                nueva_asignacion = nodo["asignaciones"] + [
                    {
                        "tipo": tipo_actual,
                        "empresa": empresa,
                        "costo": costo
                    }
                ]

                nuevo_nodo = {
                    "asignaciones": nueva_asignacion,
                    "usadas": nodo["usadas"] + [empresa],
                    "g": nodo["g"] + costo
                }

                frontera.append(nuevo_nodo)

    return None, None


def index(request):

    global costos
    global tipos

    resultado = None
    total = None

    if request.method == "POST":

        accion = request.POST.get("accion")

        # AGREGAR EMPRESA
        if accion == "agregar_empresa":

            empresa = request.POST.get("empresa")

            costos[empresa] = {}

            for tipo in tipos:

                valor = request.POST.get(f"costo_{tipo}")

                costos[empresa][tipo] = int(valor)

        # ELIMINAR EMPRESA
        elif accion == "eliminar_empresa":

            empresa = request.POST.get("empresa_eliminar")

            if empresa in costos:
                del costos[empresa]

        # AGREGAR TIPO
        elif accion == "agregar_tipo":

            tipo = request.POST.get("tipo")

            tipos.append(tipo)

            for empresa in costos:

                precio = request.POST.get(
                    f"precio_{empresa}"
                )

                costos[empresa][tipo] = int(precio)

        # ELIMINAR TIPO
        elif accion == "eliminar_tipo":

            tipo = request.POST.get("tipo_eliminar")

            if tipo in tipos:

                tipos.remove(tipo)

                for empresa in costos:
                    del costos[empresa][tipo]

        # EJECUTAR A*
        elif accion == "resolver":

            resultado, total = a_estrella()

    return render(
        request,
        "index.html",
        {
            "costos": costos,
            "tipos": tipos,
            "resultado": resultado,
            "total": total
        }
    )