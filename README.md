
# Sistema de Gestión de Estacionamiento

## Descripción

Sistema de gestión de estacionamiento desarrollado en Python. Permite administrar vehículos, registrar ingresos y salidas, gestionar suscripciones mensuales, calcular cobros y consultar informes e historiales.

El proyecto utiliza programación orientada a objetos, programación funcional y persistencia de datos mediante SQLAlchemy y SQLite. Cuenta con una interfaz gráfica desarrollada con Tkinter.

## Tecnologías utilizadas

- Python 3.13.
- Tkinter: desarrollo de la interfaz gráfica.
- SQLAlchemy: gestión de persistencia de datos.
- SQLite: almacenamiento de información.
- Pytest: ejecución de pruebas automatizadas.

## Requisitos

- Python 3.13 instalado.
- pip para instalar las dependencias.

## Instalación

1. Clonar o descargar el repositorio.
2. Abrir una terminal en la carpeta raíz del proyecto.
3. Crear un entorno virtual:

```powershell
python -m venv .venv
```

4. Instalar las dependencias:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Ejecución del sistema

Desde la carpeta raíz del proyecto, ejecutar:

```powershell
.\.venv\Scripts\python.exe -m estacionamiento.gui
```

La aplicación utiliza una base de datos SQLite llamada `estacionamiento.db`.

La conexión y creación de las tablas se realizan automáticamente al inicializar la clase `Database`. La información queda almacenada para posteriores ejecuciones.

## Funcionalidades principales

### 1. Gestión de vehículos

- Registrar vehículos mediante patente, responsable y contacto.
- Consultar los vehículos registrados.
- Buscar vehículos por patente.
- Mostrar nuevamente todos los vehículos.

### 2. Ingresos y salidas

- Registrar el ingreso de vehículos.
- Seleccionar modalidad por minuto o diaria.
- Registrar la salida de vehículos.
- Calcular automáticamente el importe correspondiente según las tarifas.

### 3. Suscripciones

- Contratar suscripciones mensuales.
- Consultar las suscripciones registradas.
- Aplicar automáticamente una suscripción vigente a las estadías correspondientes.

### 4. Informes

- Consultar informes de pagos por período.
- Obtener la cantidad de pagos registrados.
- Calcular la recaudación total.
- Consultar la recaudación por modalidad.

### 5. Historial de estadías

- Consultar las estadías registradas.
- Filtrar por patente.
- Filtrar por fecha de ingreso.
- Filtrar por modalidad.
- Consultar las fechas de ingreso y salida y el importe.

### 6. Historial de pagos

- Consultar los pagos registrados.
- Filtrar por período.
- Filtrar por modalidad.
- Consultar la fecha, modalidad e importe de cada pago.

## Tarifas iniciales

Las tarifas de referencia del sistema son:

| Modalidad | Tarifa |
|---|---:|
| Por minuto | $200 |
| Diaria | $5.000 |
| Mensual | $45.000 |

Los valores están expresados en pesos chilenos y pueden configurarse mediante la clase `Tarifas`.


## Datos de ejemplo

El sistema crea automáticamente la base de datos SQLite (`estacionamiento.db`) y sus tablas cuando se inicia por primera vez. No se incorporan registros de ejemplo automáticamente.

Para generar datos de prueba o demostración, se pueden utilizar las funcionalidades de la interfaz gráfica:

1. Ejecutar la aplicación.
2. Ingresar a la pestaña **Vehículos** y registrar un vehículo con su patente, responsable y contacto.
3. Ingresar a **Ingresos y salidas** y registrar el ingreso del vehículo, seleccionando la modalidad de cobro correspondiente.
4. Registrar la salida del vehículo para calcular y guardar el pago.
5. Utilizar la pestaña **Suscripciones** para registrar una suscripción mensual.
6. Consultar las pestañas **Historial** e **Historial de pagos** para revisar los registros generados.
7. Utilizar la pestaña **Informes** para consultar la recaudación por período y modalidad.

De esta manera, cada usuario puede generar sus propios datos de demostración desde la aplicación, sin tener que modificar directamente la base de datos.

## Estructura del proyecto

```text
Proyecto_Progra/
│
├── docs/
│   ├── diagrama_clases.md
│   ├── diagrama_clases_1.png
│   └── diagrama_clases_2.png
│
├── estacionamiento/
│   ├── __init__.py
│   ├── database.py
│   ├── domain.py
│   ├── gui.py
│   ├── models.py
│   ├── processing.py
│   ├── services.py
│   └── README.md
│
├── tests/
│   ├── test_domain.py
│   ├── test_processing.py
│   └── test_services.py
│
├── requirements.txt
└── README.md
```

La base de datos `estacionamiento.db` se genera en la carpeta raíz cuando se inicializa el sistema.

### Descripción de los módulos

- `domain.py`: contiene las clases del dominio y las reglas de negocio, incluyendo tarifas, modalidades y cálculos.
- `database.py`: administra la conexión, las sesiones y la creación de tablas de la base de datos.
- `models.py`: define los modelos de persistencia mediante SQLAlchemy.
- `services.py`: implementa las operaciones de gestión de vehículos, estadías, pagos y suscripciones.
- `processing.py`: contiene funciones para filtrar pagos, obtener importes, calcular totales y generar informes.
- `gui.py`: implementa la interfaz gráfica del sistema con Tkinter.
- `tests/`: contiene las pruebas automatizadas.
- `docs/`: contiene la documentación y el diagrama de clases UML.

## Diagrama de clases UML

El diseño del sistema se representa mediante los siguientes diagramas:

### Diagrama 1

![Diagrama de clases UML - Parte 1](docs/diagrama_clases_1.png)

### Diagrama 2

![Diagrama de clases UML - Parte 2](docs/diagrama_clases_2.png)

También se encuentra disponible el archivo fuente en formato Mermaid: `docs/diagrama_clases.md`.

## Pruebas automatizadas

El proyecto utiliza Pytest para verificar el funcionamiento de sus componentes.

Para ejecutar todas las pruebas:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Las pruebas se organizan en tres archivos:

- `test_domain.py`: verifica las reglas de negocio, validaciones y cálculos de las clases del dominio.
- `test_services.py`: comprueba las operaciones de los servicios y la interacción con la base de datos.
- `test_processing.py`: verifica el procesamiento de pagos, filtros, cálculos de totales e informes.

## Programación funcional

El módulo `processing.py` utiliza herramientas de programación funcional como:

- `filter`: filtrar pagos según un período.
- `map`: obtener los importes de los pagos.
- `reduce`: calcular la recaudación total.
- `lambda`: definir funciones anónimas para las operaciones de procesamiento.

También incorpora funciones que trabajan con los datos recibidos sin modificar las colecciones originales.

## Dependencias

Las dependencias del proyecto se encuentran en `requirements.txt`:

- SQLAlchemy.
- Pytest.

Tkinter forma parte de la instalación habitual de Python para Windows.

## Repositorio GitHub

[https://github.com/ArielCovarrubia/Proyecto_Progra](https://github.com/ArielCovarrubia/Proyecto_Progra)

## Equipo de desarrollo

### Ariel Covarrubia

- GitHub: [@ArielCovarrubia](https://github.com/ArielCovarrubia)
- Responsabilidades: clases del dominio, reglas de negocio, modalidades de cobro, servicios y persistencia con SQLAlchemy/SQLite.

### Lisette Delgado

- GitHub: [@aloliss-17](https://github.com/aloliss-17)
- Responsabilidades: interfaz gráfica con Tkinter, búsquedas, filtros, informes, programación funcional, README, UML y documentación de pruebas.


