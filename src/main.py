import telebot
import telebot.types
import config
import app_db_dollar
import threading
import app_api_dollar
import time
import app_api_dollar

bot = telebot.TeleBot(config.TOKEN)

print('start')

dollar_h=0.0
dollar_l=0.0
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,text='Hello choose option')

@bot.message_handler(commands=['add'])
def add(message):
    markup=telebot.types.ReplyKeyboardMarkup()
    btn1=telebot.types.KeyboardButton(text="بالاتر")
    btn2=telebot.types.KeyboardButton(text='پایین تر')
    markup.add(btn1,btn2)
    bot.send_message(message.chat.id,text='یکی را انتخاب کنید',reply_markup=markup)


@bot.message_handler(func=lambda message:True)
def show_message(message):
    if message.text=='بالاتر':
        markup=telebot.types.ReplyKeyboardRemove()
        msg=bot.send_message(message.chat.id,'نرخ را وارد کنید ریال',reply_markup=markup)
        bot.register_next_step_handler(msg,high)

    elif message.text=='پایین تر':
        markup=telebot.types.ReplyKeyboardRemove()
        msg=bot.send_message(message.chat.id,'نرخ را وارد کنید ریال',reply_markup=markup)
        bot.register_next_step_handler(msg,low)

def high(message):
    global dollar_h
    dollar_h=message.text
    c=app_db_dollar.add_h(str(message.chat.id),dollar_h,high='high')
    if c==1:
        bot.send_message(message.chat.id,'نرخ وارد شد ')

def low(message):
    global dollar_l
    dollar_l=message.text
    c=app_db_dollar.add_l(str(message.chat.id),dollar_l,high='low')
    if c==1:
        bot.send_message(message.chat.id,'نرخ وارد شد ')


def check():
    while True:
        dollar=app_api_dollar.get()
        users=app_db_dollar.check(dollar)
        if len(users)>0:
            for i in users:
                
                bot.send_message(chat_id=i.user_id,text=f'قیمت {i.rate} به {i.hl} خود رسید')
                app_db_dollar.delete(i.user_id,i.rate,i.hl)
        time.sleep(60)


if __name__=='__main__':
    threading.Thread(target=check).start()
    bot.infinity_polling()
