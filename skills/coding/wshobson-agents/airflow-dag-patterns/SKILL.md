---
name: airflow-dag-patterns
description: Build production Apache Airflow DAGs with best practices for operators, sensors, testing, and deployment. Use when creating data pipelines, orchestrating workflows, or scheduling batch jobs.
license: MIT
metadata:
  version: 1.0.0
  tags: coding, wshobson-agents, wshobson-agents
  tier: coding
  category: wshobson-agents
  origin: imported
  source_url: https://github.com/wshobson/agents/tree/a9ef5575c0232ded3cc5fcdce09bc4cef249d1b5/plugins/data-engineering/skills/airflow-dag-patterns
  source_license: MIT
  source_author: Seth Hobson
---

# Airflow Dag Patterns

> Discovered in wshobson/agents skill, imported from [wshobson/agents](https://github.com/wshobson/agents/tree/a9ef5575c0232ded3cc5fcdce09bc4cef249d1b5/plugins/data-engineering/skills/airflow-dag-patterns) (MIT, by Seth Hobson) and normalised for SkilLab.

## When to use

- Use when creating data pipelines, orchestrating workflows, or scheduling batch jobs.
- Not for: requests outside discovered in wshobson/agents. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **language**: Language, framework and version, if known.
- **code**: Relevant code, diff, error or stack trace.
- **repo_context**: Project layout, build tool, conventions.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Apache Airflow DAG Patterns

Production-ready patterns for Apache Airflow including DAG design, operators, sensors, testing, and deployment strategies.

#### When to Use This Skill

- Creating data pipeline orchestration with Airflow
- Designing DAG structures and dependencies
- Implementing custom operators and sensors
- Testing Airflow DAGs locally
- Setting up Airflow in production
- Debugging failed DAG runs

#### Core Concepts

##### 1. DAG Design Principles

| Principle       | Description                         |
| --------------- | ----------------------------------- |
| **Idempotent**  | Running twice produces same result  |
| **Atomic**      | Tasks succeed or fail completely    |
| **Incremental** | Process only new/changed data       |
| **Observable**  | Logs, metrics, alerts at every step |

##### 2. Task Dependencies

```python
# Linear
task1 >> task2 >> task3

# Fan-out
task1 >> [task2, task3, task4]

# Fan-in
[task1, task2, task3] >> task4

# Complex
task1 >> task2 >> task4
task1 >> task3 >> task4
```

#### Quick Start

```python
# dags/example_dag.py
from datetime import datetime, timedelta
from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.smtp.notifications.smtp import SmtpNotifier

default_args = {
    'owner': 'data-team',
    'depends_on_past': False,
    # Airflow 3 deprecates email/email_on_failure; use a notifier (SMTP, Slack, ...).
    # SmtpNotifier needs the SMTP provider, an SMTP connection (smtp_default) and a
    # sender (from_email here or in the connection extra)
    'on_failure_callback': SmtpNotifier(
        from_email='airflow@example.com', to='data-team@example.com'
    ),
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
    'retry_exponential_backoff': True,
    'max_retry_delay': timedelta(hours=1),
}

# Module level, so tests can import it (a function defined inside `with DAG` cannot be)
def extract_data(**context):
    ds = context.get('ds')  # None when an Airflow 3 run has no logical date
    # Extract logic here
    return {'records': 1000}

with DAG(
    dag_id='example_etl',
    default_args=default_args,
    description='Example ETL pipeline',
    schedule='0 6 * * *',  # Daily at 6 AM
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['etl', 'example'],
    max_active_runs=1,
) as dag:

    start = EmptyOperator(task_id='start')

    extract = PythonOperator(
        task_id='extract',
        python_callable=extract_data,
    )

    end = EmptyOperator(task_id='end')

    start >> extract >> end
```

#### Detailed patterns and worked examples

Detailed pattern documentation lives in `the upstream file details.md`. Read that file when the navigation tier above is insufficient.

#### Best Practices

##### Do's

- **Use TaskFlow API** - Cleaner code, automatic XCom
- **Set timeouts** - Prevent zombie tasks
- **Use `deferrable=True`** - For sensors, free up workers; needs a running triggerer (use `mode='reschedule'` when no triggerer runs or a sensor has no deferrable mode)
- **Test DAGs** - Unit tests and integration tests
- **Idempotent tasks** - Safe to retry

##### Don'ts

- **Don't use `depends_on_past=True`** - Creates bottlenecks
- **Don't hardcode dates** - Use `{{ ds }}` macros
- **Don't use global state** - Tasks should be stateless
- **Don't skip catchup blindly** - Understand implications
- **Don't put heavy logic in DAG file** - Import from modules

## Failure modes this skill guards against

- **untested-code**: Code is delivered without tests or a way to run it. Include tests or exact commands to verify, and say what was not run.
- **insecure-pattern**: The change introduces injection, hard-coded secrets, unsafe deserialisation or similar. Use parameterised queries, secret managers and safe defaults; flag any risk.
- **version-mismatch**: APIs from the wrong language or framework version are used. Confirm versions from the project files or ask before writing code.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Code: <the main deliverable, following the workflow above>
Assumptions: <anything inferred that the user should confirm>
Next options:
1. <refine or extend this result>
2. <a related follow-up task>
3. <hand off to a neighbouring SkilLab skill>
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Source and licence

Adapted from wshobson/agents, file plugins/data-engineering/skills/airflow-dag-patterns/SKILL.md, at commit a9ef5575c023. Licence: MIT. Copyright Seth Hobson. See LICENSE.txt or the repo's licenses/ folder.
