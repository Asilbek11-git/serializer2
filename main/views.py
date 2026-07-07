from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import get_object_or_404
from .models import Book
from .serializers import BookSerializer


class BookListAPIView(APIView):
    def get(self,request,pk=None):
        book = Book.objects.all()
        serializer=BookSerializer(book,many=True)

        return Response({
            "succes":True,
            "messej": "kitoblar royxati",
            "data":serializer.data,
        })



        available = request.query_params.get("available")
        if available:
            if available.lower() == "true":
                books = books.filter(available=True)
            elif available.lower() == "false":
                books = books.filter(available=False)


        search = request.query_params.get("search")
        if search:
            books = books.filter(
                title__icontains=search
            ) | Book.objects.filter(
                author__icontains=search
            )

        ordering = request.query_params.get("ordering")
        if ordering:
            books = books.order_by(ordering)


        paginator = PageNumberPagination()
        paginator.page_size = 5

        result_page = paginator.paginate_queryset(books, request)
        serializer = BookSerializer(result_page, many=True)

        return paginator.get_paginated_response(serializer.data)
        


    def post(self,request):
        serializer=BookSerializer(data=request.data)
        if  serializer.is_valid():
            serializer.save()
            return Response({
                "succes":True,
                "massej":"Kitob qoshildi",
                "data":serializer.data,
            })

        return Response({
            "succes":False,
            "messej":"Kitob qoshilmadi",
            "data":serializer.errors,
        })



class BookDetailAPIView(APIView):
    def get(self,request,pk=None): 
        if pk:
            try:
                book= Book.objects.get(id=pk)
            except Book.DoesNotExist:
                return Response({
                    "succes":False,
                    "message":"berilgan id ga kitob topilmadi",

                })

            serializer = BookSerializer(book)
            return Response({
                "success":True,
                "message":"book malumotlari",
                "data":serializer.data,
            })

    def patch(self,request,pk=None):
        book = get_object_or_404(Book,pk=pk)

        serializer=BookSerializer(book,
        data=request.data,
        patian=True,
        )

        if serializer.is_valid():
            serializer.save()
            return Response({
                "succes":True,
                "message":"Malumot yangilandi",
                "data":serializer.data,
            })

        return Response({
            "succes":False,
            "message":"malumot yngilashda hatolik",
            "data": serializer.errors,
        })


    def delete(self,request,pk=None):
        if pk:

            book = get_object_or_404(Book,pk=pk)
            book.delete()

            return Response({
                "success":True,
                "message":"Book ochirildi",

            })


        return Response({
            "messege":"id kiriting ochirish uchun",
        })
        
