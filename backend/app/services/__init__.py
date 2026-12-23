"""Services: the rules of the app (also called "business logic").

A service decides things like "does this task exist?" and "may this user delete
it?". When it needs data, it asks a repository.

Almost every function in this folder follows the same steps:
    1. find the data           (or raise NotFoundException)
    2. check the permission    (or raise ForbiddenException)
    3. change and save it      (with a repository)
    4. write the history       (activity log)
    5. return the result
"""
