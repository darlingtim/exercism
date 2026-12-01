"""Functions for organizing and calculating student exam scores."""


def round_scores(student_scores):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """

    return [round(score) for score in student_scores ]


def count_failed_students(student_scores):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    #count = 0
    #for score in student_scores:
     #   if score <= 40:
      #      count += 1
       # else:
        #    continue
    #return count

    #return sum(1 for score in student_scores if score <=40)
    return sum(score <= 40 for score in student_scores)


def above_threshold(student_scores, threshold):
    """Determine how many of the provided student scores were 'the best' based on the provided threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """

    return [score for score in student_scores if score >= threshold]


def letter_grades(highest):
    """Create a list of grade thresholds based on the provided highest grade.

    Parameters:
        highest (int): The value of the highest exam score.

    Returns:
        list[int]: Lower threshold scores for each D-A letter grade interval.

        For example, where the highest score is 100, and failing is <= 40,
        The result would be [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """

    FAILING_SCORE_THRESHOLD = 40
    NUMBER_OF_LETTER_GRADES = 4
    grade_interval = (highest - FAILING_SCORE_THRESHOLD) // NUMBER_OF_LETTER_GRADES
    grade_threshold_list = [round(41 + (grade_interval * i)) for i in range(4)]
    return grade_threshold_list


def student_ranking(student_scores, student_names):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """
    student_rank = []
    for i in range(len(student_names)):
        student_rank.append(f"{i + 1}. {student_names[i]}: {student_scores[i]}")

    return student_rank
        
        


def perfect_score(student_info):
    """Create a list that contains the name and grade of the first student to make a perfect score on the exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is found.
    """
    
    for student in student_info:
        student_score = student[1]
        if student_score == 100:
            return student
        
    return []
