from fastapi import HTTPException
from schemas.note_schema import NoteCreate, NoteResponse

#Now we have not database so we are just making dictonary where we are keeping our data 

notes_db={}

#which id we need to provide to next node
next_id=1

def create_node(data:NoteCreate):
    #global-> here global representing that we are converting above id inside this function
    global next_id
    note = NoteResponse(id=next_id,title=data.title, content=data.content)
    notes_db[next_id]=note
    next_id= next_id+1
    return note

def get_all_nodes():
    #make the list of all dictonary value and send them 
    return list(notes_db.values())

def get_node_by_id(note_id:int):
    note = notes_db.get(note_id)    #.get -> this gives None if the data is not found instead error

    if note is None:
        #404-> this error we show to the user
        raise HTTPException(status_code=404, detail="Note not found")
    return note


def update_node(note_id:int,data:NoteCreate):
    if note_id not in notes_db:
        raise HTTPException(status_code=404,detail="Note not found")
    updated_node = NoteResponse(id=note_id,title=data.title, content=data.content)
    notes_db[note_id] = updated_node
    return updated_node

def delete_node(note_id:int):
    if note_id not in notes_db:
        raise HTTPException(status_code=400, detail="Not not found")
    del notes_db[note_id]
    return {"message":"Note"}