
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

### 9.1 Pruebas automatizadas

Se ejecutaron pruebas automatizadas utilizando `pytest` para verificar el funcionamiento de las reglas de negocio, el procesamiento funcional y los servicios del sistema.

El resultado obtenido fue:

**21 pruebas aprobadas de un total de 21.**

| Archivo de pruebas | Resultado |
|---|---:|
| `test_domain.py` | 7 aprobadas |
| `test_processing.py` | 6 aprobadas |
| `test_services.py` | 8 aprobadas |
| **Total** | **21 aprobadas** |

La evidencia de ejecución se encuentra en `evidencia_pruebas.png`.

### 9.2 Casos mínimos de verificación

La siguiente tabla detalla los nueve casos de verificación del enunciado, el resultado esperado, el resultado obtenido durante las pruebas y la forma en que el sistema los cubre.

| N° | Caso | Resultado esperado | Resultado obtenido | Verificado en |
|---|---|---|---|---|
| 1 | Un vehículo ingresa y sale correctamente | Se registra el ingreso, se calcula el importe al salir y se guarda el pago | El sistema registra ambos eventos, calcula el cobro y lo persiste en la base de datos | `test_entry_exit_records_payment_and_survives_reopening` |
| 2 | Estadía de 1 minuto y 10 segundos se cobra como 2 minutos | Importe = 2 × $200 = $400 | El sistema calcula `ceil(70 / 60) = 2` minutos y retorna $400 | `test_minute_rate_rounds_up_partial_minutes_and_charges_minimum` |
| 3 | Estadía de exactamente 24 horas se cobra como 1 día; una de 24 horas y 1 minuto se cobra como 2 días | $5.000 y $10.000 respectivamente | El sistema calcula `ceil(segundos / 86400)` y retorna los valores correctos en ambos casos | `test_daily_rate_rounds_up_partial_days` |
| 4 | Una suscripción vigente cubre la estadía sin generar un segundo pago | El ingreso se registra con modalidad mensual y la salida no genera un pago adicional | Al ingresar con suscripción activa, el sistema asigna la modalidad mensual automáticamente y el cobro de la estadía es $0 | `test_subscription_covers_stay_without_second_payment` |
| 5 | Una suscripción vencida no cubre la siguiente estadía | El vehículo debe pagar por minuto o por día en su próximo ingreso | El sistema verifica la vigencia al momento del ingreso; si la suscripción está vencida, aplica la modalidad seleccionada por el operador | `test_expired_subscription_does_not_cover_next_stay` |
| 6 | No es posible registrar dos ingresos simultáneos para un vehículo | El sistema rechaza el segundo ingreso con un mensaje de error | Se lanza `ValueError` con el mensaje "ya tiene una estadía activa"; la base de datos tiene un índice único condicional que refuerza esta restricción | `test_rejects_duplicate_active_stays_and_overlapping_subscriptions` |
| 7 | Los datos se conservan al reiniciar el programa | Vehículos, estadías y pagos persisten entre sesiones | La prueba crea datos, cierra y vuelve a abrir la base de datos y comprueba que los registros siguen disponibles | `test_entry_exit_records_payment_and_survives_reopening` |
| 8 | La recaudación considera el pago mensual una sola vez | El informe muestra el pago de la suscripción sin duplicarlo con el cobro de la estadía cubierta | Las estadías con suscripción no generan un registro en la tabla de pagos; el único pago mensual es el de la contratación | `test_subscription_covers_stay_without_second_payment` |
| 9 | Los datos incorrectos producen mensajes comprensibles y no interrumpen la aplicación | El sistema muestra un aviso y continúa funcionando con normalidad | Todos los botones de la interfaz capturan las excepciones con `try/except` y las muestran con `messagebox.showerror`; la aplicación no se cierra | Verificado manualmente en la interfaz gráfica |

## 10. Limitaciones conocidas

- Las tarifas son fijas y se configuran únicamente en el código. No existe una pantalla de administración para modificarlas desde la interfaz sin editar `domain.py`.
- La interfaz no permite editar ni eliminar vehículos ya registrados. Para hacerlo sería necesario operar directamente sobre la base de datos.
- El sistema gestiona un único estacionamiento. No contempla múltiples sucursales ni autenticación de usuarios, ya que el enunciado no lo requiere.
- Las fechas de ingreso y salida corresponden al momento real en que se realiza la operación. No existe un formulario para ingresar fechas pasadas desde la interfaz gráfica.

## 11. Conclusión

El desarrollo de este proyecto permitió aplicar de forma integrada los conceptos de programación orientada a objetos, programación funcional y persistencia de datos mediante SQLAlchemy.

La separación del código en módulos con responsabilidades definidas facilitó el mantenimiento y las pruebas de cada componente por separado. La jerarquía de modalidades de cobro basada en una clase abstracta demostró ser una decisión de diseño adecuada, ya que permitió agregar o modificar modalidades sin afectar el resto del sistema.

Las 21 pruebas automatizadas aprobadas y la verificación manual de los nueve casos mínimos del enunciado confirman que el sistema cumple con los requisitos funcionales y técnicos establecidos.
