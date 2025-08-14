from django import forms
from .models import ToDo


class ToDoForm(forms.ModelForm):

    class Meta:
        model = ToDo
        fields = ['title', 'content']

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     for field in self.fields:
    #         self.fields[field].widget.attrs.update(
    #             {'class': 'bg-gray-200 border-green-500'})
