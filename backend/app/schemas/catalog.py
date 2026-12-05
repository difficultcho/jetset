from pydantic import BaseModel, ConfigDict


class CategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class ProductListColor(BaseModel):
    index: int
    name: str
    hex: str
    image: str | None = None
    price: int  # 该色在售 SKU 的最低价，分
    sizes: list[str] = []


class ProductListItem(BaseModel):
    id: int
    name: str
    sub: str
    en_model: str
    code: str
    series_en: str = ""
    price: int  # 分
    original_price: int | None = None
    badge: str | None
    has_video: bool = False
    sellable: bool = True
    image: str | None
    color_hexes: list[str]
    colors: list[ProductListColor] = []


class ColorOut(BaseModel):
    index: int
    name: str
    hex: str
    image: str | None          # 首图（兼容保留）
    images: list[str] = []     # 该色全部图（详情页多图轮播）


class SkuOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    color_index: int
    size: str
    price: int
    stock: int


class ProductDetail(BaseModel):
    id: int
    name: str
    sub: str
    en_model: str
    code: str
    brief: str
    detail: str
    bullets: list[str] = []
    badge: str | None
    has_video: bool = False
    price: int
    original_price: int | None = None
    series: dict | None = None
    category: str = ""
    sellable: bool = True
    colors: list[ColorOut]
    sizes: list[str]
    skus: list[SkuOut]
