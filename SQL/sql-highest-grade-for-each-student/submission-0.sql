-- Write your query below

with highest_exam_score as (
    Select
        student_id,
        max(score) as max_score
    From exam_results er
    group by er.student_id
)



Select
    er.student_id,
    min(er.exam_id) as exam_id,
    er.score
From exam_results er
join highest_exam_score hes on hes.student_id = er.student_id and er.score = hes.max_score
group by er.student_id, er.score
