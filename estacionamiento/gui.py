
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from estacionamiento.processing import generar_informe

from estacionamiento.database import Database
from estacionamiento.services import ServicioEstacionamiento
from estacionamiento.domain import TipoModalidad


class AplicacionEstacionamiento:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Gestión de Estacionamiento")
        self.ventana.geometry("1000x650")
        self.ventana.minsize(800, 500)

        # Conexión con la base de datos y los servicios
        self.database = Database()
        self.servicio = ServicioEstacionamiento(self.database)

        self.crear_interfaz()

    def crear_interfaz(self):
        titulo = ttk.Label(
            self.ventana,
            text="Sistema de Gestión de Estacionamiento",
            font=("Arial", 20, "bold")
        )
        titulo.pack(pady=20)

        self.pestanas = ttk.Notebook(self.ventana)
        self.pestanas.pack(fill="both", expand=True, padx=20, pady=10)

        self.crear_pestana_vehiculos()
        self.crear_pestana_ingresos_salidas()
        self.crear_pestana_suscripciones()
        self.crear_pestana_informes()

    def crear_pestana(self, nombre):
        marco = ttk.Frame(self.pestanas, padding=20)
        self.pestanas.add(marco, text=nombre)

        ttk.Label(
            marco,
            text=f"Sección de {nombre}",
            font=("Arial", 14)
        ).pack(pady=20)

    def crear_pestana_vehiculos(self):
        marco = ttk.Frame(self.pestanas, padding=20)
        self.pestanas.add(marco, text="Vehículos")

        ttk.Label(
            marco,
            text="Registrar nuevo vehículo",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        formulario = ttk.Frame(marco)
        formulario.pack(pady=10)

        # Campo patente
        ttk.Label(formulario, text="Patente:").grid(
            row=0, column=0, padx=10, pady=10, sticky="w"
        )
        self.entrada_patente = ttk.Entry(formulario, width=30)
        self.entrada_patente.grid(row=0, column=1, padx=10, pady=10)

        # Campo responsable
        ttk.Label(formulario, text="Responsable:").grid(
            row=1, column=0, padx=10, pady=10, sticky="w"
        )
        self.entrada_responsable = ttk.Entry(formulario, width=30)
        self.entrada_responsable.grid(row=1, column=1, padx=10, pady=10)

        # Campo contacto
        ttk.Label(formulario, text="Contacto:").grid(
            row=2, column=0, padx=10, pady=10, sticky="w"
        )
        self.entrada_contacto = ttk.Entry(formulario, width=30)
        self.entrada_contacto.grid(row=2, column=1, padx=10, pady=10)

        # Botón para registrar
        ttk.Button(
            marco,
            text="Registrar vehículo",
            command=self.registrar_vehiculo
        ).pack(pady=15)

        # Tabla de vehículos registrados
        ttk.Label(
            marco,
            text="Vehículos registrados",
            font=("Arial", 14, "bold")
        ).pack(pady=10)

        columnas = ("patente", "responsable", "contacto")

        self.tabla_vehiculos = ttk.Treeview(
            marco,
            columns=columnas,
            show="headings",
            height=10
        )

        self.tabla_vehiculos.heading("patente", text="Patente")
        self.tabla_vehiculos.heading("responsable", text="Responsable")
        self.tabla_vehiculos.heading("contacto", text="Contacto")

        self.tabla_vehiculos.column("patente", width=150)
        self.tabla_vehiculos.column("responsable", width=250)
        self.tabla_vehiculos.column("contacto", width=200)

        self.tabla_vehiculos.pack(fill="both", expand=True)

        self.actualizar_tabla_vehiculos()
        self.actualizar_vehiculos_combo()
        self.actualizar_suscripciones()

    def registrar_vehiculo(self):
        patente = self.entrada_patente.get().strip().upper()
        responsable = self.entrada_responsable.get().strip()
        contacto = self.entrada_contacto.get().strip()

        if not patente or not responsable or not contacto:
            messagebox.showwarning(
                "Datos incompletos",
                "Debes completar todos los campos."
            )
            return

        try:
            self.servicio.registrar_vehiculo(
                patente,
                responsable,
                contacto
            )

            messagebox.showinfo(
                "Registro exitoso",
                f"El vehículo {patente} fue registrado correctamente."
            )

            self.entrada_patente.delete(0, tk.END)
            self.entrada_responsable.delete(0, tk.END)
            self.entrada_contacto.delete(0, tk.END)
            self.actualizar_tabla_vehiculos()

        except Exception as error:
            messagebox.showerror(
                "Error al registrar",
                str(error)
            )

    def crear_pestana_ingresos_salidas(self):
        marco = ttk.Frame(self.pestanas, padding=20)
        self.pestanas.add(marco, text="Ingresos y salidas")

        ttk.Label(
            marco,
            text="Control de ingresos y salidas",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        formulario = ttk.Frame(marco)
        formulario.pack(pady=10)

        ttk.Label(formulario, text="Vehículo:").grid(
            row=0, column=0, padx=10, pady=10
        )

        self.combo_patente = ttk.Combobox(
            formulario, width=25, state="readonly"
        )
        self.combo_patente.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(formulario, text="Modalidad:").grid(
            row=1, column=0, padx=10, pady=10
        )

        self.combo_modalidad = ttk.Combobox(
            formulario,
            values=("Por minuto", "Diaria"),
            width=25,
            state="readonly"
        )
        self.combo_modalidad.grid(row=1, column=1, padx=10, pady=10)
        self.combo_modalidad.current(0)

        botones = ttk.Frame(marco)
        botones.pack(pady=10)

        ttk.Button(
            botones,
            text="Registrar ingreso",
            command=self.registrar_ingreso
        ).pack(side="left", padx=10)

        ttk.Button(
            botones,
            text="Registrar salida",
            command=self.registrar_salida
        ).pack(side="left", padx=10)

        ttk.Label(
            marco,
            text="Vehículos actualmente en el estacionamiento",
            font=("Arial", 13, "bold")
        ).pack(pady=10)

        columnas = ("patente", "ingreso", "modalidad")

        self.tabla_presentes = ttk.Treeview(
            marco,
            columns=columnas,
            show="headings",
            height=10
        )

        self.tabla_presentes.heading("patente", text="Patente")
        self.tabla_presentes.heading("ingreso", text="Fecha de ingreso")
        self.tabla_presentes.heading("modalidad", text="Modalidad")

        self.tabla_presentes.column("patente", width=150)
        self.tabla_presentes.column("ingreso", width=250)
        self.tabla_presentes.column("modalidad", width=180)

        self.tabla_presentes.pack(fill="both", expand=True)

        self.actualizar_vehiculos_combo()
        self.actualizar_tabla_presentes()

    def crear_pestana_suscripciones(self):
        marco = ttk.Frame(self.pestanas, padding=20)
        self.pestanas.add(marco, text="Suscripciones")

        ttk.Label(
            marco,
            text="Administración de suscripciones mensuales",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        formulario = ttk.Frame(marco)
        formulario.pack(pady=10)

        ttk.Label(
            formulario,
            text="Vehículo:"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.combo_suscripcion = ttk.Combobox(
            formulario,
            width=25,
            state="readonly"
        )
        self.combo_suscripcion.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(
            formulario,
            text="Tarifa mensual:"
        ).grid(row=1, column=0, padx=10, pady=10)

        ttk.Label(
            formulario,
            text=f"${self.servicio.tarifas.mensual:,}"
        ).grid(row=1, column=1, padx=10, pady=10)

        ttk.Button(
            marco,
            text="Contratar suscripción",
            command=self.registrar_suscripcion
        ).pack(pady=15)

        ttk.Label(
            marco,
            text="Suscripciones registradas",
            font=("Arial", 13, "bold")
        ).pack(pady=10)

        columnas = ("patente", "inicio", "termino", "importe")

        self.tabla_suscripciones = ttk.Treeview(
            marco,
            columns=columnas,
            show="headings",
            height=10
        )

        self.tabla_suscripciones.heading("patente", text="Patente")
        self.tabla_suscripciones.heading("inicio", text="Fecha de inicio")
        self.tabla_suscripciones.heading("termino", text="Fecha de vencimiento")
        self.tabla_suscripciones.heading("importe", text="Importe")

        self.tabla_suscripciones.column("patente", width=120)
        self.tabla_suscripciones.column("inicio", width=180)
        self.tabla_suscripciones.column("termino", width=180)
        self.tabla_suscripciones.column("importe", width=120)

        self.tabla_suscripciones.pack(fill="both", expand=True)

        self.actualizar_suscripciones()

    def actualizar_suscripciones(self):
        vehiculos = self.servicio.listar_vehiculos()
        patentes = [vehiculo.patente for vehiculo in vehiculos]

        self.combo_suscripcion["values"] = patentes

        if patentes:
            self.combo_suscripcion.current(0)

        for elemento in self.tabla_suscripciones.get_children():
            self.tabla_suscripciones.delete(elemento)

        suscripciones = self.servicio.listar_suscripciones()

        for suscripcion in suscripciones:
            self.tabla_suscripciones.insert(
                "",
                tk.END,
                values=(
                    suscripcion.patente,
                    suscripcion.inicio.strftime("%d-%m-%Y"),
                    suscripcion.termino.strftime("%d-%m-%Y"),
                    f"${suscripcion.importe:,}"
                )
            )

    def registrar_suscripcion(self):
        patente = self.combo_suscripcion.get()

        if not patente:
            messagebox.showwarning(
                "Vehículo no seleccionado",
                "Primero debes registrar y seleccionar un vehículo."
            )
            return

        try:
            suscripcion = self.servicio.contratar_suscripcion(patente)

            messagebox.showinfo(
                "Suscripción contratada",
                f"Vehículo: {patente}\n"
                f"Vencimiento: {suscripcion.termino.strftime('%d-%m-%Y')}\n"
                f"Total pagado: ${suscripcion.importe:,}"
            )

            self.actualizar_suscripciones()

        except Exception as error:
            messagebox.showerror(
                "Error al contratar",
                str(error)
            )

    def crear_pestana_informes(self):
        marco = ttk.Frame(self.pestanas, padding=20)
        self.pestanas.add(marco, text="Informes")

        ttk.Label(
            marco,
            text="Informes de recaudación",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        filtros = ttk.Frame(marco)
        filtros.pack(pady=10)

        ttk.Label(filtros, text="Desde (DD-MM-AAAA):").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.fecha_desde = ttk.Entry(filtros, width=15)
        self.fecha_desde.grid(row=0, column=1, padx=5, pady=5)
        self.fecha_desde.insert(0, datetime.now().replace(day=1).strftime("%d-%m-%Y"))

        ttk.Label(filtros, text="Hasta (DD-MM-AAAA):").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.fecha_hasta = ttk.Entry(filtros, width=15)
        self.fecha_hasta.grid(row=0, column=3, padx=5, pady=5)
        self.fecha_hasta.insert(0, datetime.now().strftime("%d-%m-%Y"))

        ttk.Button(
            filtros,
            text="Generar informe",
            command=self.generar_informe_interfaz
        ).grid(row=0, column=4, padx=10, pady=5)

        self.etiqueta_total = ttk.Label(
            marco,
            text="Recaudación total: $0",
            font=("Arial", 14, "bold")
        )
        self.etiqueta_total.pack(pady=10)

        self.etiqueta_cantidad = ttk.Label(
            marco,
            text="Cantidad de pagos: 0"
        )
        self.etiqueta_cantidad.pack(pady=5)

        ttk.Label(
            marco,
            text="Recaudación por modalidad",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        self.tabla_informes = ttk.Treeview(
            marco,
            columns=("modalidad", "total"),
            show="headings",
            height=6
        )

        self.tabla_informes.heading("modalidad", text="Modalidad")
        self.tabla_informes.heading("total", text="Recaudación")

        self.tabla_informes.column("modalidad", width=200)
        self.tabla_informes.column("total", width=150)

        self.tabla_informes.pack(fill="both", expand=True)

    def generar_informe_interfaz(self):
        try:
            desde = datetime.strptime(
                self.fecha_desde.get(), "%d-%m-%Y"
            )

            hasta = datetime.strptime(
                self.fecha_hasta.get(), "%d-%m-%Y"
            ).replace(hour=23, minute=59, second=59)

            if desde > hasta:
                raise ValueError("La fecha inicial no puede ser posterior a la fecha final.")

            pagos = self.servicio.historial_pagos()

            informe = generar_informe(pagos, desde, hasta)

            self.etiqueta_total.config(
                text=f"Recaudación total: ${informe['total']:,}"
            )

            self.etiqueta_cantidad.config(
                text=f"Cantidad de pagos: {informe['cantidad_pagos']}"
            )

            for elemento in self.tabla_informes.get_children():
                self.tabla_informes.delete(elemento)

            nombres = {
                "por_minuto": "Por minuto",
                "diaria": "Diaria",
                "mensual": "Mensual"
            }

            for modalidad, total in informe["por_modalidad"].items():
                self.tabla_informes.insert(
                    "",
                    tk.END,
                    values=(
                        nombres.get(modalidad, modalidad),
                        f"${total:,}"
                    )
                )

            if informe["cantidad_pagos"] == 0:
                messagebox.showinfo(
                    "Sin resultados",
                    "No se encontraron pagos en el período seleccionado."
                )

        except ValueError as error:
            messagebox.showwarning(
                "Fechas incorrectas",
                f"Revisa las fechas ingresadas.\n{error}"
            )

        except Exception as error:
            messagebox.showerror(
                "Error al generar informe",
                str(error)
            )

    def actualizar_vehiculos_combo(self):
        vehiculos = self.servicio.listar_vehiculos()
        patentes = [vehiculo.patente for vehiculo in vehiculos]

        self.combo_patente["values"] = patentes

        if patentes:
            self.combo_patente.current(0)
        else:
            self.combo_patente.set("")

    def actualizar_tabla_presentes(self):
        for elemento in self.tabla_presentes.get_children():
            self.tabla_presentes.delete(elemento)

        estadias = self.servicio.vehiculos_presentes()

        for estadia in estadias:
            self.tabla_presentes.insert(
                "",
                tk.END,
                values=(
                    estadia.patente,
                    estadia.ingreso.strftime("%d-%m-%Y %H:%M"),
                    estadia.modalidad
                )
            )

    def registrar_ingreso(self):
        patente = self.combo_patente.get()
        modalidad_texto = self.combo_modalidad.get()

        if not patente or not modalidad_texto:
            messagebox.showwarning(
                "Datos incompletos",
                "Selecciona un vehículo y una modalidad."
            )
            return

        if modalidad_texto == "Por minuto":
            modalidad = TipoModalidad.POR_MINUTO
        else:
            modalidad = TipoModalidad.DIARIA

        try:
            self.servicio.registrar_ingreso(patente, modalidad)

            messagebox.showinfo(
                "Ingreso registrado",
                f"El vehículo {patente} ingresó correctamente."
            )

            self.actualizar_tabla_presentes()

        except Exception as error:
            messagebox.showerror("Error de ingreso", str(error))

    def registrar_salida(self):
        patente = self.combo_patente.get()

        if not patente:
            messagebox.showwarning(
                "Vehículo no seleccionado",
                "Selecciona un vehículo."
            )
            return

        try:
            estadia = self.servicio.registrar_salida(patente)

            messagebox.showinfo(
                "Salida registrada",
                f"Vehículo: {patente}\n"
                f"Total a pagar: ${estadia.importe:,}"
            )

            self.actualizar_tabla_presentes()

        except Exception as error:
            messagebox.showerror("Error de salida", str(error))

    def actualizar_tabla_vehiculos(self):
        # Limpiar los registros anteriores de la tabla
        elementos = self.tabla_vehiculos.get_children()

        for elemento in elementos:
            self.tabla_vehiculos.delete(elemento)

        # Obtener los vehículos desde el servicio
        vehiculos = self.servicio.listar_vehiculos()

        # Mostrar cada vehículo en la tabla
        for vehiculo in vehiculos:
            self.tabla_vehiculos.insert(
                "",
                tk.END,
                values=(
                    vehiculo.patente,
                    vehiculo.responsable,
                    vehiculo.contacto
                )
            )


    def cerrar_aplicacion(self):
        self.database.cerrar()
        self.ventana.destroy()


def main():
    ventana = tk.Tk()
    aplicacion = AplicacionEstacionamiento(ventana)
    ventana.protocol("WM_DELETE_WINDOW", aplicacion.cerrar_aplicacion)
    ventana.mainloop()


if __name__ == "__main__":
    main()