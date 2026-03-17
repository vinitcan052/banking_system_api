from pydantic import BaseModel, EmailStr
from decimal import Decimal
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: str

class UserCreate(UserBase):
    password: str

class Sign_in(BaseModel):
    email: EmailStr
    password: str

# NEW: Schemas for Password Reset
class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    email: EmailStr
    token: str
    new_password: str

class UserResponse(UserBase):
    user_id: int
    created_at: datetime
    class Config:
        from_attributes = True

class AccountBase(BaseModel):
    account_type: str

class AccountCreate(AccountBase):
    user_id: int

class AccountResponse(AccountBase):
    account_id: int
    account_number: str
    balance: Decimal
    created_at: datetime
    class Config:
        from_attributes = True

class DepositRequest(BaseModel):
    account_id: int
    amount: Decimal

class WithdrawRequest(BaseModel):
    account_id: int
    amount: Decimal

class TransferRequest(BaseModel):
    from_account_id: int
    to_account_id: int
    amount: Decimal

class TransactionResponse(BaseModel):
    transaction_id: int
    account_id: int
    amount: Decimal
    transaction_type: str
    direction: str
    created_at: datetime
    class Config:
        from_attributes = True
