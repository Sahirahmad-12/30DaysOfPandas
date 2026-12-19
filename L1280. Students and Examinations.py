
import pandas as pd

students = pd.DataFrame({
    'student_id': [1, 2, 13, 6],
    'student_name': ['Alice', 'Bob', 'John', 'Alex']
})

subjects = pd.DataFrame({
    'subject_name': ['Math', 'Physics', 'Programming']
})

examinations = pd.DataFrame({
    'student_id': [1, 1, 1, 2, 1, 1, 13, 13, 13, 2, 1],
    'subject_name': [
        'Math', 'Physics', 'Programming',
        'Programming', 'Physics', 'Math',
        'Math', 'Programming', 'Physics',
        'Math', 'Math'
    ]
})

def students_and_examinations(students, subjects, examinations):

    df = students.merge(subjects, how='cross')

    count = examinations.groupby(
        ['student_id', 'subject_name']
    ).size().reset_index(name='attended_exams')

    df = df.merge(
        count,
        on=['student_id', 'subject_name'],
        how='left'
    )

    df['attended_exams'] = df['attended_exams'].fillna(0).astype(int)

    df = df.sort_values(
        ['student_id', 'subject_name']
    )

    return df

result = students_and_examinations(
    students, subjects, examinations
)

print(result.to_string(index=False))