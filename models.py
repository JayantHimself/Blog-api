from sqlalchemy import column ,Integer ,String, text
from database import Base
#blogtable

class blog(Base):

    _tablename_ ="blogs"

    id = column(Integer, primary_key=True,Index=True)
    title= column(String)
    content = column(text)