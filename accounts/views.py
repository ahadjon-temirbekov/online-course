from django.shortcuts import render,redirect
from accounts.forms import SendTelegramMessage
import requests

def send_telegram_message(request):
    if request.method == "POST":
        form = SendTelegramMessage(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            phone = form.cleaned_data['phone']
            message = form.cleaned_data['message']
            token = form.cleaned_data['token']
            chat_id = form.cleaned_data['chat_id']

            method = "sendMessage"
            url = f"https://api.telegram.org/bot{token}/{method}"
            text = (f"{name}'s message\n"
                    f"{email}\n"
                    f"{phone}\n\n"
                    f"{message}\n")
            data = {
                "chat_id": chat_id,
                "text": text,
            }
            response = requests.post(url, data=data)
            print(response.text)
            return redirect("success")
    else:
        form = SendTelegramMessage()

    return render(request,"telegram/send_telegram_message.html",{"form":form})

def success(request):
    return render(request,"telegram/success.html")
