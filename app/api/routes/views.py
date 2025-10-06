from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from authx import AuthX, AuthXConfig
from datetime import timedelta

router =  APIRouter(prefix="/auth", tags=["Auth"])

config = AuthXConfig()
config.JWT_SECRET_KEY = "SECRET_KEY"
config.JWT_ACCESS_COOKIE_NAME = "my_access"
config.JWT_TOKEN_LOCATION = ["cookies"]
security = AuthX(config=config)

ACCESS_TOKEN_EXP_TIME = 15

class UserLoginSchema(BaseModel):
    username: str
    password: str

db = [{
    "username": "Ukito",
    "password": "12345678",
},{
    "username": "Mihail",
    "password": "666666",
}
]

@router.get("/me")
def get_data_me():
    pass


@router.post("/login")
def login(credentials: UserLoginSchema):
    if credentials.username == db[0]["username"] and credentials.password == db[0]["password"]:
        expire = timedelta(minutes=ACCESS_TOKEN_EXP_TIME)
        token = security.create_access_token(uid="1", expiry=expire)
        return {"access_token": token}
    raise HTTPException(status_code=401, detail = "Incorrect username or password")


@router.post("/register")
def get_data_me():
    pass


@router.get("/user_id")
def get_data_me():
    pass



@router.get("/refresh")
def get_data_me():
    pass