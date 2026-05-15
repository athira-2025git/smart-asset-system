from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import (
    AssetSerializer,
    InventorySerializer,
    AssignmentSerializer,
    RepairSerializer
)
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import (
    Asset,
    InventoryItem,
    Assignment,
    RepairTicket
)

from .forms import (
    AssetForm,
    InventoryForm,
    AssignmentForm,
    RepairForm
)


# Dashboard
@login_required
def dashboard(request):
    total_assets = Asset.objects.count()

    context = {
        'total_assets': total_assets,
    }

    return render(request, 'dashboard.html', context)


# Asset List
@login_required
def asset_list(request):

    query = request.GET.get('q')

    assets = Asset.objects.all()

    if query:
        assets = assets.filter(name__icontains=query)

    return render(request, 'asset_list.html', {
        'assets': assets
    })


# Add Asset
@login_required
def asset_create(request):
    form = AssetForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('asset_list')

    return render(request, 'asset_form.html', {'form': form})


# Update Asset
@login_required
def asset_update(request, id):
    asset = get_object_or_404(Asset, id=id)

    form = AssetForm(request.POST or None, instance=asset)

    if form.is_valid():
        form.save()
        return redirect('asset_list')

    return render(request, 'asset_form.html', {'form': form})


# Delete Asset
@login_required
def asset_delete(request, id):
    asset = get_object_or_404(Asset, id=id)

    if request.method == 'POST':
        asset.delete()
        return redirect('asset_list')

    return render(request, 'asset_delete.html', {'asset': asset})
# Inventory List
@login_required
def inventory_list(request):

    items = InventoryItem.objects.all()

    return render(request, 'inventory_list.html', {
        'items': items
    })


# Add Inventory
@login_required
def inventory_create(request):

    form = InventoryForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('inventory_list')

    return render(request, 'inventory_form.html', {
        'form': form
    })
# Assignment List
@login_required
def assignment_list(request):

    assignments = Assignment.objects.all()

    return render(request, 'assignment_list.html', {
        'assignments': assignments
    })


# Add Assignment
@login_required
def assignment_create(request):

    form = AssignmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('assignment_list')

    return render(request, 'assignment_form.html', {
        'form': form
    })
# Repair List
@login_required
def repair_list(request):

    repairs = RepairTicket.objects.all()

    return render(request, 'repair_list.html', {
        'repairs': repairs
    })


# Add Repair Ticket
@login_required
def repair_create(request):

    form = RepairForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('repair_list')

    return render(request, 'repair_form.html', {
        'form': form
    })
# -------------------------
# API VIEWS
# -------------------------

@api_view(['GET'])
def asset_api(request):

    assets = Asset.objects.all()

    serializer = AssetSerializer(
        assets,
        many=True
    )

    return Response(serializer.data)


@api_view(['GET'])
def inventory_api(request):

    items = InventoryItem.objects.all()

    serializer = InventorySerializer(
        items,
        many=True
    )

    return Response(serializer.data)


@api_view(['GET'])
def assignment_api(request):

    assignments = Assignment.objects.all()

    serializer = AssignmentSerializer(
        assignments,
        many=True
    )

    return Response(serializer.data)


@api_view(['GET'])
def repair_api(request):

    repairs = RepairTicket.objects.all()

    serializer = RepairSerializer(
        repairs,
        many=True
    )

    return Response(serializer.data)