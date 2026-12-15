# Lab 04 Exercise 1: Above the Class Average
def count_above_average (marks):
    count = 0
    if len(marks) == 0:
        return 0
    average = sum(marks) / len(marks)
    for item in marks: 
        if item > average:
            count += 1

    return count