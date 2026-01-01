import flet as ft

APP_TITLE = "الشهرة لتوصيل الإعلانات"
TARGET_URL = "https://sites.google.com/view/amr-app?usp=sharing"

def main(page: ft.Page):
    page.title = APP_TITLE
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.window_width = 360
    page.window_height = 800

    # WebView / WebView-like using WebView control (uses native webview on platforms that support it)
    web = ft.WebView(
        src=TARGET_URL,
        expand=True,
    )

    # Simple top bar with title and reload button
    top_row = ft.Row(
        controls=[
            ft.Text(APP_TITLE, size=18, weight=ft.FontWeight.BOLD),
            ft.Row(expand=True),  # spacer
            ft.IconButton(ft.icons.REFRESH, on_click=lambda e: web.reload()),
        ],
        alignment=ft.MainAxisAlignment.START,
    )

    page.add(
        ft.Column(
            controls=[top_row, web],
            expand=True,
        )
    )

if __name__ == "__main__":
    # For web/browser view use view=ft.AppView.WEB_BROWSER if desired, otherwise the default opens native window.
    ft.app(target=main, view=ft.AppView.WEB_BROWSER)
