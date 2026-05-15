from django import forms

from .models import (
    Asset,
    InventoryItem,
    Assignment,
    RepairTicket
)


class AssetForm(forms.ModelForm):
    class Meta:
        model = Asset
        fields = '__all__'


class InventoryForm(forms.ModelForm):
    class Meta:
        model = InventoryItem
        fields = '__all__'


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = '__all__'


class RepairForm(forms.ModelForm):
    class Meta:
        model = RepairTicket
        fields = '__all__'