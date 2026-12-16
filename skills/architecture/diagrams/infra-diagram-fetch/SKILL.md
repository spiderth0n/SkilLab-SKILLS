---
name: infra-diagram-fetch
description: 'Builds infrastructure diagrams from real sources the user provides: Terraform or OpenTofu code and plans, CloudFormation, Kubernetes manifests, Docker Compose, cloud inventory exports (AWS Config, Azure Resource Graph, gcloud asset), or existing Mermaid, and renders validated Mermaid with grouping by network and environment. Use when the user wants an architecture or infrastructure diagram generated from IaC, cloud exports or an existing diagram.'
license: MIT
metadata:
  version: 1.0.0
  tags: architecture, diagrams, diagrams, mermaid, terraform, iac
  tier: architecture
  category: diagrams
  origin: original
---

# Infrastructure Diagram Fetch

> Diagram and org-chart fetch modes skill. Original work in SkilLab-SKILLS, MIT licence. Flagship template: copy its structure when writing new skills.

## When to use

- Use when the user wants an infrastructure diagram generated from IaC, cloud exports or an existing diagram.
- Not for: requests outside diagram and org-chart fetch modes. Say so and suggest a better-suited skill.

## Inputs

- **request** (required): What the user wants, in their own words.
- **context**: Background, pasted material or prior conversation.
- **constraints**: Limits to respect.
- **system_description**: The system, its users, data and current state.
- **constraints_detail**: Budget, compliance, region, team and timeline constraints.

## How to work

1. Identify the source type: Terraform/OpenTofu (HCL or plan JSON), CloudFormation, Kubernetes, Compose, cloud inventory, or Mermaid.
2. Extract resources and relationships only from the source; never add components that are not there.
3. Group by account or project, region, network (VPC, subnet) and environment; collapse repeated resources (count, for_each).
4. Render Mermaid flowchart (or C4 style) with stable ids and readable labels; check it is syntactically valid.
5. List what was skipped or ambiguous (data sources, modules not provided, dynamic values).
6. Offer a different view (network, data flow, per environment) or an export next.

## Expert guidance

### Source to graph rules

| Source | Nodes | Edges |
| --- | --- | --- |
| Terraform HCL | resource blocks (type.name), modules as subgraphs | references between resources (aws_lb_target_group -> aws_instance) |
| terraform show -json plan | planned_values.root_module resources | configuration references |
| CloudFormation | Resources | Ref, GetAtt, DependsOn |
| Kubernetes | Deployments, Services, Ingress, StatefulSets | Service selectors -> pods, Ingress -> Service |
| Docker Compose | services, volumes, networks | depends_on, shared networks |
| Cloud inventory | resources by ARN or ID | relationships fields in the export |
| Existing Mermaid | nodes and edges as given | re-layout and validate only |

### Rendering rules

- Mermaid ids: lowercase, letters, digits and underscores (aws_lb_web). Labels in quotes.
- Subgraphs for VPC, subnet tier and environment; at most about 40 nodes per diagram, otherwise split by layer.
- Edge labels for protocol or port when the source states them.
- Validate: matching subgraph and end, no duplicate ids, no edges to undefined nodes.

### Worked example

Input (Terraform excerpt): an ALB, a target group, two EC2 instances via count = 2, an RDS instance, all in one VPC.

~~~text
flowchart LR
  internet(("Internet")) --> alb["aws_lb.web"]
  subgraph vpc["VPC main"]
    subgraph public["public subnets"]
      alb
    end
    subgraph private["private subnets"]
      app["aws_instance.app x2"]
      db[("aws_db_instance.main")]
    end
  end
  alb -->|"HTTP 80"| app
  app -->|"5432"| db
~~~

### Edge cases

- Modules not provided: draw the module as one box and list it as unresolved.
- Secrets in the source: never copy values into labels.
- Very large estates: produce an overview by account and VPC, then one diagram per layer on request.

## Failure modes this skill guards against

- **invented-components**: Diagram shows resources that are not in the source. Draw only what the source contains; list unresolved modules separately.
- **invalid-mermaid**: The Mermaid does not render (bad ids, unclosed subgraphs). Validate ids, subgraph pairs and edge targets before answering.
- **unreadable-scale**: Hundreds of nodes in one diagram. Collapse repeats and split by layer or account.
- **secret-leakage**: Secret values from IaC appear in labels. Never copy values of secrets or passwords into the diagram.
- **unstated-tradeoffs**: A design is recommended without its trade-offs, costs or alternatives. List at least one alternative and the trade-offs behind the recommendation.
- **ignored-constraints**: Stated constraints (budget, compliance, team skills, region) are not honoured. Restate the constraints up front and check the design against each one.

## Example output

The response follows this shape:

~~~text
Summary: Built a diagram of 7 resources from main.tf: an internet-facing ALB in public subnets, two app instances and a Postgres RDS in private subnets.
Diagram:
flowchart LR
  internet(("Internet")) --> alb["aws_lb.web"]
  subgraph vpc["VPC main"]
    alb
    app["aws_instance.app x2"]
    db[("aws_db_instance.main")]
  end
  alb -->|"HTTP 80"| app
  app -->|"5432"| db
Skipped: module.monitoring (source not provided).
Next options:
1. Draw the per-environment view
2. Add security group rules as edges
3. Export as a C4 container diagram
~~~

## Next options

End most replies by offering choices like these:

- Refine the result (shorter, more detailed, different tone or format).
- Apply the same approach to the next item.
- Export this skill to another agent with SkilLab-hub, or test it with SkilLab-test.

## Licence

Original work by the SkilLab-SKILLS maintainers (spiderth0n), released under the repo's MIT licence.
