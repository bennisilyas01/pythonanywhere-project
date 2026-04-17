from django.shortcuts import render

# Create your views here.

def home(request):
	return render(request=request,
	              template_name='home.html',
	              )

def contact(request):
	return render(request=request,
	              template_name='contact.html',
	              )

def about(request):
	return render(request=request,
	              template_name='about.html',
	              )


