
import pandas as pd

def find_patients(patients: pd.DataFrame) -> pd.DataFrame:

    return patients[
        patients['conditions'].str.contains(
            r'(^|\s)DIAB1',
            regex=True,
            na=False
        )
    ][['patient_id', 'patient_name', 'conditions']]


# Test the function

patients = pd.DataFrame({
    'patient_id': [1, 2, 3, 4, 5],
    'patient_name': ['Daniel', 'Alice', 'Bob', 'George', 'Alain'],
    'conditions': [
        'YFEV COUGH',
        '',
        'DIAB100 MYOP',
        'ACNE DIAB100',
        'DIAB201'
    ]
})

result = find_patients(patients)

print(result)
