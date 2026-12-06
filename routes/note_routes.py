from fastapi import APIRouter
from schemas.note_schema import NoteResponse,NoteCreate
from controllers import note_controller

#Router= Group of URLS,

router = APIRouter(prefix="/notes", tags=["Notes"])

@router.post("", response_model=NoteResponse,status_code=201)
def create_note(data:NoteCreate):
    return note_controller.create_node(data)

@router.get("", response_model=list[NoteResponse])
def get_all_note():
    return note_controller.get_all_nodes()

@router.get("/{note_id}", response_model=NoteResponse)
def get_node(note_id:int):
    return note_controller.get_node_by_id(note_id)

#update the node
@router.put("/{note_id}", response_model=NoteResponse)
def update_note(note_id:int, data:NoteCreate):
    return note_controller.update_node(note_id,data)

@router.delete("/{note_id}")
def delete_note(note_id:int):
    return note_controller.delete_node(note_id)

