#pydantic is just like typescript help to check the data is valid or not if not fastapi gives automaticall 422 error
from pydantic import BaseModel

#this format is used when we create the notes
#Id is not created by the user ,it is created by our backend 
class NoteCreate(BaseModel):
    title:str
    content:str

#this format is used when we need to send the notes to user 
class NoteResponse(BaseModel):
    id:int
    title:str
    content:str

