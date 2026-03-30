import json
import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

# Токен бота (из переменных окружения Railway)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_PASSWORD = "000000"  # пароль для доступа (можно оставить или изменить)

async def handle_web_app_data(update: Update, context):
    if not update.effective_message or not update.effective_message.web_app_data:
        return
    
    try:
        data = json.loads(update.effective_message.web_app_data.data)
        
        if data.get('type') == 'admin_deposit':
            target_user_id = data.get('targetUserId')
            amount = data.get('amount')
            
            if not target_user_id or not amount:
                return
            
            # Отправляем уведомление пользователю
            try:
                await context.bot.send_message(
                    chat_id=target_user_id,
                    text=f"🎉 Ваш баланс пополнен на {amount}₽!\n\n💰 Новый баланс обновится при следующем входе."
                )
                print(f"✅ Пополнение {amount}₽ для {target_user_id} отправлено")
            except Exception as e:
                print(f"❌ Не удалось отправить пользователю {target_user_id}: {e}")
                
    except json.JSONDecodeError:
        pass

if __name__ == "__main__":
    if not BOT_TOKEN:
        print("❌ Ошибка: не задан BOT_TOKEN")
    else:
        app = Application.builder().token(BOT_TOKEN).build()
        app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, handle_web_app_data))
        print("🤖 Бот запущен и работает 24/7!")
        app.run_polling()
