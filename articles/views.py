from django.http import HttpResponse
from django.utils.html import escape
from .models import Articles

# Create your views here.

def articles_list(request):
    articles = Articles.objects.filter(title='article')
    text = '<h1>List of articles:</h1>'

    for i in articles:
        text += f'<br>{escape(i.title)}: {escape(i.text[:5])}: {i.created_at:%Y-%m-%d}<br>'

    return HttpResponse(text)