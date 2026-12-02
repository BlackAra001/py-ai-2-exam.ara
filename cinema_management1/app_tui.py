from textual.app import App, ComposeResult
from textual.containers import Container
from textual.widgets import Header, Footer, Button, Static

class CinemaApp(App):
    """Кинотеатр на Textual."""
    
    # Настройки внешнего вида
    CSS = """
    Screen {
        align: center middle;
        background: #1e1e1e;
    }
    #menu {
        width: 60;
        height: auto;
        border: heavy cyan;
        padding: 1 2;
        background: #2d2d2d;
    }
    #title {
        text-align: center;
        color: white;
        text-style: bold;
        margin-bottom: 1;
    }
    Button {
        width: 100%;
        margin-bottom: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        with Container(id="menu"):
            yield Static("🎬 CINEMA MANAGEMENT SYSTEM 🎬", id="title")
            yield Button("1. Добавить фильм", id="btn_add", variant="primary")
            yield Button("2. Показать фильмы", id="btn_show", variant="success")
            yield Button("0. Выход", id="btn_exit", variant="error")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_exit":
            self.exit()
        elif event.button.id == "btn_add":
            self.notify("Функция добавления фильма!", title="Добавление", severity="information")
        elif event.button.id == "btn_show":
            self.notify("Список фильмов будет здесь.", title="Фильмы", severity="warning")

if __name__ == "__main__":
    app = CinemaApp()
    app.run()