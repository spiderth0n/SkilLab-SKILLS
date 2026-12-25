---
name: spark-optimization
description: Optimize Apache Spark jobs with partitioning, caching, shuffle optimization, and memory tuning. Use when improving Spark performance, debugging slow jobs, or scaling data processing pipelines.
license: MIT
metadata:
  version: 1.0.0
  tags: handy, wshobson-agents, wshobson-agents
  tier: handy
  category: wshobson-agents
  origin: imported
  source_url: https://github.com/wshobson/agents/tree/a9ef5575c0232ded3cc5fcdce09bc4cef249d1b5/plugins/data-engineering/skills/spark-optimization
  source_license: MIT
  source_author: Seth Hobson
---

# Spark Optimization

> Discovered in wshobson/agents skill, imported from [wshobson/agents](https://github.com/wshobson/agents/tree/a9ef5575c0232ded3cc5fcdce09bc4cef249d1b5/plugins/data-engineering/skills/spark-optimization) (MIT, by Seth Hobson) and normalised for SkilLab.

## When to use

- Use when improving Spark performance, debugging slow jobs, or scaling data processing pipelines.
- Not for: requests outside discovered in wshobson/agents. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **audience**: Who the result is for.
- **tone**: Desired tone or style.

## How to work

1. Restate the goal in one line. If a required input is missing, ask one targeted question first.
2. Apply the expert guidance below to the user's material.
3. Keep facts grounded in what the user gave you, and list assumptions separately.
4. Return the result in the shape shown under Example output.
5. Close with two or three next options the user can pick from.

## Expert guidance

### Apache Spark Optimization

Production patterns for optimizing Apache Spark jobs including partitioning strategies, memory management, shuffle optimization, and performance tuning.

#### When to Use This Skill

- Optimizing slow Spark jobs
- Tuning memory and executor configuration
- Implementing efficient partitioning strategies
- Debugging Spark performance issues
- Scaling Spark pipelines for large datasets
- Reducing shuffle and data skew

#### Core Concepts

##### 1. Spark Execution Model

```
Driver Program
    ↓
Job (triggered by action)
    ↓
Stages (separated by shuffles)
    ↓
Tasks (one per partition)
```

##### 2. Key Performance Factors

| Factor            | Impact                | Solution                      |
| ----------------- | --------------------- | ----------------------------- |
| **Shuffle**       | Network I/O, disk I/O | Minimize wide transformations |
| **Data Skew**     | Uneven task duration  | Salting, broadcast joins      |
| **Serialization** | CPU overhead          | DataFrame/SQL: columnar formats, avoid Python UDFs; Kryo only helps RDD code |
| **Memory**        | GC pressure, spills   | Tune executor memory          |
| **Partitions**    | Parallelism           | Right-size partitions         |

##### 3. Spark 4 Behavior to Plan For

- **ANSI mode is on by default** (`spark.sql.ansi.enabled=true` since 4.0): invalid casts, integer overflow and division by zero raise errors instead of returning NULL. Use `try_cast`, `try_divide`, `try_add` where bad input is expected, rather than disabling ANSI globally.
- **Python function cost order**: built-in functions < pandas UDFs / Arrow-optimized Python UDFs (`@udf(useArrow=True)`) < plain row-at-a-time Python UDFs. Reach for a UDF only when no built-in exists.
- **Spark Connect** clients have the DataFrame/SQL API only: no `sparkContext`, RDD API or `_jsc`. Code that must run under Connect should stay on DataFrame APIs and read metrics from the Spark UI or REST API.

#### Quick Start

```python
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# Create optimized Spark session
# AQE (adaptive.enabled, coalescePartitions, skewJoin) is on by default since Spark 3.2,
# so it needs no config. KryoSerializer only affects RDD/shuffle of JVM objects,
# not DataFrame/SQL (Tungsten binary format), so it is left out here.
spark = (SparkSession.builder
    .appName("OptimizedJob")
    .config("spark.sql.shuffle.partitions", "200")  # starting point; AQE coalesces it
    .getOrCreate())

# Read with optimized settings
df = (spark.read
    .format("parquet")
    .option("mergeSchema", "false")
    .load("s3://bucket/data/"))

# Efficient transformations
result = (df
    .filter(F.col("date") >= "2024-01-01")
    .select("id", "amount", "category")
    .groupBy("category")
    .agg(F.sum("amount").alias("total")))

result.write.mode("overwrite").parquet("s3://bucket/output/")
```

#### Detailed patterns and worked examples

Detailed pattern documentation lives in `the upstream file details.md`. Read that file when the navigation tier above is insufficient.

#### Best Practices

##### Do's

- **Keep AQE on** - Default since Spark 3.2; check nobody disabled it
- **Use Parquet/Delta** - Columnar formats with compression
- **Broadcast small tables** - Avoid shuffle for small joins
- **Monitor Spark UI** - Check for skew, spills, GC
- **Right-size task partitions** - ~128MB - 256MB of data per in-memory (task) partition; output file size and Parquet row-group size are separate knobs

##### Don'ts

- **Don't collect large data** - Keep data distributed
- **Don't use UDFs unnecessarily** - Use built-in functions
- **Don't over-cache** - Memory is limited
- **Don't ignore data skew** - It dominates job time
- **Don't use `.count()` for existence** - Use `.take(1)` or `.isEmpty()`

## Failure modes this skill guards against

- **wrong-voice**: The tone, audience or format does not match what the user asked for. Confirm audience and tone, and mirror any sample the user provided.
- **off-scope-use**: The skill is applied to a request outside its scope. Say the request is out of scope and suggest a better-suited skill or a plain answer.
- **missing-context**: Work starts without a key input, so the result rests on guesses. Ask one targeted question, or state the assumption clearly before proceeding.
- **ungrounded-claims**: Facts, figures, quotes or citations are stated that are not in the input or verifiable. Ground every claim in the input or mark it as an assumption to verify.

## Example output

The response follows this shape:

~~~text
Summary: <one or two speech-ready sentences that answer the request>
Result: <the main deliverable, following the workflow above>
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

Adapted from wshobson/agents, file plugins/data-engineering/skills/spark-optimization/SKILL.md, at commit a9ef5575c023. Licence: MIT. Copyright Seth Hobson. See LICENSE.txt or the repo's licenses/ folder.
