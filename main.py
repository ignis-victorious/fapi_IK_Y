#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
#  ___


app = FastAPI()


@app.get(path="/")
def main() -> dict[str, str]:
    return {"message": "Hello World"}


#
#  Import LIBRARIES
#  Import FILES
#  ___
