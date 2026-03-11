import flet as ft
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime
import os
import random

# ---------------- BANCO DE PREGUNTAS / RECOMENDACIONES / MOTIVACIÓN ----------------

banco_preguntas = {
    "Bajo peso": [
        "¿Estás consumiendo suficientes calorías al día?",
        "¿Has tenido pérdida de apetito recientemente?",
        "¿Incluyes proteínas en la mayoría de tus comidas?"
    ],
    "Peso normal": [
        "¿Qué hábitos saludables estás manteniendo actualmente?",
        "¿Realizas actividad física al menos 3 veces por semana?",
        "¿Duermes al menos 7 a 8 horas diarias?"
    ],
    "Sobrepeso": [
        "¿Consumes alimentos altos en grasas con frecuencia?",
        "¿Cuántas veces a la semana haces ejercicio?",
        "¿Revisas el tamaño de tus porciones al comer?"
    ],
    "Obesidad": [
        "¿Has pensado iniciar un plan alimenticio saludable?",
        "¿Has intentado incluir caminatas diarias?",
        "¿Consumes bebidas azucaradas regularmente?"
    ]
}

frases_motivadoras = [
    "Cada día es una nueva oportunidad para mejorar tu bienestar.",
    "Tú puedes lograr el cambio que deseas.",
    "La constancia es más poderosa que la perfección.",
    "Tu salud es tu mejor inversión.",
    "Un pequeño paso hoy puede transformar tu vida mañana."
]


def main(page: ft.Page):
    page.title = "Calculadora de IMC"
    page.window_full_screen = True
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = "#f0f4f8"

    # ---------- FUNCIÓN DE CAMBIO DE TEMA ----------
    def actualizar_colores():
        if page.theme_mode == ft.ThemeMode.DARK:
            page.bgcolor = "#0f172a"
            titulo.color = "#93c5fd"
            informe_container.bgcolor = "#1e293b"
            informe_texto.color = "white"
            resultado_texto.color = "white"
            boton_tema.text = "☀️ Modo claro"
        else:
            page.bgcolor = "#f0f4f8"
            titulo.color = "#1e3a8a"
            informe_container.bgcolor = "#e0f2fe"
            informe_texto.color = "black"
            resultado_texto.color = "black"
            boton_tema.text = "🌙 Modo oscuro"
        page.update()

    # ---------- CAMPOS ----------
    nombre = ft.TextField(label="Nombre completo", width=350)
    edad = ft.TextField(label="Edad (años)", width=350)
    peso = ft.TextField(label="Peso (kg)", width=350)
    altura = ft.TextField(label="Altura (m)", width=350)

    # ---- ANIMADOS ----
    resultado_texto = ft.Text(
        "", size=16,
        opacity=0,
        animate_opacity=ft.Animation(500, "ease")
    )

    pregunta_texto = ft.Text(
        "", size=16,
        opacity=0,
        offset=ft.Offset(-0.3, 0),
        animate_opacity=ft.Animation(500, "ease"),
        animate_offset=ft.Animation(500, "ease")
    )

    respuesta_input = ft.TextField(
        label="Tu respuesta",
        width=600,
        multiline=True,
        visible=False
    )

    boton_enviar_respuesta = ft.ElevatedButton(
        text="Enviar respuesta",
        bgcolor="#0ea5e9",
        color="white",
        width=250,
        visible=False
    )

    recomendacion_final_texto = ft.Text(
        "", size=16, visible=False,
        opacity=0,
        scale=0.85,
        animate_opacity=ft.Animation(600, "ease"),
        animate_scale=ft.Animation(500, "ease")
    )

    frase_final_texto = ft.Text(
        "", size=16, visible=False,
        opacity=0,
        offset=ft.Offset(0, 0.3),
        animate_opacity=ft.Animation(650, "ease"),
        animate_offset=ft.Animation(450, "ease")
    )

    informe_texto = ft.Text("", size=14)
    informe_container = ft.Container(
        content=informe_texto, padding=20, bgcolor="#e0f2fe",
        border_radius=10, width=600
    )

    # ---------- VALIDACIONES ----------
    def validar_datos():
        try:
            e = int(edad.value)
            p = float(peso.value)
            a = float(altura.value)
            if e <= 0 or e > 120:
                raise ValueError()
            if p <= 0 or p > 500:
                raise ValueError()
            if a <= 0 or a > 3:
                raise ValueError()
            return True
        except:
            resultado_texto.value = "⚠️ Ingrese valores válidos en todos los campos."
            resultado_texto.opacity = 1
            page.update()
            return False

    # ---------- ENVIAR RESPUESTA ----------
    def enviar_respuesta(e):
        if respuesta_input.value.strip() == "":
            resultado_texto.value = "⚠️ Debes escribir una respuesta antes de continuar."
            resultado_texto.opacity = 1
            page.update()
            return

        # ANIMACIÓN RECOMENDACIÓN
        recomendacion_final_texto.visible = True
        recomendacion_final_texto.opacity = 0
        recomendacion_final_texto.scale = 0.85

        # ANIMACIÓN FRASE
        frase_final_texto.visible = True
        frase_final_texto.opacity = 0
        frase_final_texto.offset = ft.Offset(0, 0.3)

        page.update()

        # DISPARAR
        recomendacion_final_texto.opacity = 1
        recomendacion_final_texto.scale = 1

        frase_final_texto.opacity = 1
        frase_final_texto.offset = ft.Offset(0, 0)

        page.update()

    boton_enviar_respuesta.on_click = enviar_respuesta

    # ---------- CALCULAR IMC ----------
    def calcular(e):
        if not validar_datos():
            return

        p = float(peso.value)
        a = float(altura.value)
        imc = p / (a * a)

        if imc < 18.5:
            categoria = "Bajo peso"
            recomendacion = "Consume más proteínas y carbohidratos complejos."
        elif imc < 24.9:
            categoria = "Peso normal"
            recomendacion = "Excelente, mantén una alimentación balanceada."
        elif imc < 29.9:
            categoria = "Sobrepeso"
            recomendacion = "Reduce grasas y azúcares, aumenta actividad física."
        else:
            categoria = "Obesidad"
            recomendacion = "Consulta a un nutricionista y sigue un plan adecuado."

        pregunta = random.choice(banco_preguntas[categoria])
        motivacion = random.choice(frases_motivadoras)

        # ANIMAR RESULTADO
        resultado_texto.opacity = 0
        resultado_texto.value = f"Tu IMC es: {imc:.2f} → {categoria}"

        # ANIMAR PREGUNTA
        pregunta_texto.opacity = 0
        pregunta_texto.offset = ft.Offset(-0.3, 0)
        pregunta_texto.value = f"❓ Pregunta:\n{pregunta}"

        respuesta_input.visible = True
        boton_enviar_respuesta.visible = True

        recomendacion_final_texto.value = f"💡 Recomendación:\n{recomendacion}"
        recomendacion_final_texto.visible = False

        frase_final_texto.value = f"✨ Frase motivadora:\n{motivacion}"
        frase_final_texto.visible = False

        informe_texto.value = (
            f"📋 Informe de {nombre.value}\n"
            f"Edad: {edad.value} años\n"
            f"Peso: {peso.value} kg\n"
            f"Altura: {altura.value} m\n"
            f"IMC: {imc:.2f} → {categoria}\n\n"
            f"Recomendación: {recomendacion}\n"
            f"Pregunta: {pregunta}\n"
            f"Frase: {motivacion}"
        )

        page.update()

        # DISPARAR ANIMACIONES
        resultado_texto.opacity = 1
        pregunta_texto.opacity = 1
        pregunta_texto.offset = ft.Offset(0, 0)
        page.update()

    # ---------- LIMPIAR ----------
    def limpiar(e):
        nombre.value = ""
        edad.value = ""
        peso.value = ""
        altura.value = ""
        resultado_texto.value = ""
        resultado_texto.opacity = 0
        pregunta_texto.value = ""
        pregunta_texto.opacity = 0
        respuesta_input.value = ""
        respuesta_input.visible = False
        boton_enviar_respuesta.visible = False
        recomendacion_final_texto.visible = False
        frase_final_texto.visible = False
        informe_texto.value = ""
        page.update()

    # ---------- EXPORTAR PDF ----------
    def exportar_pdf(e):
        if informe_texto.value == "":
            resultado_texto.value = "⚠️ Primero calcule su IMC antes de exportar."
            resultado_texto.opacity = 1
            page.update()
            return

        fecha = datetime.datetime.now().strftime("%d-%m-%Y_%H-%M-%S")
        nombre_pdf = f"informe_imc_{fecha}.pdf"

        c = canvas.Canvas(nombre_pdf, pagesize=letter)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(200, 750, "Informe de IMC")
        c.setFont("Helvetica", 12)

        y = 710
        for line in informe_texto.value.split("\n"):
            c.drawString(80, y, line)
            y -= 20

        if respuesta_input.value.strip() != "":
            c.drawString(80, y, "Respuesta del usuario:")
            y -= 20
            for line in respuesta_input.value.split("\n"):
                c.drawString(100, y, line)
                y -= 20

        c.save()
        os.startfile(nombre_pdf)

        resultado_texto.value = f"✅ Informe exportado como: {nombre_pdf}"
        resultado_texto.opacity = 1
        page.update()

    # ----------- CAMBIAR TEMA -----------
    def cambiar_tema(e):
        page.theme_mode = (
            ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        )
        actualizar_colores()

    boton_tema = ft.TextButton(
        text="🌙 Modo oscuro",
        on_click=cambiar_tema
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

    titulo = ft.Text(
        "Calculadora de Índice de Masa Corporal (IMC)",
        size=35,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    # ---------- INTERFAZ ----------
    page.add(
        ft.Stack(
            [
                ft.Column(
                    [
                        ft.Row([titulo, boton_tema], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Divider(),
                        ft.Column([nombre, edad, peso, altura], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
                        ft.Container(botones, padding=20),
                        resultado_texto,
                        pregunta_texto,
                        respuesta_input,
                        boton_enviar_respuesta,
                        recomendacion_final_texto,
                        frase_final_texto,
                        informe_container,
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    expand=True
                )
            ]
        )
    )

    actualizar_colores()


ft.app(target=main)
