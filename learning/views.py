
from django.shortcuts import render, get_object_or_404
from .models import Module, Class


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
    problems = learning_class.problems.all()

    return render(request, 'learning/class_detail.html', {
        'learning_class': learning_class,
        'lessons': lessons,
        'problems': problems
    })
