import json

from fastapi import APIRouter, HTTPException, Query ,Response
from fastapi.responses import JSONResponse
from typing import List
from app.schemas import InputObject
from app.services import LemmaPhrase
from app.config import settings

router = APIRouter()


@router.post("/lemma-ru-phrase")
def get_lemma_prase(data:InputObject) ->JSONResponse:

    """
    Get lemma Phrase
    на вход получаем списко обектов. в объекте обязательно поле phrase.
    на выходе будет тот же списко объекто но с дополнительным полем lemma в объекте
    :param data:
    :return:
    """

    if len(data.list)>= settings.MASK_LEN_LIST_PHRASE:
        return JSONResponse(status_code=200, content="too long")
    lemmatizer = LemmaPhrase() # сингелтон класс. инииализируется тут та как Экземпляры класса MorphAnalyzer обычно занимают порядка 15Мб. предпологается что они будут использоватся только пока есть запросы
    for data_item in data.list:
        data_item.lemma = lemmatizer.lemmatize_phrase(data_item.phrase)

    return JSONResponse(content=data.model_dump())
