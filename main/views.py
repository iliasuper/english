from django.shortcuts import render
from .models import Word, Text, Gram, Irregunlar
from .services import get_random_world, check_answer, get_rundom_text, check_answer_text, check_answer_irregunlar, get_rundom_irregunlar
from django.views.generic import DetailView

# Create your views here.
date = {
    'index': 'Главная страница',
    'about': 'Словарик',
    'world_sim': 'Тренажёр слов',
    'text_sim': 'Тренажёр текстов',
    'gram': 'Грамматика',
    'gram-irregunlar': 'Таблица не првилных глаглов'
}

def index(request):
    return render(request, 'main/index.html', {'title': date['index']})
def about(request):
    words = Word.objects.all()
    text = Text.objects.all()
    return render(request, 'main/about.html', {'title': date['about'], 'words': words, 'text': text})
def world_sim(request):
    result = None
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '')
        world_id = request.session.get('current_world_id')
        result = check_answer(world_id, user_answer)
    new_word = get_random_world()
    if new_word:
        request.session['current_world_id'] = new_word.id
    return render(request, 'main/world_sim.html', {
        'title': date['world_sim'],
        'word': new_word,
        'result': result,
        })
def text_sim(request):
    result = None
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '')
        text_id = request.session.get('current_text_id')
        result = check_answer_text(text_id, user_answer)
    new_text = get_rundom_text()
    if new_text:
        request.session['current_text_id'] = new_text.id
    return render(request, 'main/text_sim.html', {
        'title': date['text_sim'],
        'text': new_text,
        'result': result,
        })
def gram_irregunlar(request):
    irregunlar = Irregunlar.objects.all()
    return render(request, 'main/gram-irregunlar.html', {'irregunlar': irregunlar})

def irregunlar(request):
    resoult = None
    if request.method == 'POST':
        uesr_answer1 = request.POST.get('answer1', '')
        uesr_answer2 = request.POST.get('answer2', '')
        uesr_answer3 = request.POST.get('answer3', '')
        irregunlar_id = request.session.get('curret_irregunlar_id')
        resoult = check_answer_irregunlar(irregunlar_id, uesr_answer1, uesr_answer2, uesr_answer3)
    next_irregunlar = get_rundom_irregunlar()
    if next_irregunlar:
        request.session['curret_irregunlar_id'] = next_irregunlar.id
        return render (request, 'main/gram_irregular_t.html', {
            'irregunlar_id': next_irregunlar,
            'resoult': resoult,
        })
        

def gram(request):
    gram = Gram.objects.order_by('-date')
    return render(request, 'main/gram.html', {'title': date['gram'], 'gram':gram })

class GramDeletViews(DetailView):
    model = Gram
    template_name = 'main/gram_detail.html'
    context_object_name = 'article'
    