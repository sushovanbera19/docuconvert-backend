from fastapi import APIRouter

router = APIRouter(tags=["Converters"])
TOOLS = [
    {"id":"doc2pdf","title":"Word to PDF","from":["doc","docx","odt","rtf"],"to":"pdf","premium":False},
    {"id":"pdf2doc","title":"PDF to Word","from":["pdf"],"to":"docx","premium":True},
    {"id":"xls2pdf","title":"Excel to PDF","from":["xls","xlsx","csv"],"to":"pdf","premium":False},
    {"id":"ppt2pdf","title":"PowerPoint to PDF","from":["ppt","pptx"],"to":"pdf","premium":False},
    {"id":"img2pdf","title":"Image to PDF","from":["jpg","jpeg","png"],"to":"pdf","premium":False},
    {"id":"txt2pdf","title":"Text to PDF","from":["txt"],"to":"pdf","premium":False},
    {"id":"pdf2txt","title":"PDF to Text","from":["pdf"],"to":"txt","premium":True},
    {"id":"pdf2xls","title":"PDF to Excel","from":["pdf"],"to":"xlsx","premium":True},
]

@router.get("/api/converters")
def list_converters():
    return TOOLS
