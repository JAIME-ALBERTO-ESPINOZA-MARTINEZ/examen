import flet as ft

def main(page: ft.Page):
    page.title = "Ficha de Registro"
    page.padding = 30

    titulo = ft.Text(
        value="Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
        color=ft.Colors.BLACK,
    )
    
    nombre_participante = ft.TextField(
        label="Nombre del Participante",
        hint_text="Ingresa tu nombre",
    )
    
    correo_electronico = ft.TextField(
        label="Correo Electronico",
        hint_text="Ingrese su correo",
        keyboard_type=ft.KeyboardType.EMAIL,
    )
    
    taller_de_interes = ft.Dropdown(
        label="taller_de_interes",
        options=[
            ft.dropdown.Option("python para principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas")
        ],
        value="",
    )
    modalidad_de_pago = ft.RadioGroup(
        content=ft.Row(
            controls=[
                ft.Radio(value="Pago completo", label="Pago completo"),
                ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
            ],
            spacing=20,
            visible=True
        ),
        value="Pago completp",
    )
    
    requerimientos = ft.Checkbox(
        label="Requiere computadora portatil?",
        value=False,
    )
    
    page.add(
        titulo,
        nombre_participante,
        correo_electronico,
        modalidad_de_pago,
        requerimientos,
        taller_de_interes,
    )
    

ft.app(target=main)