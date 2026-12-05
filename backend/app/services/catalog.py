from app.models.catalog import Spu


def _first_image(spu: Spu, color_index: int | None = None) -> str | None:
    for img in spu.images:
        if color_index is None or img.color_index == color_index:
            return img.url
    return spu.images[0].url if spu.images else None


def _list_colors(spu: Spu) -> list[dict]:
    """在售颜色，按色序。每色一张首图、一个最低价，供列表按颜色拆卡。"""
    images_by_color: dict[int, list[str]] = {}
    for img in sorted(spu.images, key=lambda i: (i.sort, i.id)):
        images_by_color.setdefault(img.color_index, []).append(img.url)

    colors: dict[int, dict] = {}
    for sku in spu.skus:
        if sku.status != 1:
            continue
        row = colors.get(sku.color_index)
        if row is None:
            imgs = images_by_color.get(sku.color_index) or []
            row = {
                "index": sku.color_index,
                "name": sku.color_name,
                "hex": sku.color_hex,
                "image": imgs[0] if imgs else _first_image(spu, sku.color_index),
                "price": sku.price,
                "sizes": [],
            }
            colors[sku.color_index] = row
        else:
            row["price"] = min(row["price"], sku.price)
        if sku.size not in row["sizes"]:
            row["sizes"].append(sku.size)
    return [colors[i] for i in sorted(colors)]


def spu_to_list_item(spu: Spu, series_en: str = "") -> dict:
    colors = _list_colors(spu)
    return {
        "id": spu.id,
        "name": spu.name,
        "sub": spu.sub or spu.name,
        "en_model": spu.en_model,
        "code": spu.code,
        "series_en": series_en,
        "price": spu.price,
        "original_price": spu.original_price,
        "badge": spu.badge,
        "has_video": spu.has_video,
        "sellable": spu.sellable,
        "image": _first_image(spu),
        "color_hexes": [c["hex"] for c in colors],
        "colors": colors,
    }


def spu_to_detail(spu: Spu, series: dict | None = None, category: str = "") -> dict:
    # 按色序聚合全部图（sort 排序），供详情页同色多图轮播
    images_by_color: dict[int, list[str]] = {}
    for img in sorted(spu.images, key=lambda i: (i.sort, i.id)):
        images_by_color.setdefault(img.color_index, []).append(img.url)

    colors: dict[int, dict] = {}
    sizes: list[str] = []
    for sku in sorted(spu.skus, key=lambda s: s.id):
        if sku.color_index not in colors:
            imgs = images_by_color.get(sku.color_index, [])
            colors[sku.color_index] = {
                "index": sku.color_index,
                "name": sku.color_name,
                "hex": sku.color_hex,
                "image": imgs[0] if imgs else _first_image(spu, sku.color_index),
                "images": imgs,
            }
        if sku.size not in sizes:
            sizes.append(sku.size)
    return {
        "id": spu.id,
        "name": spu.name,
        "sub": spu.sub or spu.name,
        "en_model": spu.en_model,
        "code": spu.code,
        "brief": spu.brief,
        "detail": spu.detail,
        "bullets": spu.bullets or [],
        "badge": spu.badge,
        "has_video": spu.has_video,
        "price": spu.price,
        "original_price": spu.original_price,
        "series": series,
        "category": category,   # 品类名（详情页同品类推荐用）
        "sellable": spu.sellable,
        "colors": [colors[i] for i in sorted(colors)],
        "sizes": sizes,
        "skus": [
            {"id": s.id, "color_index": s.color_index, "size": s.size,
             "price": s.price, "stock": s.stock}
            for s in spu.skus if s.status == 1
        ],
    }
