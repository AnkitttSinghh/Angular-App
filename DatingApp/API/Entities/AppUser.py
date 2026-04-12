from pydantic import Basemodel
from uuid import uuid4

class AppUser(Basemodel):
    id: str =  str(uuid4())
    DisplayName: str
    Email: str


