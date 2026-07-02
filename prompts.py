def zero_shot_prompt(user_question):
    return f"""
You are an expert MySQL developer.

Generate only the MySQL query.

Database Schema:

employees(
    emp_id,
    name,
    department,
    salary
)

Question:
{user_question}
"""


def one_shot_prompt(user_question):
    return f"""
You are an expert MySQL developer.

Example:

Question:
Show all employees.

SQL:
SELECT * FROM employees;

Database Schema:

employees(
    emp_id,
    name,
    department,
    salary
)

Now answer the following.

Question:
{user_question}
"""


def few_shot_prompt(user_question):
    return f"""
You are an expert MySQL developer.

Example 1

Question:
Show all employees.

SQL:
SELECT * FROM employees;

Example 2

Question:
Show employees with salary greater than 50000.

SQL:
SELECT * FROM employees
WHERE salary > 50000;

Example 3

Question:
Count all employees.

SQL:
SELECT COUNT(*) FROM employees;

Database Schema:

employees(
    emp_id,
    name,
    department,
    salary
)

Now generate only the SQL query.

Question:
{user_question}
"""


def create_prompt(prompt_type, user_question):
    if prompt_type == "Zero Shot":
        return zero_shot_prompt(user_question)

    elif prompt_type == "One Shot":
        return one_shot_prompt(user_question)

    elif prompt_type == "Few Shot":
        return few_shot_prompt(user_question)

    else:
        return few_shot_prompt(user_question)