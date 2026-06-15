from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
import os
import uuid
import aiofiles

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.models.product import Product, ProductImage
from app.models.category import Category
from app.models.order import Order, OrderItem
from app.schemas.product import ProductCreate, ProductOut
from app.schemas.category import CategoryCreate, CategoryOut
from app.core.config import settings

router = APIRouter(prefix="/api/admin", tags=["admin"])


async def require_admin(user: User = Depends(get_current_user)):
    if user.email != "admin@santech.store":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin only")
    return user


@router.get("/stats")
async def admin_stats(admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    from sqlalchemy import func
    total_products = (await db.execute(select(func.count(Product.id)))).scalar() or 0
    total_categories = (await db.execute(select(func.count(Category.id)))).scalar() or 0
    total_orders = (await db.execute(select(func.count(Order.id)))).scalar() or 0
    low_stock = (await db.execute(select(func.count(Product.id)).where(Product.stock < 10))).scalar() or 0
    return {
        "total_products": total_products,
        "total_categories": total_categories,
        "total_orders": total_orders,
        "low_stock": low_stock,
    }


@router.get("/products", response_model=list[ProductOut])
async def admin_get_products(admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Product).options(selectinload(Product.images)).order_by(Product.created_at.desc())
    )
    return [ProductOut.model_validate(p) for p in result.scalars().all()]


@router.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def admin_create_product(data: ProductCreate, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    product = Product(**data.model_dump())
    db.add(product)
    await db.flush()
    db.add(ProductImage(
        product_id=product.id,
        url="https://placehold.co/600x600/e2e8f0/64748b?text=SAN%20TECH",
        is_primary=True,
    ))
    await db.flush()
    result = await db.execute(
        select(Product).where(Product.id == product.id).options(selectinload(Product.images))
    )
    return ProductOut.model_validate(result.scalar_one())


@router.put("/products/{product_id}", response_model=ProductOut)
async def admin_update_product(product_id: uuid.UUID, data: ProductCreate, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    product = await db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    for key, val in data.model_dump().items():
        setattr(product, key, val)
    await db.flush()
    result = await db.execute(
        select(Product).where(Product.id == product_id).options(selectinload(Product.images))
    )
    return ProductOut.model_validate(result.scalar_one())


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def admin_delete_product(product_id: uuid.UUID, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    product = await db.get(Product, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    await db.delete(product)
    await db.flush()


@router.get("/categories", response_model=list[CategoryOut])
async def admin_get_categories(admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Category).order_by(Category.name))
    return [CategoryOut.model_validate(c) for c in result.scalars().all()]


@router.post("/categories", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
async def admin_create_category(data: CategoryCreate, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    cat = Category(**data.model_dump())
    db.add(cat)
    await db.flush()
    return CategoryOut.model_validate(cat)


@router.put("/categories/{category_id}", response_model=CategoryOut)
async def admin_update_category(category_id: uuid.UUID, data: CategoryCreate, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    cat = await db.get(Category, category_id)
    if not cat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    for key, val in data.model_dump().items():
        setattr(cat, key, val)
    await db.flush()
    return CategoryOut.model_validate(cat)


@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def admin_delete_category(category_id: uuid.UUID, admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)):
    cat = await db.get(Category, category_id)
    if not cat:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    await db.delete(cat)
    await db.flush()


@router.post("/upload")
async def admin_upload(file: UploadFile = File(...), admin: User = Depends(require_admin)):
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
    name = f"{uuid.uuid4()}.{ext}"
    path = os.path.join(settings.UPLOAD_DIR, name)
    contents = await file.read()
    async with aiofiles.open(path, "wb") as f:
        await f.write(contents)
    return {"url": f"/uploads/{name}"}
