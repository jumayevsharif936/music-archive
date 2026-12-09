
from django import forms
from .models import Song, Album


class SongForm(forms.ModelForm):

    minutes = forms.IntegerField(
        label="Daqiqa",
        min_value=0,
        initial=None,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0',
            'min': '0'
        })
    )

    seconds = forms.IntegerField(
        label="Sekund",
        min_value=0,
        max_value=59,
        initial=None,
        required=False,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '0',
            'min': '0',
            'max': '59'
        })
    )

    class Meta:
        model = Song

        fields = [
            'title',
            'artist',
            'album',
            'genres',
            'image'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Qo‘shiq nomi'
            }),

            'artist': forms.Select(attrs={
                'class': 'form-select'
            }),

            'album': forms.Select(attrs={
                'class': 'form-select'
            }),

            'genres': forms.CheckboxSelectMultiple(),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance and self.instance.pk:
            self.fields['minutes'].initial = self.instance.duration // 60
            self.fields['seconds'].initial = self.instance.duration % 60

    def save(self, commit=True):
        song = super().save(commit=False)

        minutes = self.cleaned_data.get('minutes') or 0
        seconds = self.cleaned_data.get('seconds') or 0

        song.duration = minutes * 60 + seconds

        if commit:
            song.save()
            self.save_m2m()

        return song

