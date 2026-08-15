from django.contrib.auth.models import User
from django import forms

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update(
                {
                    'class': 'w-full px-4 py-2 rounded-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 mt-1'
                }
            )

class CodForm(forms.Form):
    cod = forms.CharField(
        max_length=6,
        min_length=6,
        label="Tastiqlash kodi"
    )
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        self.fields['cod'].widget.attrs.update({
            'class': "w-full px-4 py-2 rounded-md border border-gray-300",
            "placeholder": "123456"
        })
