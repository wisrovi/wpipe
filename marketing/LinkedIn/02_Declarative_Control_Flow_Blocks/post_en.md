Real workflows are never just A -> B -> C.

They branch, loop, fan out in parallel, and trigger background jobs—and hardcoding nested if/else trees and ad-hoc threads inside business functions makes pipelines impossible to test or inspect.

In wpipe v2.2.0 (Python >=3.9, MIT license), 4 composable control-flow blocks are exported directly from the top-level package:

• Condition: routes execution dynamically using Python expressions against context (branch_true / branch_false)
• For: bounded loop execution with explicit stop validation
• Parallel: concurrent I/O or CPU execution with Process-to-Thread fallback (v2.1.4)
• Background: fire-and-forget tasks without blocking the main pipeline

Verified runnable example:

from wpipe import Pipeline, Condition, step

@step(name="score")
def score(ctx): return {"score": 0.92}

@step(name="approve")
def approve(ctx): return {"decision": "approved"}

@step(name="reject")
def reject(ctx): return {"decision": "rejected"}

cond = Condition("score > 0.8", branch_true=[approve], branch_false=[reject])
res = Pipeline(pipeline_name="control_flow").set_steps([score, cond]).run({})
# -> {'_pipeline_start_time': '...', 'score': 0.92, 'decision': 'approved'}

Swipe through the attached 7-slide technical guide for the control-flow diagrams, trade-offs (use bounded For loops and keep orchestration single-node/embedded rather than multi-cluster Kubernetes), and examples across 30 suites.

How do you keep branching and background tasks testable in your Python pipelines?

Try it in 10 seconds: pip install wpipe
Explore the code & examples: https://github.com/wisrovi/wpipe
More engineering notes: https://wisrovi.dev

#Python #WorkflowAutomation #SoftwareArchitecture #CleanCode #WisroviSuite
