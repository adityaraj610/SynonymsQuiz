
import flet as ft
import random

Wordmeanings = {
    "Intrepid": "fearless",
    "Dexterity": "Adroitness",
    "Surmount": "Overcome",
    "Abrogate": "Abolish",
    "Paradox": "Puzzle",
    "Covenant": "Contract",
    "Deference": "Respect",
    "Obnoxious": "Disgusting",
    "Proliferate": "Reproduce",
    "Colossal": "Enormous",
    "Inception": "Origin",
    "Grandeur": "Magnificence",
    "Tramp": "Wandered",
    "Consignee": "Nominee",
    "Infatuation": "Passion",
    "Beautiful": "Handsome",
    "Momentous": "Important",
    "Quiver": "Tremble",
    "Adulation": "Flattery",
    "Contemplation": "Meditation",
    "Diligent": "Industrious",
    "Censure": "Criticize",
    "Fatal": "Deadly",
    "Doleful": "Mournful",
    "Gruff": "Rough",
    "Fidelity": "Loyalty",
    "Infructuous": "fruitless",
    "Garnish": "Adorn",
    "Mentor": "Guide",
    "Superstitious": "Irrational",
    "Ravage": "Demolish",
    "Successive": "Consecutive",
    "Delineate": "Explain"
}

def main(page: ft.Page):
    page.title = "Synonyms Quiz"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    score = 0
    q_no = 0
    current = random.choice(list(Wordmeanings.items()))

    question_text = ft.Text("", size=28, weight=ft.FontWeight.BOLD)
    result_text = ft.Text("", size=20)
    score_text = ft.Text("Score: 0", size=18)
    answer_field = ft.TextField(label="Answer likho", width=300)

    def next_question():
        nonlocal current, q_no
        q_no += 1
        current = random.choice(list(Wordmeanings.items()))
        question_text.value = f"Q{q_no}. {current[0]} ka matlab?"
        answer_field.value = ""
        page.update()

    def check_answer(e):
        nonlocal score
        user = answer_field.value.strip().lower()
        if user == current[1].lower():
            score += 1
            result_text.value = "Sahi Jawab! 🎉"
            result_text.color = ft.Colors.GREEN
        else:
            result_text.value = f"Galat! Sahi jawab: {current[1]}"
            result_text.color = ft.Colors.RED
        score_text.value = f"Score: {score}"
        page.update()
        next_question()

    next_question()

    page.add(
        ft.Text("SYNONYMS QUIZ", size=32, weight=ft.FontWeight.BOLD),
        question_text,
        answer_field,
        ft.FilledButton(content=ft.Text("Submit"), on_click=check_answer),
        result_text,
        score_text,
    )

ft.run(main)
