from django import forms


class CodeForm(forms.Form):

    code = forms.CharField(
        widget=forms.Textarea(
            attrs={
                'rows': 20,
                'cols': 100,
                'placeholder': 'Paste Python code here...'
            }
        )
    )