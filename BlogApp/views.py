from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *
from .serializers import *
# Create your views here.


@api_view(['GET','POST'])
def Author_list(request):

    if request.method=="GET":
        authors=AuthorModel.objects.all()
        serializers=AuthorSerializers(authors, many=True)
        return Response({
            'success':True,
            'message':"Data get successfully",
            'data':serializers.data
        })
    elif request.method=="POST":
        serializers=AuthorSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Created successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt create"
        })
    
@api_view(['GET','PUT','DELETE'])
def Author_update(request, id):
    try:
        authors_get=AuthorModel.objects.get(id=id)
    except AuthorModel.DoesNotExist:
        return Response({
            'success':False,
            'message':'Data Does not exist'
        })
    if request.method=="GET":
        serializers=AuthorSerializers(authors_get)
        return Response({
            'success':True,
            'message':"Data Get successfully",
            'data':serializers.data
            })
    
    elif request.method=="PUT":
        serializers=AuthorSerializers(data=request.data, instance=authors_get)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Update successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt Updated"
        })
    
    elif request.method=="DELETE":
        authors_get.delete()
        return Response({
            'success':True,
            'message':'Data Deleted succsesfully'
            })
    
#Category

@api_view(['GET','POST'])
def Category_list(request):

    if request.method=="GET":
        categories=CategoryModel.objects.all()
        serializers=CategorySerializers(categories, many=True)
        return Response({
            'success':True,
            'message':"Data get successfully",
            'data':serializers.data
        })
    elif request.method=="POST":
        serializers=CategorySerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Created successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt create"
        })
    
@api_view(['GET','PUT','DELETE'])
def Category_update(request, id):
    try:
        categories_get=CategoryModel.objects.get(id=id)
    except CategoryModel.DoesNotExist:
        return Response({
            'success':False,
            'message':'Data Does not exist'
        })
    if request.method=="GET":
        serializers=CategorySerializers(categories_get)
        return Response({
            'success':True,
            'message':"Data Get successfully",
            'data':serializers.data
            })
    
    elif request.method=="PUT":
        serializers=CategorySerializers(data=request.data, instance=categories_get)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Update successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt Updated"
        })
    
    elif request.method=="DELETE":
        categories_get.delete()
        return Response({
            'success':True,
            'message':'Data Deleted succsesfully'
            })
    
    
#PostModel

@api_view(['GET','POST'])
def Post_list(request):

    if request.method=="GET":
        posts=PostModel.objects.all()
        serializers=PostSerializers(posts, many=True)
        return Response({
            'success':True,
            'message':"Data get successfully",
            'data':serializers.data
        })
    elif request.method=="POST":
        serializers=PostSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Created successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt create"
        })
    
@api_view(['GET','PUT','DELETE'])
def Post_update(request, id):
    try:
        post_get=PostModel.objects.get(id=id)
    except PostModel.DoesNotExist:
        return Response({
            'success':False,
            'message':'Data Does not exist'
        })
    if request.method=="GET":
        serializers=PostSerializers(post_get)
        return Response({
            'success':True,
            'message':"Data Get successfully",
            'data':serializers.data
            })
    
    elif request.method=="PUT":
        serializers=PostSerializers(data=request.data, instance=post_get)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Update successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt Updated"
        })
    
    elif request.method=="DELETE":
        post_get.delete()
        return Response({
            'success':True,
            'message':'Data Deleted succsesfully'
            })
    
    

#comment

@api_view(['GET','POST'])
def Comment_list(request):

    if request.method=="GET":
        comments=CommentModel.objects.all()
        serializers=CommentSerializers(comments, many=True)
        return Response({
            'success':True,
            'message':"Data get successfully",
            'data':serializers.data
        })
    elif request.method=="POST":
        serializers=CommentSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Created successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt create"
        })
    
@api_view(['GET','PUT','DELETE'])
def Comment_update(request, id):
    try:
        comments_get=CommentModel.objects.get(id=id)
    except CommentModel.DoesNotExist:
        return Response({
            'success':False,
            'message':'Data Does not exist'
        })
    if request.method=="GET":
        serializers=CommentSerializers(comments_get)
        return Response({
            'success':True,
            'message':"Data Get successfully",
            'data':serializers.data
            })
    
    elif request.method=="PUT":
        serializers=CommentSerializers(data=request.data, instance=comments_get)
        if serializers.is_valid():
            serializers.save()
            return Response({
            'success':True,
            'message':"Data Update successfully",
            'data':serializers.data
            })
        return Response({
            'success':False,
            'message':"Data didnt Updated"
        })
    
    elif request.method=="DELETE":
        comments_get.delete()
        return Response({
            'success':True,
            'message':'Data Deleted succsesfully'
            })
