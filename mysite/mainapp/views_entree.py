from django.contrib.auth.decorators import login_required

@login_required(login_url='/login')
def show(request):
    p = models.Entree.objects.all()
    return render(request=request,
        template_name='main/entree_show.html',
        context={'data': p})

@login_required(login_url='/login')
def create(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_create.html',
        context={'articles': articles})

@login_required(login_url='/login')
def store(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_store.html',
        context={'articles': articles})

@login_required(login_url='/login')
def store(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_store.html',
        context={'articles': articles})

@login_required(login_url='/login')
def edit(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_edit.html',
        context={'articles': articles})

@login_required(login_url='/login')
def update(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_update.html',
        context={'articles': articles})@login_required(login_url='/login')

@login_required(login_url='/login')
def delete(request):
    articles = models.Article.objects.all()
    return render(request=request,
        template_name='main/entree_delete.html',
        context={'articles': articles})@login_required(login_url='/login')



