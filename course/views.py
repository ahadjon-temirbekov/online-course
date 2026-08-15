from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .forms import UserForm,CodForm

# USER CRUD
def users_list(request):
    users = User.objects.all()
    users_count = len(users)
    context = {
        'users': users,
        'users_count': users_count
    }
    return render(request,'users/users_list.html',context)

def users_detail(request,pk):
    user = get_object_or_404(User, id=pk)
    return render(request,'users/users_detail.html',{'user': user})

def users_create(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("users_list")
    else:
        form = UserForm()
    return render(request,"users/users_creste.html",{"form": form,'type': True})

def users_edit(request,pk):
    user = get_object_or_404(User, id=pk)
    if request.method == "POST":
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect("users_list")
    else:
        form = UserForm(instance=user)
    return render(request,'users/users_creste.html',{"form": form})

def users_delete(request,pk):
    user = get_object_or_404(User, id=pk)
    user.delete()
    return redirect("users_list")
