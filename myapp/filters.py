

def books_filters(queryset, params):
    search = params.get('search')
    author = params.get('author')
    genre = params.get('genre')
    if search:
        queryset = queryset.filter(title__icontains=search)

    if author:
        queryset = queryset.filter(author__icontains=author)

    if genre:
        queryset = queryset.filter(genre__icontains=genre)

    return queryset

    