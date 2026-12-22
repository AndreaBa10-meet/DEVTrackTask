
import flet as ft

def main(page: ft.Page):

    ft.Text("Jerusalem Vibes", size=40, weight=ft.FontWeight.BOLD)
    ft.Text("Discover Jerusalem", size=32, weight=ft.FontWeight.BOLD)
    ft.Text(
        "Jerusalem is a city unlike any other, where history, "
        "culture, and everyday life come together. Explore its "
        "beautiful streets, traditional markets, ancient landmarks, "
        "and unforgettable experiences!",
        size=16,
        width=400,
        text_align=ft.TextAlign.CENTER
    )

    first_name = ft.TextField(label="First Name", width=300)
    last_name = ft.TextField(label="Last Name", width=300)
    error_text = ft.Text(value="", color=ft.Colors.RED, size=14)

    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def combine_names(e):
        if first_name.value and last_name.value:
            full_name = f"{first_name.value} {last_name.value}"

            page.clean()
            page.add(
                ft.Text(
                    f"Welcome to Jerusalem, {full_name}!",
                    size=38,
                    weight=ft.FontWeight.BOLD,
                    color="#3C8B62"
                )
            )

            side_container = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            "The Old City of Jerusalem",
                            size=32,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Divider(),
                        ft.Image(
                            src="jerusalem.webp",
                            width=350,
                            height=200,
                            border_radius=15,
                            fit=ft.BoxFit.COVER
                        ),
                        ft.Text(
                            "Jerusalem's old city is unlike any other, where it is a melting pot of history.\n"
                            "It is divided into four quarters:\n"
                            " - The Jewish quarter\n"
                            " - The Christian quarter\n"
                            " - The Muslim quarter\n"
                            " - The Armenian quarter\n\n"
                            "Beautiful streets, traditional markets, ancient landmarks, "
                            "and unforgettable experiences!",
                            size=16,
                            width=400,
                            text_align=ft.TextAlign.CENTER
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=20,
                ),
                padding=30,
                bgcolor="#E8E8E8E5",
                border_radius=20,
                width=450,
            )

            page.add(side_container)
            if first_name.value.lower() == "olive":
                page.bgcolor = "#1B3A2B"
                side_container.bgcolor = "#E8E8E8"
            page.update()


        else:
            error_text.value = "Please enter both first and last name."
            page.update()
    
    def celebrate(e):
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text("🎉 You're ready to explore Jerusalem! 🏛️✨")
            )
        )


    page.update()

    combine_button = ft.Button(
        "Explore Jerusalem",
        on_click=combine_names,
        on_long_press = celebrate,
        style=ft.ButtonStyle(
            bgcolor="#3C8B62",
            color="white"
        )
    )

    Main_container = ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    "Jerusalem Vibes",
                    size=40,
                    weight=ft.FontWeight.BOLD,
                    color="#3C8B62"
                ),
                ft.Text(
                    "Discover Jerusalem",
                    size=32,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Divider(),
                ft.Text(
                    "Jerusalem is a city unlike any other, where history, "
                    "culture, and everyday life come together. Explore its "
                    "beautiful streets, traditional markets, ancient landmarks, "
                    "and unforgettable experiences!",
                    size=16,
                    width=400,
                    text_align=ft.TextAlign.CENTER
                ),
                first_name,
                last_name,
                combine_button,
                error_text,
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        ),
        padding=30,
        bgcolor="#E8E8E8E5",
        border_radius=20,
        width=450,
    )

    page.add(Main_container)


ft.run(main, assets_dir="assets")