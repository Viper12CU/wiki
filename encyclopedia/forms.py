from django import forms


class SearchForm(forms.Form):
    q = forms.CharField(
        label="Search Encyclopedia",
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'search',
            'placeholder': 'Search Encyclopedia'
        })
    )


class NewEntryForm(forms.Form):
    title = forms.CharField(
        label="Page Title",
        max_length=200,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter page title'
        })
    )
    content = forms.CharField(
        label="Page Content (Markdown)",
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Markdown content',
            'rows': 10
        })
    )


class EditEntryForm(forms.Form):
    content = forms.CharField(
        label="Page Content (Markdown)",
        required=True,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter Markdown content',
            'rows': 10
        })
    )
