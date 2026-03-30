from django.urls import path,include
from . views import index
urlpatterns = [
    path('/',index)

]
    # path('/hello',include('index'))
# path('/routing part',which view you want to open frontend file )