from app.bot_api import send_message
from app.services.crypto_service import get_price_usd
from app.storage.alert_repo import add_alert, get_by_chat, delete_alert

def handle_message(message):
    chat_id = message["chat"]["id"]
    text = message.get("text", "").strip()
    message_id = message.get("message_id")

    if not text:
        send_message(chat_id, "Я принимаю только текстовые сообщения.", reply_to_message_id=message_id)
        return
    
    parts = text.split()
    command = parts[0].lower()

    if command == "/start":
        send_message(chat_id,
            "Привет! Я крипто-бот.\n"
            "Команды:\n"
            "Узнать цену криптовалюты:  /price BTC\n"
            "Добавить уведомление на достижение цены:  /addalert BTC 70000\n"
            "Посмотреть список активных уведомлений:  /alertslist\n"
            "Удалить уведомление:  /deletealert 1",
            reply_to_message_id=message_id
        )
        return

    if command == "/price":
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

    if command == "/addalert":
        if len(parts) != 3:
            send_message(chat_id, "Формат: /addalert BTC 70000", reply_to_message_id=message_id)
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
        send_message(chat_id, f'Уведомление #{alert["id"]} создано: цена на {symbol.upper()} станет больше чем {target}', reply_to_message_id=message_id)
        return

    if command == "/alertslist":
        alerts = get_by_chat(chat_id)
        if not alerts:
            send_message(chat_id, "Активных уведомлений нет.", reply_to_message_id=message_id)
            return
        lines = ["Ваши уведомления:"]
        for a in alerts:
            lines.append(f'Уведомление #{a["id"]}: цена на {a["symbol"]} станет больше чем {a["target_price"]}')
        send_message(chat_id, "\n".join(lines), reply_to_message_id=message_id)
        return

    if command == "/deletealert":    
        if len(parts) != 2:
            send_message(chat_id, "Формат: /deletealert 1", reply_to_message_id=message_id)
            return
        try:
            alert_id = int(parts[1])
        except ValueError:
            send_message(chat_id, "ID должен быть числом.", reply_to_message_id=message_id)
            return
        removed = delete_alert(alert_id, chat_id)
        send_message(chat_id, "Удалено." if removed else "Уведомление не найдено.", reply_to_message_id=message_id)
        return

    send_message(chat_id, "Не понял команду. Напиши /start.", reply_to_message_id=message_id)