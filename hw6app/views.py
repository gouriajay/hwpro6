from django.shortcuts import render
from .models import Contact

def customer(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        phone = request.POST.get("phone")

    
        Contact.objects.create(
            full_name=fullname,
            email=email,
            phone=phone
        )

    
        return render(request, "thank_you.html", {"name": fullname})

    return render(request, "contact.html")
