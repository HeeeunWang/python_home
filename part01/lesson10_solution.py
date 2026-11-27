str_scores = ["30", "60", "98", "-1", "73", "101", "63", "abc"]
# str_scores = []
int_scores = list()
error_scores = list()

if str_scores:
    for str_score in str_scores:
        try:
            score = int(str_score)
            if score >= 0 and score <= 100:
                int_scores.append(score)
            else:
                error_scores.append(score)
        except:
            error_scores.append(str_score)
    if int_scores:
        print([score for score in int_scores if score >=60 ])
    if error_scores:
        print(error_scores)
else:
    print("빈 목록입니다.")

