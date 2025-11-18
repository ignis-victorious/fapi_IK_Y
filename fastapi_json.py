#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
from data.db_user import users

#  ___


app = FastAPI()


#  Get Root
@app.get(path="/")
def root() -> dict[str, str]:
    return {"message": "Hello Mum!!!"}


#  Get users,
@app.get(path="/users")
def get_users() -> list[dict[str, int | str]]:
    return users
