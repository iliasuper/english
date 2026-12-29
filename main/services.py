import random
from .models import Word, Text, Irregunlar

def get_random_world():
    ids = list(Word.objects.values_list('id', flat=True))
    return Word.objects.get(id=random.choice(ids)) if ids else None
def check_answer(world_id, user_answer):
    if not world_id:
        return None
    old_word = Word.objects.filter(id=world_id).first()
    if not old_word or not old_word.eng_world:
        return None
    clean_user = user_answer.strip().lower()
    clean_correct = old_word.eng_world.strip().lower()
    
    if clean_user==clean_correct:
        return {
            'correct': True,
            'message': f'Верно! {old_word.eng_world} {old_word.trunscrip or ""} — {old_word.rus_world}'
        }
    return {
        'correct': False,
        'message': f'Ошибка. Вы написали: «{clean_user}». Правильно: {old_word.eng_world} {old_word.trunscrip or ""} ({old_word.rus_world})'
    }


def get_rundom_text():
    ids = list(Text.objects.values_list('id', flat=True))
    return Text.objects.get(id=random.choice(ids)) if ids else None
def check_answer_text(text_id, use_answer):
    if not text_id:
        return None
    old_text=Text.objects.filter(id=text_id).first()
    if not old_text or not old_text.eng_word.lower():
        return None
    clean_use=use_answer.rstrip('.!?').strip().lower()
    clean_cur=old_text.eng_word.rstrip('.!?').strip().lower()
    if clean_use == clean_cur:
        return {
            'correct': True,
            'message': f'Верно! {old_text.eng_word} {old_text.trunscrip} {old_text.rus_word}'
        }
    return {
        'correct': False,
        'message': f'Эх ошибся, попробуй еще раз. Написал вот так <<{clean_use}>>. Правильно вот так {old_text.eng_word} {old_text.trunscrip or ""} {old_text.rus_word}'
    }
    
def get_rundom_irregunlar():
    ids = list(Irregunlar.objects.values_list('id', flat=True))
    return Irregunlar.objects.get(id=random.choice(ids)) if ids else None
def check_answer_irregunlar(irregunlar_id, uesr_answer1, uesr_answer2, uesr_answer3):
    if not irregunlar_id:
        return None
    old_irregunlar = Irregunlar.objects.filter(id=irregunlar_id).first()
    if not old_irregunlar or not (old_irregunlar.infinitive and old_irregunlar.past_simple and old_irregunlar.past_participle):
        return None
    clean_1 = (uesr_answer1 or '').strip().lower()
    clean_2 = (uesr_answer2 or '').strip().lower()
    clean_3 = (uesr_answer3 or '').strip().lower()
    right_1 = old_irregunlar.infinitive.strip().lower()
    right_2 = old_irregunlar.past_simple.strip().lower()
    right_3 = old_irregunlar.past_participle.strip().lower()
    if clean_1 == right_1 and clean_2 == right_2 and clean_3 == right_3:
        return {
            'correct': True,
            'message': 'Отлично! Все три формы верны.'
        }
    else:
        return {
            'correct': False,
            'message': (
                f'Эх ошибся, попробуй еще раз. '
                f'Написал вот так <<<{clean_1} - {clean_2} - {clean_3}>>>. '
                f'Правильно вот так {old_irregunlar.infinitive} - {old_irregunlar.past_simple} - {old_irregunlar.past_participle}'
            )
        }