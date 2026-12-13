import pandas as pd

# Sample Courses table
courses = pd.DataFrame({
    'student': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'],
    'class': ['Math', 'English', 'Math', 'Biology',
              'Math', 'Computer', 'Math', 'Math', 'Math']
})

def find_classes(courses: pd.DataFrame) -> pd.DataFrame:

    result = courses.groupby('class')['student'].count().reset_index()

    result = result[result['student'] >= 5]

    return result[['class']]

# Function call
output = find_classes(courses)

print(output)