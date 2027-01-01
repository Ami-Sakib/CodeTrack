
from urllib.parse import urlparse, parse_qs
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Module, Class
from .forms import ClassForm


def get_youtube_embed_url(url):

    if not url:
        return ''

    parsed_url = urlparse(url)
    host = parsed_url.netloc.lower().replace('www.', '')

    video_id = ''

    if host in ['youtube.com', 'm.youtube.com', 'youtube-nocookie.com']:

        if parsed_url.path == '/watch':
            video_id = parse_qs(parsed_url.query).get('v', [''])[0]

        elif parsed_url.path.startswith('/shorts/'):
            video_id = parsed_url.path.split('/shorts/')[1].split('/')[0]

        elif parsed_url.path.startswith('/embed/'):
            return url

    elif host == 'youtu.be':
        video_id = parsed_url.path.strip('/').split('/')[0]

    if video_id:
        return f'https://www.youtube.com/embed/{video_id}'

    return url


def module_list(request):

    modules = Module.objects.all()

    return render(request, 'learning/module_list.html', {
        'modules': modules
    })


def class_list(request, module_id):

    module = get_object_or_404(Module, id=module_id)

    classes = Class.objects.filter(module=module)

    return render(request, 'learning/class_list.html', {
        'module': module,
        'classes': classes
    })


def class_detail(request, class_id):

    learning_class = get_object_or_404(Class, id=class_id)

    lessons = learning_class.lessons.all()

    discussed_problems = learning_class.problems.filter(
        problem_type='DISCUSSED'
    )

    more_practice_problems = learning_class.problems.filter(
        problem_type='MORE_PRACTICE'
    )

    video_url = get_youtube_embed_url(learning_class.video_url)

    return render(request, 'learning/class_detail.html', {
        'learning_class': learning_class,
        'lessons': lessons,
        'discussed_problems': discussed_problems,
        'more_practice_problems': more_practice_problems,
        'video_url': video_url,
    })


@login_required
def instructor_my_classes(request):

    if request.user.role != 'INSTRUCTOR':
        return redirect('dashboard_home')

    classes = Class.objects.filter(
        instructor=request.user
    ).select_related('module')

    return render(request, 'learning/instructor_my_classes.html', {
        'classes': classes
    })


@login_required
def instructor_create_class(request):

    if request.user.role != 'INSTRUCTOR':
        return redirect('dashboard_home')

    if request.method == 'POST':
        form = ClassForm(request.POST)

        if form.is_valid():
            learning_class = form.save(commit=False)
            learning_class.instructor = request.user
            learning_class.save()

            return redirect('instructor_my_classes')

    else:
        form = ClassForm()

    return render(request, 'learning/instructor_create_class.html', {
        'form': form
    })
