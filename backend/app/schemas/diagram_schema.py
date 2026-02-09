from typing import List
from pydantic import BaseModel, HttpUrl


class Icon(BaseModel):
    id: str
    name: str
    url: HttpUrl
    collection: str
    isometric: bool


class Color(BaseModel):
    id: str
    value: str


class Component(BaseModel):
    id: str
    icon: Icon
    icon_size: int
    description: str
    name: str
    tags: List[str]


class Position(BaseModel):
    x: int
    y: int


class ViewItem(BaseModel):
    id: str
    tile: Position
    component: Component


class ViewConnector(BaseModel):
    id: str
    color: Color
    anchor: List[str]
    style: str


class TextBox(BaseModel):
    id: str
    orientation: str = "XY"
    content: str
    tile: Position


class Zone(BaseModel):
    id: str
    color: Color
    _from: Position
    to: Position


class View(BaseModel):
    id: str
    name: str
    items: List[ViewItem]
    connectors: List[ViewConnector]
