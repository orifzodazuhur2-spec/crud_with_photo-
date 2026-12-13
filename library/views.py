from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Genre


def book_list(request):
    books = Book.objects.all()

    return render(request, 'library/book_list.html', {'books': books})


def book_create(request):
    genres = Genre.objects.all()
    if request.method == 'POST':
        Book.objects.create(
            name=request.POST.get('name'),
            price=request.POST.get('price'),
            genre_id=request.POST.get('genre_id'),
            photo=request.FILES.get('photo'),
        )
        return redirect('book_list')

    return render(request, 'library/book_create.html', {'genres': genres})


def book_update(request, pk):
    genres = Genre.objects.all()
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        book.name = request.POST.get('name')
        book.price = request.POST.get('price')
        book.genre_id = request.POST.get('genre_id')
        if request.FILES.get('photo'):
            book.photo = request.FILES.get('photo')
        book.save()
        return redirect('book_list')

    return render(request, 'library/book_update.html', {'genres': genres, 'book': book})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return redirect('book_list')
