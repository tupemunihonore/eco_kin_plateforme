from django import forms
from .models import Signalement

class SignalementForm(forms.ModelForm):
    class Meta:
        model = Signalement
        # On demande uniquement les champs dont on a besoin.
        # Le statut sera automatique ("SIGNALE") et l'utilisateur facultatif pour l'instant.
        fields = ['titre', 'type_incident', 'description', 'image', 'latitude', 'longitude']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Caniveau bouché Avenue de la Libération'}),
            'type_incident': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Décrivez la situation en quelques mots...'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            # On masque ces champs car le GPS de l'appareil les remplira tout seul !
            'latitude': forms.HiddenInput(),
            'longitude': forms.HiddenInput(),
        }