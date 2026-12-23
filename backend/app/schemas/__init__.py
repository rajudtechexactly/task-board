"""The shape of the JSON that comes IN and goes OUT of the API.

models/   = how data is stored in the database
schemas/  = how data looks when it travels over the internet

How the names work:
    ...Create / ...Update    data the user sends to us
    ...Out                   data we send back
    ...Page                  a list we send back, one page at a time

FastAPI checks incoming data against these classes. If something is wrong
(for example, the title is missing) it answers with error 422 by itself and
our route function is never called.
"""
