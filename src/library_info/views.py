from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views.decorators.http import require_GET, require_http_methods


@require_http_methods(['GET', 'HEAD', 'OPTIONS'])
def about(request):
    if request.method == 'OPTIONS':
        return HttpResponse(
            render_to_string(
                'library_info/about.wadl.xml',
                {'base_url': request.build_absolute_uri('/')},
            ),
            content_type='application/vnd.sun.wadl+xml',
        )
    if not request.accepts('text/html'):
        response = HttpResponse(status=406)
        del response['Content-Type']
        return response
    if request.method == 'HEAD':
        body = render_to_string('library_info/legacy_about.html')
        response = HttpResponse(content_type='text/html')
        response['Content-Length'] = str(len(body.encode(response.charset)))
        return response
    return HttpResponse(
        render_to_string('library_info/legacy_about.html'),
        content_type='text/html',
    )


@require_GET
def about_page(request):
    return render(request, 'library_info/about.html')
