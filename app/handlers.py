from app.bot_api import send_message
from app.services.crypto_service import get_price_usd
from app.storage.alert_repo import add_alert, get_by_chat, delete_alert

def handle_message(message):
    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()
    message_id = message.get("message_id")

    if text.startswith("/start"):
        send_message(chat_id,
            "Привет! Я крипто-бот.\n"
            "Команды:\n"
            "/price BTC\n"
            "/add BTC 70000\n"
            "/alerts\n"
            "/cancel 1",
            reply_to_message_id=message_id
        )
        return

    if text.startswith("/price"):
        parts = text.split()
        if len(parts) != 2:
            send_message(chat_id, "Формат: /price BTC", reply_to_message_id=message_id)
            return
        price = get_price_usd(parts[1])
        if not price:
            send_message(chat_id, "Не знаю такую монету.", reply_to_message_id=message_id)
            return
        change = price["change_24h"]
        change_text = f"{change:.2f}%" if change is not None else "n/a"
        send_message(chat_id, f'{price["symbol"]}: ${price["usd"]:.4f}\n24h: {change_text}', reply_to_message_id=message_id)
        return

    if text.startswith("/add"):
        parts = text.split()
        if len(parts) != 3:
            send_message(chat_id, "Формат: /add BTC 70000", reply_to_message_id=message_id)
            return
        symbol, target = parts[1], parts[2]
        try:
            target = float(target)
        except ValueError:
            send_message(chat_id, "Цена должна быть числом.", reply_to_message_id=message_id)
            return
        if not get_price_usd(symbol):
            send_message(chat_id, "Не знаю такую монету.", reply_to_message_id=message_id)
            return
        alert = add_alert(chat_id, symbol, target)
        send_message(chat_id, f'Алерт #{alert["id"]} создан: {symbol.upper()} >= {target}', reply_to_message_id=message_id)
        return

    if text.startswith("/alerts"):
        alerts = get_by_chat(chat_id)
        if not alerts:
            send_message(chat_id, "Активных алертов нет.", reply_to_message_id=message_id)
            return
        lines = ["Ваши алерты:"]
        for a in alerts:
            lines.append(f'#{a["id"]}: {a["symbol"]} >= {a["target_price"]}')
        send_message(chat_id, "\n".join(lines), reply_to_message_id=message_id)
        return

    if text.startswith("/cancel"):
        parts = text.split()
        if len(parts) != 2:
            send_message(chat_id, "Формат: /cancel 1", reply_to_message_id=message_id)
            return
        try:
            alert_id = int(parts[1])
        except ValueError:
            send_message(chat_id, "ID должен быть числом.", reply_to_message_id=message_id)
            return
        removed = delete_alert(alert_id, chat_id)
        send_message(chat_id, "Удалено." if removed else "Алерт не найден.", reply_to_message_id=message_id)
        return

    send_message(chat_id, "Не понял команду. Напиши /start.", reply_to_message_id=message_id)