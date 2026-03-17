from fastapi import FastAPI, HTTPException, APIRouter, Depends
from database import get_db
from models import Account, User, Transaction
from sqlalchemy.orm import Session
from schemas import *
import time
import random

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("/", response_model=list[AccountResponse])
def create(accounts: AccountCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.user_id == accounts.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User Not Found")

    existing_accounts = db.query(Account).filter(Account.user_id == accounts.user_id).count()

    if existing_accounts >= 3:
        raise HTTPException(
            status_code=400,
            detail="User can only have maximum 3 accounts"
        )

    account_number = f"BMS{int(time.time())}{random.randint(0000,9999)}"
    balance = 0.0

    account_data = Account(
        user_id=accounts.user_id,
        account_type=accounts.account_type,
        account_number=account_number,
        balance=balance
    )

    db.add(account_data)
    db.commit()
    db.refresh(account_data)
    return [account_data]


@router.post("/deposit", response_model=TransactionResponse)
def deposit(deposit_details: DepositRequest, db: Session = Depends(get_db)):

    account = db.query(Account).filter(
        Account.account_id == deposit_details.account_id
    ).first()

    if not account:
        raise HTTPException(status_code=404, detail="Account Doesn't Exist")

    try:
        
        account.balance += deposit_details.amount

        transaction = Transaction(
            account_id=deposit_details.account_id,
            amount=deposit_details.amount,
            transaction_type="DEPOSIT",
            direction="CREDIT"
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)
        return transaction

    except:
        db.rollback()  
        raise


@router.post("/withdraw", response_model=TransactionResponse)
def withdraw(withdraw_data: WithdrawRequest, db: Session = Depends(get_db)):
    data = db.query(Account).filter(Account.account_id == withdraw_data.account_id).first()

    if not data:
        raise HTTPException(status_code=404, detail="Account Doesn't Exist")

    if data.balance < withdraw_data.amount:
        raise HTTPException(status_code=400, detail="Not Enough Balance")

    try:
        data.balance -= withdraw_data.amount

        transaction = Transaction(
            account_id=withdraw_data.account_id,
            amount=withdraw_data.amount,
            transaction_type="WITHDRAW",
            direction="DEBIT"
        )

        db.add(transaction)
        db.commit()
        db.refresh(data)

        return transaction

    except:
        db.rollback()
        raise


@router.post("/transfer", response_model=list[TransactionResponse])
def transfer(transfer_data: TransferRequest, db: Session = Depends(get_db)):
    account1 = db.query(Account).filter(Account.account_id == transfer_data.from_account_id).first()
    account2 = db.query(Account).filter(Account.account_id == transfer_data.to_account_id).first()

    if not account1 or not account2:
        raise HTTPException(status_code=400, detail="Account Not Found")

    transfer_amt = transfer_data.amount

    if account1.balance < transfer_amt:
        raise HTTPException(status_code=400, detail="Not Enough Funds")

    try:
        account1.balance -= transfer_amt
        account2.balance += transfer_amt

        transaction1 = Transaction(
            account_id=account1.account_id,
            amount=transfer_amt,
            transaction_type="TRANSFER",
            direction="DEBIT"
        )

        transaction2 = Transaction(
            account_id=account2.account_id,
            amount=transfer_amt,
            transaction_type="TRANSFER",
            direction="CREDIT"
        )

        db.add(transaction1)
        db.add(transaction2)
        db.commit()
        db.refresh(transaction1)
        db.refresh(transaction2)

        return [transaction1, transaction2]

    except:
        db.rollback()
        raise


@router.get("/transactions/{account_id}", response_model=list[TransactionResponse])
def transactions(account_id: int, db: Session = Depends(get_db)):

    account = db.query(Account).filter(Account.account_id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account Doesn't Exist")

    transactions = db.query(Transaction).filter(
        Transaction.account_id == account_id
    ).all()

    return transactions


@router.get("/user/{user_id}", response_model=list[AccountResponse])
def get_user_accounts(user_id: int, db: Session = Depends(get_db)):
    accounts = db.query(Account).filter(Account.user_id == user_id).all()
    return accounts


@router.get("/{account_id}", response_model=AccountResponse)
def get_account_details(account_id: int, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.account_id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account Not Found")
    return account
