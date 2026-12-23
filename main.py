import json
import urllib.parse
import urllib.request
import flet as ft


def post_telegram(token: str, chat_id: str, text: str) -> tuple[bool, str]:
    token = token.strip()
    chat_id = chat_id.strip()
    if not token or not chat_id:
        return False, "Token یا Chat ID نا معلوم ہے"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({"chat_id": chat_id, "text": text}).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = json.loads(resp.read().decode("utf-8", errors="ignore"))
            if body.get("ok"):
                return True, f"پیغام بھیج دیا گیا: {text}"
            return False, f"Telegram error: {body}"
    except Exception as exc:
        return False, f"Network error: {exc}"


def main(page: ft.Page):
    page.title = "WTS Free Controller"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 16

    token_field = ft.TextField(
        label="Telegram Bot Token",
        password=True,
        can_reveal_password=True,
    )

    chat_id_field = ft.TextField(label="Telegram Chat ID")
    lot_field = ft.TextField(label="LOT", value="0.01", width=120)
    budget_field = ft.TextField(label="BUDGET USD", value="100.75", width=140)
    max_trades_field = ft.TextField(label="MAX_TRADES", value="12", width=130)

    status_text = ft.Text("API key اور Secret key درج کریں", size=13)

    def send_cmd(cmd: str):
        ok, msg = post_telegram(
            token_field.value or "", chat_id_field.value or "", cmd
        )
        status_text.value = msg
        status_text.color = ft.colors.GREEN_400 if ok else ft.colors.RED_400
        page.update()

    page.add(
        ft.Text(
            "WTS Mobile Controller",
            size=22,
            weight=ft.FontWeight.BOLD,
        ),
        ft.Text(
            "نوٹ: MT5 فون میں ہوگا، آپ صرف ریموٹ کمانڈز اور اسپاٹس کنٹرول کر سکتے ہیں۔",
            size=12,
        ),
        token_field,
        chat_id_field,
        ft.Row(
            [
                lot_field,
                budget_field,
                max_trades_field,
            ],
            wrap=True,
        ),
        ft.ElevatedButton(
            "Apply Settings",
            on_click=lambda e: send_cmd(
                f"SET LOT={lot_field.value.strip()} BUDGET={budget_field.value.strip()} MAX_TRADES={max_trades_field.value.strip()}"
            ),
        ),
        ft.Divider(),
        status_text,
    )


if __name__ == "__main__":
    ft.app(target=main)
