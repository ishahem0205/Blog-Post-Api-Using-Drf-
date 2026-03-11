from django.urls import path
from .views import *
urlpatterns = [
    path('Author', Author_list),
    path('Author/<int:id>', Author_update),


    path('Category', Category_list),
    path('Category/<int:id>', Category_update),

    path('Post', Post_list),
    path('Post/<int:id>', Post_update),

    path('Comment', Comment_list),
    path('Comment/<int:id>', Comment_update),
]
