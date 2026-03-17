from database import Base
from sqlalchemy import Column,BigInteger,DECIMAL,String,ForeignKey,Enum,DateTime , func ,LargeBinary,Boolean
from sqlalchemy.orm import relationship

class Account(Base):
    __tablename__ = "accounts"

    account_id = Column(BigInteger,primary_key=True)
    user_id = Column(BigInteger ,ForeignKey("users.user_id"),nullable = False)
    account_number = Column(String(100),unique = True,nullable = False)
    balance = Column(DECIMAL(15,2),nullable = False)
    account_type = Column(Enum("SAVINGS","CURRENT"),nullable = False)
    created_at = Column(DateTime,default = func.now(),nullable = False)
    user = relationship("User",back_populates = "accounts")
    transactions = relationship("Transaction", back_populates="account")


class User(Base):
    __tablename__ = "users"

    user_id = Column(BigInteger,primary_key=True)
    name = Column(String(50),nullable = False)
    email = Column(String(255),unique = True ,nullable = False,index = True)
    password = Column(LargeBinary(255),nullable = False)
    phone = Column(String(15),unique = True,nullable = False)
    created_at = Column(DateTime,default = func.now(),nullable = False)
    accounts = relationship("Account",back_populates = "user")

class Transaction(Base):
    __tablename__ = "transactions"
    
    transaction_id = Column(BigInteger , primary_key = True)
    account_id = Column(BigInteger,ForeignKey("accounts.account_id"),nullable = False,index = True)
    amount = Column(DECIMAL(15,2),nullable = False)
    transaction_type = Column(Enum("DEPOSIT","WITHDRAW","TRANSFER"),nullable = False)
    direction = Column(Enum("CREDIT","DEBIT"),nullable = False)
    created_at = Column(DateTime,default = func.now(),nullable = False)
    account = relationship("Account", back_populates="transactions")

class PasswordResetToken(Base):
    __tablename__ = "password_reset_tokens"
    
    id = Column(BigInteger, primary_key=True)
    email = Column(String(255), index=True)
    token = Column(String(255), unique=True)
    expires_at = Column(DateTime)
