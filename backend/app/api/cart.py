from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.cart import Cart, CartItem
from app.models.product import Product
from app.models.user import User
from app.schemas.cart import CartOut, CartItemCreate, CartItemUpdate

router = APIRouter(prefix="/api/cart", tags=["cart"])


async def get_or_create_cart(user: User, db: AsyncSession) -> Cart:
    result = await db.execute(
        select(Cart).where(Cart.user_id == user.id).options(selectinload(Cart.items).selectinload(CartItem.product).selectinload(Product.images))
    )
    cart = result.scalar_one_or_none()
    if not cart:
        cart = Cart(user_id=user.id)
        db.add(cart)
        await db.flush()
        cart.items = []
    return cart


@router.get("", response_model=CartOut)
async def get_cart(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    cart = await get_or_create_cart(user, db)
    return CartOut.model_validate(cart)


@router.post("/items", response_model=CartOut)
async def add_to_cart(data: CartItemCreate, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    cart = await get_or_create_cart(user, db)
    existing = next((i for i in cart.items if i.product_id == data.product_id), None)
    if existing:
        existing.quantity += data.quantity
    else:
        product = await db.get(Product, data.product_id)
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
        cart.items.append(CartItem(product_id=data.product_id, quantity=data.quantity))
    await db.flush()
    await db.refresh(cart)
    result = await db.execute(
        select(Cart).where(Cart.id == cart.id).options(selectinload(Cart.items).selectinload(CartItem.product).selectinload(Product.images))
    )
    return CartOut.model_validate(result.scalar_one())


@router.put("/items/{item_id}", response_model=CartOut)
async def update_cart_item(item_id, data: CartItemUpdate, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    cart = await get_or_create_cart(user, db)
    item = next((i for i in cart.items if str(i.id) == item_id), None)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    item.quantity = data.quantity
    await db.flush()
    result = await db.execute(
        select(Cart).where(Cart.id == cart.id).options(selectinload(Cart.items).selectinload(CartItem.product).selectinload(Product.images))
    )
    return CartOut.model_validate(result.scalar_one())


@router.delete("/items/{item_id}", response_model=CartOut)
async def remove_from_cart(item_id, user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    cart = await get_or_create_cart(user, db)
    item = next((i for i in cart.items if str(i.id) == item_id), None)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    await db.delete(item)
    await db.flush()
    result = await db.execute(
        select(Cart).where(Cart.id == cart.id).options(selectinload(Cart.items).selectinload(CartItem.product).selectinload(Product.images))
    )
    return CartOut.model_validate(result.scalar_one())


@router.delete("", response_model=dict)
async def clear_cart(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    cart = await get_or_create_cart(user, db)
    for item in list(cart.items):
        await db.delete(item)
    await db.flush()
    return {"message": "Cart cleared"}
