class persona():
    def __init__(self, nombre):
        self.nombre = nombre


class usuario(persona):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.reservas = []


class empleado(persona):
    def __init__(self, nombre, rol):
        super().__init__(nombre)
        self.rol = rol  
    
    def empleados_rol(self):
        print(f"Empleado: {self.nombre}, Area que trabaja: {self.rol}")

class espacio:
    def __init__(self, nombre):
        self.nombre = nombre

class sala(espacio):
    def __init__(self, nombre, tipo, capacidad):
        super().__init__(nombre)
        self.tipo = tipo
        self.capacidad = capacidad


class zona_comida(espacio):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.productos = []


class peli:
    def __init__(self, titulo, duracion, clasificacion, genero):
        self.tit = titulo
        self.dur = duracion
        self.clasi = clasificacion
        self.gen = genero


class promocion:
    def __init__(self, nombre, descuento):
        self.nombre = nombre
        self.descuento = descuento


class funcion:
    def __init__(self, pelicula, sala, hora):
        self.peli = pelicula
        self.sal = sala
        self.hora = hora


class reserva:
    def __init__(self, usuario, funcion, promocion=None):
        self.usua = usuario
        self.fun = funcion
        self.promo = promocion

    def mostrar_reser(self):
        print("\nReserva:")
        print(f"Usuario: {self.usua.nombre}")
        print(f"Película: {self.fun.peli.tit}")
        print(f"Duración: {self.fun.peli.dur}")
        print(f"Clasificación: {self.fun.peli.clasi}")
        print(f"Género: {self.fun.peli.gen}")
        print(f"Sala: {self.fun.sal.nombre}")
        print(f"Tipo de sala: {self.fun.sal.tipo}")
        print(f"Hora: {self.fun.hora}")

        if self.promo:
            print(f"\nPromoción: {self.promo.nombre}")
            print(f"Descuento: {self.promo.descuento}%")