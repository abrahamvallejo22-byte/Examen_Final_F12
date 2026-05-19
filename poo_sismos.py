"""
Ejercicio 5 — Programación Orientada a Objetos
Examen Final — Programación 1 (F12) — Variante A: Sismos USGS

Estudiante: Abraham Vallejo
Carnet    : 202301111
"""


class EventoSismico:
    """Representa un evento sísmico genérico registrado en algún lugar del mundo."""

    def __init__(self, lugar, fecha):
        self.lugar = lugar
        self.fecha = fecha

    def clasificar(self):
        pass

    def descripcion(self):
        pass

    def __str__(self):
        return self.descripcion() or f"EventoSismico en {self.lugar}"

    def __repr__(self):
        return f"{self.__class__.__name__}(lugar={self.lugar!r}, fecha={self.fecha!r})"


class Sismo(EventoSismico):
    """
    Representa un sismo con sus atributos medidos.

    Atributos:
        lugar       (str)   : descripción del lugar (columna 'place' del DataFrame)
        fecha       (str)   : fecha y hora UTC del evento (columna 'time')
        magnitud    (float) : magnitud del sismo (columna 'mag')
        profundidad (float) : profundidad del foco en km (columna 'depth')
        tipo_escala (str)   : escala de magnitud usada (columna 'magType')
    """

    def __init__(self, lugar, fecha, magnitud, profundidad, tipo_escala="mww"):
        super().__init__(lugar, fecha)
        self.magnitud    = magnitud
        self.profundidad = profundidad
        self.tipo_escala = tipo_escala

    def clasificar(self):
        """
        Clasifica el sismo según su magnitud.

        Retorna:
            str: categoría del sismo
        """
        if self.magnitud < 6.0:
            return 'Moderado-Fuerte'
        elif self.magnitud < 7.0:
            return 'Fuerte'
        elif self.magnitud < 8.0:
            return 'Mayor'
        else:
            return 'Gran terremoto'

    def clasificar_profundidad(self):
        """
        Clasifica el sismo según la profundidad del foco.

        Retorna:
            str: tipo de sismo por profundidad
        """
        if self.profundidad < 70:
            return 'Superficial'
        elif self.profundidad < 300:
            return 'Intermedio'
        else:
            return 'Profundo'

    def es_peligroso(self):
        """
        Determina si el sismo es potencialmente peligroso en superficie.

        Criterio: magnitud >= 7.0  Y  profundidad < 70 km

        Retorna:
            bool: True si cumple ambos criterios, False en caso contrario
        """
        return self.magnitud >= 7.0 and self.profundidad < 70

    def descripcion(self):
        """
        Retorna una cadena con el resumen del sismo.

        Formato: "Sismo mag=7.10 | Mayor | Superficial | Lugar: Tonga Region | Escala: mww"

        Retorna:
            str: descripción formateada del sismo
        """
        return (
            f"Sismo mag={self.magnitud:.2f} | "
            f"{self.clasificar()} | "
            f"{self.clasificar_profundidad()} | "
            f"Lugar: {self.lugar} | "
            f"Escala: {self.tipo_escala}"
        )

    def __str__(self):
        return self.descripcion()

    def __repr__(self):
        return (
            f"Sismo(lugar={self.lugar!r}, magnitud={self.magnitud}, "
            f"profundidad={self.profundidad}, tipo_escala={self.tipo_escala!r})"
        )


class CatalogoSismos:
    """
    Colección de objetos Sismo con métodos de consulta y resumen.

    Atributos:
        nombre  (str)  : nombre descriptivo del catálogo
        _sismos (list) : lista interna de objetos Sismo
    """

    def __init__(self, nombre="Catálogo de Sismos"):
        self.nombre  = nombre
        self._sismos = []

    def agregar(self, sismo):
        """Agrega un objeto Sismo al catálogo."""
        self._sismos.append(sismo)

    def __len__(self):
        """Retorna el total de sismos en el catálogo."""
        return len(self._sismos)

    def el_mas_intenso(self):
        """
        Encuentra el sismo con la mayor magnitud.

        Retorna:
            Sismo : el objeto con la magnitud más alta
            None  : si el catálogo está vacío
        """
        if not self._sismos:
            return None

        mas_intenso = self._sismos[0]
        for sismo in self._sismos:
            if sismo.magnitud > mas_intenso.magnitud:
                mas_intenso = sismo
        return mas_intenso

    def filtrar_por_categoria(self, categoria):
        """
        Retorna una lista con todos los sismos de la categoría dada.

        Parámetro:
            categoria (str): 'Moderado-Fuerte', 'Fuerte', 'Mayor' o 'Gran terremoto'

        Retorna:
            list: lista de objetos Sismo filtrada (puede estar vacía)
        """
        resultado = []
        for sismo in self._sismos:
            if sismo.clasificar() == categoria:
                resultado.append(sismo)
        return resultado

    def resumen(self):
        """
        Imprime un resumen del catálogo con nombre, total, sismo más intenso
        y cantidad de sismos por categoría.
        """
        print("=" * 55)
        print(f"  Catálogo  : {self.nombre}")
        print(f"  Total     : {len(self)} sismos")
        print("=" * 55)

        mas_intenso = self.el_mas_intenso()
        if mas_intenso:
            print(f"\nSismo más intenso:")
            print(f"  {mas_intenso}")

        print("\nDistribución por categoría:")
        categorias = ['Moderado-Fuerte', 'Fuerte', 'Mayor', 'Gran terremoto']
        for cat in categorias:
            grupo = self.filtrar_por_categoria(cat)
            print(f"  {cat:<18}: {len(grupo)} sismos")
        print("=" * 55)
