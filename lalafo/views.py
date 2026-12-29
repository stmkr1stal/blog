from django.http import HttpResponse
from django.utils.html import escape
from lalafo.models import Advertisement

# Create your views here.

def ads_list(r):
    ads = Advertisement.objects.all()
    text = '<h1>List of advertisements:</h1>'

    for i in ads:
        status = 'Sold' if i.is_sold else 'Available'
        text += f'<br>{escape(i.title)}: {i.price}: {i.created_at:%Y-%m-%d}: {status}<br>'

    return HttpResponse(text)


def active_ads(r):
    ads = Advertisement.objects.filter(is_sold=False)
    text = '<h1>Active advertisements:</h1>'

    for i in ads:
        text += f'<br>{escape(i.title)}: {i.price}<br>'

    return HttpResponse(text)
