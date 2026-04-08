from django.shortcuts import get_object_or_404, redirect, render
from .models import Cliente, Pais
from django.contrib import messages

# Create your views here.
#this is the view for the client list, it will show all the clients in a table
def client_table(request):
    clientes = Cliente.objects.all()
    paises = Pais.objects.all()
    return render(request, 'client_table.html', {'clientes': clientes, 'paises': paises})

#this is the view for the client form, it will show a form to create a new client
def clientModal(request, id=None):
    if id:
        cliente=get_object_or_404(Cliente, id=id)
    else:
        cliente=None
    
    pais=Pais.objects.all()

    if(request.method=='POST'):
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        idPais = request.POST['idPais']
        #UPDATE
        if cliente:
            cliente.nombre = name
            cliente.email = email
            cliente.telefono = phone
            cliente.idPais_id = idPais
            cliente.save()
            messages.success(request, 'Cliente actualizado exitosamente')
        else:#CREATE
            Cliente.objects.create(
                nombre=name,
                email=email,
                telefono=phone,
                idPais_id=idPais)
            messages.success(request, 'Cliente creado exitosamente')
        return redirect('client_table')


    return render(request,'clientModal.html',{
        'cliente': cliente, 'paises': Pais.objects.all()
    })

def client_delete(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('client_table')
    return render(request, 'client_confirm_delete.html', {'cliente': cliente})
