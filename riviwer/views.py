from django.shortcuts import render

from .forms import CodeForm
from .analyzer import analyze_code


def home(request):

    results = None

    if request.method == 'POST':

        form = CodeForm(request.POST)

        if form.is_valid():

            code = form.cleaned_data['code']

            results = analyze_code(code)

    else:

        form = CodeForm()

    return render(
        request,
        'home.html',
        {
            'form': form,
            'results': results
        }
    )