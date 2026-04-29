class Marks:
    def __init__(self, s1, s2, s3):
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3

    def calculate(self):
        total = self.s1 + self.s2 + self.s3
        percentage = total / 3

        if percentage >= 90:
            grade = 'A'
        elif percentage >= 75:
            grade = 'B'
        elif percentage >= 60:
            grade = 'C'
        else:
            grade = 'D'

        return total, percentage, grade