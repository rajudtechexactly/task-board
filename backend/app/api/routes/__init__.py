"""Routes: they connect a URL to a Python function.

A route is short on purpose. It receives the request, calls a service, and
returns the result. The rules are in app/services.

The prefix of each router is added in front of its URLs. In tasks.py the prefix
is "/tasks", so @router.get("/{task_id}") means GET /tasks/{task_id}.
"""
