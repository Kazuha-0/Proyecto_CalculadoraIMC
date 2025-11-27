import flet as ft
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime
import os
import sys

def main(page: ft.Page):
    page.title = "Calculadora de IMC"
    page.window_full_screen = True  # Pantalla completa desde el inicio
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#f0f4f8"

    # ---------- COLORES Y ACTUALIZACIÓN DE TEMA ----------
    def actualizar_colores():
        """Actualiza los colores dependiendo del tema actual."""
        if page.theme_mode == ft.ThemeMode.DARK:
            page.bgcolor = "#0f172a"
            texto_color.value = "white"
            titulo.color = "#93c5fd"
            informe_container.bgcolor = "#1e293b"  # Fondo más oscuro
            informe_texto.color = "white"
            resultado_texto.color = "white"
            boton_tema.text = "☀️ Modo claro"
        else:
            page.bgcolor = "#f0f4f8"
            texto_color.value = "black"
            titulo.color = "#1e3a8a"
            informe_container.bgcolor = "#e0f2fe"
            informe_texto.color = "black"
            resultado_texto.color = "black"
            boton_tema.text = "🌙 Modo oscuro"
        page.update()

    texto_color = ft.Text("black")  # marcador de color actual

    # ---------- CAMPOS ----------
    nombre = ft.TextField(label="Nombre completo", width=350)
    edad = ft.TextField(label="Edad (años)", width=350)
    peso = ft.TextField(label="Peso (kg)", width=350)
    altura = ft.TextField(label="Altura (m)", width=350)

    resultado_texto = ft.Text("", size=16)
    informe_texto = ft.Text("", size=14)

    # Contenedor del informe (modificable con el tema)
    informe_container = ft.Container(
        content=informe_texto,
        padding=20,
        bgcolor="#e0f2fe",
        border_radius=10,
        width=600
    )

    # ---------- VALIDACIONES ----------
    def validar_datos():
        try:
            e = int(edad.value)
            p = float(peso.value)
            a = float(altura.value)
            if e <= 0 or e > 120:
                raise ValueError("Edad fuera de rango")
            if p <= 0 or p > 500:
                raise ValueError("Peso fuera de rango")
            if a <= 0 or a > 3:
                raise ValueError("Altura fuera de rango")
            return True
        except ValueError:
            resultado_texto.value = "⚠️ Ingrese valores válidos en todos los campos."
            page.update()
            return False

    # ---------- FUNCIONES PRINCIPALES ----------
    def calcular(e):
        if not validar_datos():
            return

        p = float(peso.value)
        a = float(altura.value)
        imc = p / (a * a)
        resultado_texto.value = f"Tu IMC es: {imc:.2f}"

        if imc < 18.5:
            categoria = "Bajo peso"
            recomendacion = "Come más proteínas, carbohidratos complejos y realiza chequeos médicos."
        elif imc < 24.9:
            categoria = "Peso normal"
            recomendacion = "¡Excelente! Mantén una alimentación balanceada y haz ejercicio regular."
        elif imc < 29.9:
            categoria = "Sobrepeso"
            recomendacion = "Reduce el consumo de azúcares y grasas. Incrementa la actividad física."
        else:
            categoria = "Obesidad"
            recomendacion = "Consulta con un nutricionista y sigue un plan alimenticio adecuado."

        informe_texto.value = (
            f"📋 Informe de {nombre.value}\n"
            f"Edad: {edad.value} años\n"
            f"Peso: {peso.value} kg\n"
            f"Altura: {altura.value} m\n"
            f"IMC: {imc:.2f} → {categoria}\n\n"
            f"💡 Recomendación:\n{recomendacion}"
        )
        page.update()

    def limpiar(e):
        nombre.value = ""
        edad.value = ""
        peso.value = ""
        altura.value = ""
        resultado_texto.value = ""
        informe_texto.value = ""
        page.update()

    def exportar_pdf(e):
        if informe_texto.value == "":
            resultado_texto.value = "⚠️ Primero calcule su IMC antes de exportar."
            page.update()
            return

        fecha = datetime.datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
        nombre_pdf = f"informe_imc_{fecha}.pdf"
        c = canvas.Canvas(nombre_pdf, pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(200, 750, "Informe de IMC")
        c.setFont("Helvetica", 12)
        text = informe_texto.value.split("\n")
        y = 710
        for line in text:
            c.drawString(80, y, line)
            y -= 20
        c.save()
        resultado_texto.value = f"✅ Informe exportado como: {nombre_pdf}"
        os.startfile(nombre_pdf)  # Abre el PDF automáticamente (solo en Windows)
        page.update()

    def salir(e):
        """Cierra completamente el programa."""
        page.window_destroy()  # Cierra la ventana Flet
        sys.exit(0)  # Termina el programa

    # ---------- CAMBIAR TEMA ----------
    def cambiar_tema(e):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        actualizar_colores()

    boton_tema = ft.TextButton(
        text="🌙 Modo oscuro",
        on_click=cambiar_tema,
        style=ft.ButtonStyle(color={"": "#2563eb"})
    )

    # ---------- BOTONES ----------
    botones = ft.Column(
        [
            ft.ElevatedButton("Calcular IMC", on_click=calcular, bgcolor="#2563eb", color="white", width=250),
            ft.ElevatedButton("Limpiar", on_click=limpiar, bgcolor="#f59e0b", color="white", width=250),
            ft.ElevatedButton("Exportar PDF", on_click=exportar_pdf, bgcolor="#16a34a", color="white", width=250),
           
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=15
    )

    # ---------- TÍTULO ----------
    titulo = ft.Text(
        "Calculadora de Índice de Masa Corporal (IMC)",
        size=35,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    # ---------- DISEÑO ----------
    page.add(
        ft.Stack(
            [
                ft.Column(
                    [
                        ft.Row(
                            [titulo, boton_tema],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        ft.Divider(),
                        ft.Column(
                            [nombre, edad, peso, altura],
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=10,
                        ),
                        ft.Container(botones, padding=20),
                        resultado_texto,
                        informe_container,
                    ],
                    alignment=ft.MainAxisAlignment.START,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    expand=True,
                    scroll=ft.ScrollMode.AUTO,
                )
            ]
        )
    )

    actualizar_colores()

ft.app(target=main)
