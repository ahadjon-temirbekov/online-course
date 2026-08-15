from django import forms

class SendTelegramMessage(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    phone = forms.IntegerField()
    message = forms.CharField(widget=forms.Textarea)
    token = forms.CharField(max_length=300)
    chat_id = forms.IntegerField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        input_class = (
            "w-full px-4 py-2 rounded-md "
            "bg-white/10 border border-white/20 "
            "outline-none focus:border-yellow-500"
        )

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": input_class,
            })
