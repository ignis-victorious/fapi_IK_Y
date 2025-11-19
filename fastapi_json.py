#
#  Import LIBRARIES
from fastapi import FastAPI, HTTPException, Request, Response, status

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


#  Create users,
@app.post(path="/user")
async def create_users(request: Request, response: Response) -> dict[str, list[dict[str, int | str]]]:
    user = await request.json()
    print("_________user={user}")
    response.status_code = status.HTTP_201_CREATED
    users.append(user)
    print("_.__.___.___.users={users}")

    return {"receive_data": users}


# @app.post(path="/user")
# async def create_user(request: Request, response: Response) -> dict[str, list[dict[str, int | str]]]:
#     user = await request.json()
#     print(user)
#     users.append(user)
#     return {"received_data": users}


# #  Get users with id  -- http://127.0.0.1:8000/users/2?name=Ulli
@app.get(path="/users/{user_id}")
def get_users_id(user_id: int, name: str, country: str, code: str, response: Response) -> dict[str, int | str] | None:
    print(f"name: {name}")
    print(f"country: {country}")
    print(f"code: {code}")
    for index, user in enumerate(iterable=users):
        if user["id"] == user_id:
            response.status_code = status.HTTP_200_OK
            return users[index]


# #  Get users with many ids  -- http://127.0.0.1:8000/users/2/abcde?name=Pelle&country=Lebanon&code=986
# @app.get(path="/users/{user_id}/{custom_var}")
# def get_users_id(
#     user_id: int, custom_var: str, name: str, country: str, code: str, response: Response
# ) -> dict[str, int | str] | None:
#     print(f"name: {name}")
#     print(f"country: {country}")
#     print(f"code: {code}")
#     print(f"custom_var: {custom_var}")
#     for index, user in enumerate(users):
#         if user["id"] == user_id:
#             response.status_code = status.HTTP_200_OK
#             return users[index]


@app.put(path="/user/{user_id}")
async def update_user(user_id: int, request: Request, response: Response) -> dict[str, dict[str, int | str]] | None:
    updated_user = await request.json()
    for index, user in enumerate(iterable=users):
        if user["id"] == user_id:
            users[index].update(updated_user)
            response.status_code = status.HTTP_200_OK
        return {"received_data": users[index]}


@app.delete(path="/user/{user_id)")
async def delete_user(user_id: int, request: Request, response: Response):
    for index, user in enumerate(iterable=users):
        if user["id"] == user_id:
            del users[index]
            response.status_code = status.HTTP_204_NO_CONTENT
            return
    raise HTTPException(status_code=404, detail="User not Found")


app.get(path="/login")
