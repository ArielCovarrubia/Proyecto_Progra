
classDiagram
direction TB

class Vehiculo {
    -patente: str
    -responsable: str
    -contacto: str
}

class Tarifas {
    -por_minuto: int
    -diaria: int
    -mensual: int
}

class TipoModalidad {
    +POR_MINUTO: str
    +DIARIA: str
    +MENSUAL: str
}

class ModalidadCobro {
    <<abstract>>
    -tarifa: int
    +codigo: str
    +calcular(ingreso, salida)* int
}

class ModalidadPorMinuto {
    +codigo: str
    +calcular(ingreso, salida) int
}

class ModalidadDiaria {
    +codigo: str
    +calcular(ingreso, salida) int
}

class ModalidadMensual {
    +codigo: str
    +importe_contratacion: int
    +calcular(ingreso, salida) int
}

class Suscripcion {
    -patente: str
    -inicio: datetime
    -termino: datetime
    -modalidad: ModalidadMensual
    +DURACION: timedelta
    +importe: int
    +vigente_en(fecha) bool
    +se_superpone(otra) bool
}

class Estadia {
    -patente: str
    -ingreso: datetime
    -salida: datetime | None
    -modalidad: ModalidadCobro
    +finalizar(salida) int
}

class Pago {
    -importe: int
    -modalidad: str
    -registrado_en: datetime
}

ModalidadCobro <|-- ModalidadPorMinuto
ModalidadCobro <|-- ModalidadDiaria
ModalidadCobro <|-- ModalidadMensual
Estadia --> ModalidadCobro : utiliza
Suscripcion --> ModalidadMensual : utiliza
ModalidadCobro ..> TipoModalidad : utiliza

class Database {
    -engine: Engine
    -session_factory
    +crear_tablas() None
    +sesion() Iterator
    +cerrar() None
}

class ServicioEstacionamiento {
    -database: Database
    -tarifas: Tarifas
    +tarifas: Tarifas
    +registrar_vehiculo()
    +registrar_ingreso()
    +registrar_salida()
    +contratar_suscripcion()
    +listar_vehiculos()
    +listar_suscripciones()
    +vehiculos_presentes()
    +historial_estadias()
    +historial_pagos()
    -crear_modalidad(codigo) ModalidadCobro
}

ServicioEstacionamiento --> Database : utiliza
ServicioEstacionamiento --> Tarifas : utiliza
ServicioEstacionamiento ..> Vehiculo : crea
ServicioEstacionamiento ..> Estadia : crea
ServicioEstacionamiento ..> Suscripcion : crea
ServicioEstacionamiento ..> Pago : crea

class Base {
    <<DeclarativeBase>>
}

class VehiculoDB {
    +patente: str
    +responsable: str
    +contacto: str
    +estadias: list
    +suscripciones: list
}

class EstadiaDB {
    +id: int
    +patente: str
    +ingreso: datetime
    +salida: datetime | None
    +modalidad: str
    +suscripcion_id: int | None
    +importe: int | None
    +vehiculo: VehiculoDB
    +suscripcion: SuscripcionDB | None
    +pago: PagoDB | None
}

class SuscripcionDB {
    +id: int
    +patente: str
    +inicio: datetime
    +termino: datetime
    +importe: int
    +vehiculo: VehiculoDB
    +estadias: list
    +pago: PagoDB | None
}

class PagoDB {
    +id: int
    +estadia_id: int | None
    +suscripcion_id: int | None
    +modalidad: str
    +importe: int
    +registrado_en: datetime
    +estadia: EstadiaDB | None
    +suscripcion: SuscripcionDB | None
}

Base <|-- VehiculoDB
Base <|-- EstadiaDB
Base <|-- SuscripcionDB
Base <|-- PagoDB

VehiculoDB "1" --> "0..*" EstadiaDB : registra
VehiculoDB "1" --> "0..*" SuscripcionDB : contrata
SuscripcionDB "0..1" <-- "0..*" EstadiaDB : cubre
EstadiaDB "1" --> "0..1" PagoDB : genera
SuscripcionDB "1" --> "0..1" PagoDB : genera
