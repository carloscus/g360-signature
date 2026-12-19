"""
Ejemplo de uso del componente g360-signature en Flet.

Ejecutar:
    python flet_example.py

Requisitos:
    pip install flet
"""

import flet as ft
from g360_flet.g360_signature import G360Signature, g360_footer, g360_own, g360_powered


def main(page: ft.Page):
    page.title = "g360-signature Flet Demo"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.padding = 40
    page.window.width = 600
    page.window.height = 700

    # -- Titulo --
    title = ft.Text(
        "g360-signature Flet",
        size=24,
        weight=ft.FontWeight.BOLD,
    )

    subtitle = ft.Text(
        "Widget de branding G360 para apps Flet",
        size=14,
        color=ft.Colors.with_opacity(0.6, ft.Colors.WHITE),
    )

    # -- Seccion: Modo own --
    section_own = _section(
        title='mode="own"',
        controls=[
            g360_own(),
            ft.Divider(height=8, color="transparent"),
            g360_own(version="1.0.0"),
        ],
    )

    # -- Seccion: Modo powered --
    section_powered = _section(
        title='mode="powered"',
        controls=[
            g360_powered(),
            ft.Divider(height=8, color="transparent"),
            g360_powered(version="3.1"),
            ft.Divider(height=8, color="transparent"),
            g360_powered(version="2.0.0"),
        ],
    )

    # -- Seccion: Grayscale --
    section_grayscale = _section(
        title="grayscale=true",
        controls=[
            G360Signature(mode="own", grayscale=True),
            ft.Divider(height=8, color="transparent"),
            G360Signature(mode="powered", grayscale=True, version="1.0"),
        ],
    )

    # -- Seccion: Opacidad personalizada --
    section_opacity = _section(
        title="opacity personalizada",
        controls=[
            G360Signature(mode="own", opacity=1.0),
            ft.Divider(height=8, color="transparent"),
            G360Signature(mode="powered", opacity=0.7, version="3.0"),
            ft.Divider(height=8, color="transparent"),
            G360Signature(mode="own", opacity=0.2),
        ],
    )

    # -- Seccion: Footer tipico --
    section_footer = _section(
        title="Uso como footer",
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text("Mi aplicacion", size=18, weight=ft.FontWeight.BOLD),
                        ft.Text("Contenido de la app aqui...", size=14),
                        ft.Divider(height=20, color="transparent"),
                        g360_footer(version="1.0"),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE),
                border_radius=8,
                padding=20,
            ),
        ],
    )

    # -- Ensamblar --
    page.add(
        ft.Column(
            controls=[
                title,
                subtitle,
                ft.Divider(height=20, color="transparent"),
                section_own,
                section_powered,
                section_grayscale,
                section_opacity,
                section_footer,
            ],
            spacing=0,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )
    )


def _section(title: str, controls: list) -> ft.Container:
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(title, size=13, color=ft.Colors.with_opacity(0.5, ft.Colors.WHITE)),
                ft.Divider(height=8, color="transparent"),
                *controls,
            ],
            spacing=0,
        ),
        margin=ft.margin.Margin(0, 0, 0, 24),
    )


if __name__ == "__main__":
    ft.run(main)
