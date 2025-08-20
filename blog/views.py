from django.shortcuts import render, HttpResponse
from .forms import Post_Form
from .models import Post
from datetime import date 

def create_post(request):
    post_form=Post_Form()
    if request.method=='POST':
        post_form=Post_Form(request.POST)
        if post_form.is_valid():
            post_form.save()
            title=post_form.cleaned_data['title']
            content=post_form.cleaned_data['content']
            created_at=post_form.cleaned_data['created_at']
            updated_at=post_form.cleaned_data['updated_at']
            is_published=post_form.cleaned_data['is_published']
            return HttpResponse(f'Информация о посте: {title}, {content}, {created_at}, {updated_at}, {is_published}')
    return render(request,'index.html', {'form':post_form})

def filters(request):
    post=Post.objects.all()

    all_post=post.values_list()

    public=post.filter(is_published=True)
    public_list=public.values_list()


    # sorted=post.order_by('created_at')
    # sorted_one=sorted[0:1].update(title='new_title')

    # sorted_one=sorted[0:1]
    # sorted_one_update=sorted_one.title='new_title'
    # sorted_one_update.save()
    
    delete_date=date(2023,1,1)
    delete2023=post.filter(created_at__lt=delete_date)
    delete2023.delete()

    django_icontains=post.filter(title__icontains='Django')
    django_icontains_list=django_icontains.values_list()
    
    sorted_last=post.order_by('-created_at')
    sorted_last_public=sorted_last.filter(is_published=True)
    sorted_last_three=sorted_last_public[0:3]
    sorted_last_three_list=sorted_last_three.values_list()

    form={'all_post':all_post,
          'public_list':public_list,
          'django_icontains_list':django_icontains_list,
          'sorted_last_three_list':sorted_last_three_list
    }
    return render(request, 'filters.html', {'form':form})