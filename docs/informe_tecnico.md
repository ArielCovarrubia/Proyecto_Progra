
# Informe técnico: Sistema de gestión de estacionamiento

## 1. Introducción

El presente proyecto consiste en el desarrollo de un sistema de gestión de estacionamiento utilizando Python. Su objetivo es permitir administrar vehículos, registrar ingresos y salidas, gestionar suscripciones y controlar los pagos realizados.

La aplicación cuenta con una interfaz gráfica desarrollada con Tkinter y utiliza SQLite junto con SQLAlchemy para almacenar la información de manera persistente.

El sistema fue diseñado aplicando conceptos de programación orientada a objetos, programación funcional y separación de responsabilidades.

## 2. Arquitectura del proyecto

El proyecto se organizó en módulos para separar las responsabilidades y facilitar el mantenimiento del código.

- `domain.py`: contiene las clases principales del dominio, las modalidades de cobro y las reglas de validación.
- `models.py`: define los modelos de base de datos mediante SQLAlchemy.
- `database.py`: administra la conexión con la base de datos, las sesiones y las transacciones.
- `services.py`: implementa las operaciones y reglas de negocio del estacionamiento.
- `processing.py`: contiene las funciones de procesamiento de pagos e informes.
- `gui.py`: implementa la interfaz gráfica mediante Tkinter.

Esta organización permite mantener separadas la interfaz, la lógica del negocio, la persistencia y el procesamiento de información.

## 3. Programación orientada a objetos

Se aplicaron los principales conceptos de programación orientada a objetos:

### 3.1 Encapsulamiento

Se utilizaron atributos privados mediante doble guion bajo (`__`) para proteger la información de las clases.

Por ejemplo, las clases `Vehiculo`, `Tarifas`, `Estadia`, `Suscripcion` y `Pago` mantienen sus datos encapsulados.

### 3.2 Propiedades y validaciones

Se implementaron propiedades (`@property`) y métodos setters para controlar el acceso y la modificación de los atributos.

Estas propiedades permiten validar datos como patentes, responsables, contactos y tarifas antes de modificarlos.

### 3.3 Abstracción

Se definió la clase abstracta `ModalidadCobro`, que establece una estructura común para las distintas modalidades de cobro mediante el método abstracto `calcular()`.

### 3.4 Herencia

Se implementaron las clases `ModalidadPorMinuto`, `ModalidadDiaria` y `ModalidadMensual`, que heredan de `ModalidadCobro`.

### 3.5 Polimorfismo

Las distintas modalidades implementan su propio método `calcular()`. De esta manera, el sistema puede calcular los cobros utilizando una interfaz común, sin necesitar conocer internamente cómo funciona cada modalidad.

## 4. Reglas de negocio

El sistema contempla las siguientes reglas:

- El cobro por minuto considera los minutos parciales como minutos completos.
- El cobro diario considera los días parciales como días completos.
- La modalidad mensual permite contratar una suscripción con una duración de 30 días.
- Una suscripción vigente puede cubrir una estadía sin generar un segundo cobro.
- Una suscripción vencida no cubre nuevas estadías.
- Un vehículo no puede mantener dos estadías activas simultáneamente.
- No se permiten períodos de suscripción superpuestos para un mismo vehículo.
- Los datos ingresados deben cumplir las validaciones correspondientes.

Las tarifas predeterminadas del sistema son:

| Modalidad | Tarifa |
|---|---:|
| Por minuto | $200 |
| Diaria | $5.000 |
| Mensual | $45.000 |

## 5. Persistencia de datos con SQLAlchemy

Se utilizó SQLAlchemy como herramienta de mapeo objeto-relacional (ORM), junto con una base de datos SQLite.

Se definieron los siguientes modelos:

- `VehiculoDB`
- `EstadiaDB`
- `SuscripcionDB`
- `PagoDB`

Se implementaron claves primarias, claves foráneas y relaciones entre las entidades para mantener la integridad de los datos.

Además, se utilizaron restricciones para evitar pagos inválidos y estadías activas duplicadas.

La clase `Database` administra las sesiones y las transacciones. Cuando una operación presenta un error, se ejecuta un `rollback()` para revertir los cambios y evitar que la base de datos quede en un estado inconsistente.

## 6. Programación funcional

En el módulo `processing.py` se aplicaron herramientas de programación funcional para procesar los pagos y generar informes.

Se utilizaron:

- `filter()`: para seleccionar pagos dentro de un período.
- `map()`: para obtener los importes de los pagos.
- `reduce()`: para calcular la recaudación total.
- `lambda`: para definir funciones pequeñas utilizadas en el procesamiento.

También se implementaron funciones puras: `filtrar_pagos_por_periodo()`, `obtener_importes()` y `calcular_total()`. Estas funciones no modifican los datos de entrada ni producen efectos secundarios; para los mismos argumentos siempre retornan el mismo resultado. Esto las hace predecibles, fáciles de probar y reutilizables sin riesgo de alterar el estado del sistema.

El sistema permite generar informes con la cantidad de pagos, el total recaudado y la recaudación por modalidad.

## 7. Interfaz gráfica

La interfaz fue desarrollada utilizando Tkinter y permite interactuar con las funcionalidades del sistema sin necesidad de utilizar directamente la consola.

Se organizaron las funciones en distintas pestañas:

- Vehículos.
- Ingresos y salidas.
- Suscripciones.
- Informes.
- Historial.
- Historial de pagos.

También se incorporaron búsquedas y filtros para facilitar la consulta de información, además de mensajes de confirmación y advertencia para informar al usuario sobre errores o resultados de las operaciones.

## 8. Diagrama de clases UML

El diseño del sistema se representa mediante el diagrama de clases UML, que muestra las principales clases, sus atributos, métodos y relaciones.

El diagrama se encuentra dividido en dos imágenes para facilitar su visualización:

![Diagrama de clases UML - Parte 1](diagrama_clases_1.png)

![Diagrama de clases UML - Parte 2](diagrama_clases_2.png)

El archivo fuente del diagrama se encuentra en `diagrama_clases.md`.

## 9. Pruebas realizadas

Se ejecutaron pruebas automatizadas utilizando `pytest` para verificar el funcionamiento de las reglas de negocio, el procesamiento funcional y los servicios del sistema.

El resultado obtenido fue:

**21 pruebas aprobadas de un total de 21.**

| Archivo de pruebas | Resultado |
|---|---:|
| `test_domain.py` | 7 aprobadas |
| `test_processing.py` | 6 aprobadas |
| `test_services.py` | 8 aprobadas |
| **Total** | **21 aprobadas** |

Las pruebas verificaron, entre otros aspectos:

- Cálculo de tarifas por minuto y por día.
- Validación de suscripciones.
- Filtrado y cálculo de pagos.
- Registro de ingresos y salidas.
- Persistencia de información.
- Prevención de estadías activas duplicadas.
- Reversión de operaciones cuando ocurre un error.

La evidencia de ejecución se encuentra en `evidencia_pruebas.png`.

## 10. Conclusión

El desarrollo de este proyecto permitió aplicar conceptos de programación orientada a objetos, programación funcional y persistencia de datos mediante SQLAlchemy.

La separación de responsabilidades facilitó la organización del código y permitió desarrollar una aplicación con interfaz gráfica para administrar las operaciones de un estacionamiento.

Las pruebas automatizadas permitieron comprobar el funcionamiento de las principales reglas de negocio, obteniendo un resultado de 21 pruebas aprobadas de 21 ejecutadas.
