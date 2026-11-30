import pytest
from model import Question


def test_create_question():
    question = Question(title='q1')
    assert question.id != None

def test_create_multiple_questions():
    question1 = Question(title='q1')
    question2 = Question(title='q2')
    assert question1.id != question2.id

def test_create_question_with_invalid_title():
    with pytest.raises(Exception):
        Question(title='')
    with pytest.raises(Exception):
        Question(title='a'*201)
    with pytest.raises(Exception):
        Question(title='a'*500)

def test_create_question_with_valid_points():
    question = Question(title='q1', points=1)
    assert question.points == 1
    question = Question(title='q1', points=100)
    assert question.points == 100

def test_create_choice():
    question = Question(title='q1')
    
    question.add_choice('a', False)

    choice = question.choices[0]
    assert len(question.choices) == 1
    assert choice.text == 'a'
    assert not choice.is_correct

def test_create_question_with_points_below_minimum_fails():
    with pytest.raises(Exception):
        Question(title='q1', points=0)

def test_create_question_with_points_above_maximum_fails():
    with pytest.raises(Exception):
        Question(title='q1', points=101)

def test_create_choice_with_empty_text_fails():
    question = Question(title='q1')
    with pytest.raises(Exception):
        question.add_choice('')

def test_create_choice_with_text_longer_than_100_characters_fails():
    question = Question(title='q1')
    with pytest.raises(Exception):
        question.add_choice('a'*101)

def test_choice_ids_are_sequential_starting_at_one():
    question = Question(title='q1')

    first = question.add_choice('a')
    second = question.add_choice('b')

    assert first.id == 1
    assert second.id == 2

def test_remove_choice_by_id_keeps_the_other_choices():
    question = Question(title='q1')
    first = question.add_choice('a')
    second = question.add_choice('b')

    question.remove_choice_by_id(first.id)

    assert question.choices == [second]

def test_remove_choice_with_invalid_id_fails():
    question = Question(title='q1')
    question.add_choice('a')
    with pytest.raises(Exception):
        question.remove_choice_by_id(99)

def test_set_correct_choices_marks_choice_as_correct():
    question = Question(title='q1')
    choice = question.add_choice('a', is_correct=False)

    question.set_correct_choices([choice.id])

    assert choice.is_correct

def test_correct_selected_choices_returns_only_correct_ids():
    question = Question(title='q1', max_selections=2)
    correct = question.add_choice('a', is_correct=True)
    wrong = question.add_choice('b', is_correct=False)

    result = question.correct_selected_choices([correct.id, wrong.id])

    assert result == [correct.id]

def test_select_more_choices_than_max_selections_fails():
    question = Question(title='q1', max_selections=1)
    first = question.add_choice('a', is_correct=True)
    second = question.add_choice('b', is_correct=True)
    with pytest.raises(Exception):
        question.correct_selected_choices([first.id, second.id])


@pytest.fixture
def question_with_choices():
    question = Question(title='q1', max_selections=2)
    question.add_choice('a', is_correct=True)
    question.add_choice('b', is_correct=False)
    question.add_choice('c', is_correct=True)
    return question

def test_correct_selected_choices_ignores_wrong_selection(question_with_choices):
    result = question_with_choices.correct_selected_choices([1, 2])
    assert result == [1]

def test_correct_selected_choices_returns_all_correct_selections(question_with_choices):
    result = question_with_choices.correct_selected_choices([1, 3])
    assert result == [1, 3]

def test_new_choice_id_follows_the_last_choice(question_with_choices):
    choice = question_with_choices.add_choice('d')
    assert choice.id == 4

def test_remove_all_choices_leaves_question_empty(question_with_choices):
    question_with_choices.remove_all_choices()
    assert question_with_choices.choices == []
