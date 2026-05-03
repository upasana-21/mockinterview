from django.shortcuts import render, redirect
from .forms import CandidateForm
from .models import Candidate, Questions, Score
from .evaluator import calculate_score

# Create your views here.
def homepage(request):
    return render(request, 'homepage.html')




def register(request):
    form = CandidateForm(request.POST or None)

    if form.is_valid():
        candidate = form.save()

        return render(request, 'register.html', {
            'form': CandidateForm(),
            'success': True,
            'candidate_id': candidate.id
        })

    return render(request, 'register.html', {'form': form})

from django.shortcuts import render, redirect
from .models import Candidate, Questions, Score
from .evaluator import calculate_score   # ✅ AI import


def interview(request, candidate_id):
    # Get candidate
    candidate = Candidate.objects.get(id=candidate_id)

    # Get questions based on role
    questions = Questions.objects.filter(role=candidate.role)

    # Current question index
    q_index = candidate.current_question

    # If all questions are done → go to result
    if q_index >= len(questions):
        return redirect('result', candidate_id=candidate.id)

    # Get current question
    question = questions[q_index]

    # If user submits answer
    if request.method == 'POST':
        answer = request.POST.get('answer')

        # 🔥 AI SCORING
        score = calculate_score(answer, question.ideal_answer)

        # Save answer + score
        Score.objects.create(
            candidate=candidate,
            question=question,
            answer=answer,
            score=score
        )

        # Move to next question
        candidate.current_question += 1
        candidate.save()

        return redirect('interview', candidate_id=candidate.id)

    # Show question page
    return render(request, 'interview.html', {
        'question': question,
        'candidate': candidate
    })

from django.db.models import Sum

def result(request, candidate_id):
    scores = Score.objects.filter(candidate_id=candidate_id)

    obtained = scores.aggregate(Sum('score'))['score__sum'] or 0

    total_questions = scores.count()
    total = total_questions * 10  # assuming each question = 10

    percentage = (obtained / total) * 100 if total > 0 else 0

    if percentage >= 75:
        remark = "Excellent 🔥"
    elif percentage >= 50:
        remark = "Good 👍"
    elif percentage >= 30:
        remark = "Average 😐"
    else:
        remark = "Needs Improvement ❌"

    return render(request, 'result.html', {
        'scores': scores,
        'obtained': obtained,
        'total': total,
        'percentage': round(percentage, 2),
        'remark': remark
    })